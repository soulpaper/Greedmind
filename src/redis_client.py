import redis
import json
import logging
import os
from datetime import datetime, timezone
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

class RedisClient:
    def __init__(self, host=None, port=None, db=None):
        self.host = host or os.getenv("REDIS_HOST", "localhost")
        self.port = int(port or os.getenv("REDIS_PORT", 6379))
        self.db = int(db or os.getenv("REDIS_DB", 0))
        self.client = redis.Redis(
            host=self.host,
            port=self.port,
            db=self.db,
            decode_responses=True
        )

    def push_tick(self, symbol, tick_data):
        """
        Pushes a single tick to the Redis list for the given symbol.
        Key format: ticks:{symbol}
        """
        key = f"ticks:{symbol}"
        try:
            # Ensure timestamp is included
            if "timestamp" not in tick_data:
                tick_data["timestamp"] = datetime.now(timezone.utc).isoformat()
            
            payload = json.dumps(tick_data)
            self.client.rpush(key, payload)
            # Limit list size to prevent OOM (e.g., keep last 1000 ticks)
            self.client.ltrim(key, -1000, -1)
        except Exception as e:
            logger.error(f"Failed to push tick to Redis for {symbol}: {e}")

    def get_ticks(self, symbol, count=100):
        """
        Retrieves the last 'count' ticks for the given symbol.
        """
        key = f"ticks:{symbol}"
        try:
            raw_ticks = self.client.lrange(key, -count, -1)
            return [json.loads(t) for t in raw_ticks]
        except Exception as e:
            logger.error(f"Failed to get ticks from Redis for {symbol}: {e}")
            return []

    def clear_ticks(self, symbol):
        """
        Clears all ticks for the given symbol.
        """
        key = f"ticks:{symbol}"
        self.client.delete(key)
