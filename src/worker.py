import asyncio
import logging
import json
import os
from datetime import datetime, timezone
from src.redis_client import RedisClient
from src.analysis.aggregator import aggregate_ticks
from src.analysis.indicators import calculate_indicators
from src.analysis.patterns import detect_squeezes, detect_cup_and_handle
from src.analysis.signals import generate_signals
from src.delivery import SignalDispatcher

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AnalysisWorker:
    def __init__(self, symbols, interval=10):
        self.redis_client = RedisClient()
        self.symbols = symbols
        self.interval = interval
        self.dispatcher = SignalDispatcher()
        self._running = True

    async def process_symbol(self, symbol):
        """
        Fetches ticks, aggregates them, calculates indicators, and stores state.
        """
        try:
            # 1. Fetch ticks
            ticks = self.redis_client.get_ticks(symbol, count=1000)
            if not ticks:
                logger.debug(f"No ticks found for {symbol}")
                return

            # 2. Aggregate into OHLCV
            df = aggregate_ticks(ticks)
            if df.is_empty():
                return

            # 3. Calculate indicators
            df = calculate_indicators(df)
            
            # 4. Detect patterns
            df = detect_squeezes(df)
            df = detect_cup_and_handle(df)
            
            # 5. Generate signals
            df = generate_signals(df)
            
            if df.is_empty():
                return

            # 6. Extract latest state
            latest = df.tail(1).to_dicts()[0]
            
            state = {
                "symbol": symbol,
                "timestamp": latest["timestamp"].isoformat(),
                "open": latest["open"],
                "high": latest["high"],
                "low": latest["low"],
                "close": latest["close"],
                "volume": latest["volume"],
                "sma_20": latest.get("sma_20"),
                "rsi_14": latest.get("rsi_14"),
                "signal": latest.get("signal", "HOLD"),
                "explanation": latest.get("explanation", ""),
                "last_updated": datetime.now(timezone.utc).isoformat()
            }

            # 7. Store in Redis
            key = f"state:{symbol}"
            self.redis_client.client.hset(key, mapping={k: str(v) for k, v in state.items() if v is not None})
            
            logger.info(f"Updated state for {symbol}: Signal={state['signal']}, Close={latest['close']}")

            # 8. Dispatch notification if needed
            self.dispatcher.dispatch(symbol, state["signal"], state["explanation"])

        except Exception as e:
            logger.error(f"Error processing symbol {symbol}: {e}")

    async def run(self):
        """
        Main worker loop.
        """
        logger.info(f"Starting Analysis Worker for symbols: {self.symbols}")
        while self._running:
            tasks = [self.process_symbol(s) for s in self.symbols]
            await asyncio.gather(*tasks)
            await asyncio.sleep(self.interval)

    def stop(self):
        self._running = False

async def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--single-run", action="store_true", help="Run once and exit")
    parser.add_argument("--symbols", type=str, default="005930,000660", help="Comma-separated symbols")
    args = parser.parse_args()

    symbols = args.symbols.split(",")
    worker = AnalysisWorker(symbols)
    
    if args.single_run:
        logger.info("Performing single run...")
        tasks = [worker.process_symbol(s) for s in symbols]
        await asyncio.gather(*tasks)
        logger.info("Single run complete.")
    else:
        try:
            await worker.run()
        except asyncio.CancelledError:
            worker.stop()
            logger.info("Worker stopped.")

if __name__ == "__main__":
    asyncio.run(main())
