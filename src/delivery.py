import logging
import json
from datetime import datetime, timezone, timedelta
from src.redis_client import RedisClient

logger = logging.getLogger(__name__)

class SignalDispatcher:
    def __init__(self, cooldown_hours=1):
        self.redis_client = RedisClient()
        self.cooldown = timedelta(hours=cooldown_hours)

    def dispatch(self, symbol, signal, explanation):
        """
        Dispatches a signal if it's new or cooldown has expired.
        """
        if signal == "HOLD":
            return False

        try:
            key = f"last_dispatch:{symbol}"
            last_data_raw = self.redis_client.client.get(key)
            
            should_dispatch = False
            now = datetime.now(timezone.utc)

            if last_data_raw:
                last_data = json.loads(last_data_raw)
                last_signal = last_data.get("signal")
                last_time = datetime.fromisoformat(last_data.get("timestamp"))

                if signal != last_signal:
                    should_dispatch = True
                elif now - last_time > self.cooldown:
                    should_dispatch = True
            else:
                should_dispatch = True

            if should_dispatch:
                # Actual delivery logic (currently just logging)
                print(f"\n[SIGNAL] {symbol}: {signal} - {explanation} (@{now.isoformat()})\n")
                logger.info(f"Dispatched signal for {symbol}: {signal}")

                # Update state
                self.redis_client.client.set(key, json.dumps({
                    "signal": signal,
                    "timestamp": now.isoformat()
                }))
                return True
            
            return False

        except Exception as e:
            logger.error(f"Failed to dispatch signal for {symbol}: {e}")
            return False
