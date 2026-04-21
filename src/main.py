import asyncio
import logging
import signal
from src.auth import AuthManager
from src.database import QuestDBClient
from src.redis_client import RedisClient
from src.websocket import KISWebSocketManager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class IngestionPipeline:
    def __init__(self, symbols):
        self.auth_manager = AuthManager()
        self.db_client = QuestDBClient()
        self.redis_client = RedisClient()
        self.symbols = symbols
        self.ws_manager = KISWebSocketManager(
            auth_manager=self.auth_manager,
            symbols=self.symbols,
            callback=self._on_ticker_received,
            is_test=True # Use test server by default for safety
        )
        self._running = True

    async def _on_ticker_received(self, data):
        """
        Callback for receiving ticker data from KIS WebSocket.
        Saves data into QuestDB and buffers in Redis.
        """
        try:
            logger.debug(f"Received ticker data: {data}")
            
            # Persist to QuestDB
            self.db_client.insert_ticker(
                symbol=data["symbol"],
                price=data["price"],
                volume=data["volume"],
                side=data["side"]
            )
            
            # Buffer in Redis for real-time analysis
            self.redis_client.push_tick(data["symbol"], {
                "price": float(data["price"]),
                "volume": int(data["volume"]),
                "time": data["time"]
            })
            
            logger.info(f"Buffered ticker for {data['symbol']} @ {data['price']}")
        except Exception as e:
            logger.error(f"Error processing ticker data: {e}")

    async def run(self):
        """
        Runs the ingestion pipeline.
        """
        logger.info("Starting End-to-End Data Ingestion Pipeline...")
        try:
            # Start the WebSocket manager
            await self.ws_manager.start()
        except asyncio.CancelledError:
            logger.info("Shutting down pipeline...")
        except Exception as e:
            logger.error(f"Pipeline error: {e}")

    def stop(self):
        self._running = False

async def main():
    # Test symbols (KOSPI 200 examples)
    # 005930: Samsung Electronics
    # 000660: SK Hynix
    symbols = ["005930", "000660"]
    
    pipeline = IngestionPipeline(symbols)
    
    # Handle graceful shutdown
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, lambda: asyncio.create_task(shutdown(pipeline)))

    await pipeline.run()

async def shutdown(pipeline):
    logger.info("Received shutdown signal...")
    pipeline.stop()
    # In a real scenario, we'd cancel all pending tasks
    tasks = [t for t in asyncio.all_tasks() if t is not asyncio.current_task()]
    for task in tasks:
        task.cancel()
    logger.info("All tasks cancelled.")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
