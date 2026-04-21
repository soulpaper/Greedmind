import pytest
import asyncio
import time
from datetime import datetime, timezone, timedelta
from unittest.mock import MagicMock, patch
from src.redis_client import RedisClient
from src.worker import AnalysisWorker

class MockRedis:
    def __init__(self):
        self.data = {}
        self.hashes = {}
        self.strings = {}

    def rpush(self, key, value):
        if key not in self.data:
            self.data[key] = []
        self.data[key].append(value)

    def lrange(self, key, start, end):
        lst = self.data.get(key, [])
        if start < 0:
            return lst[start:]
        return lst[start:end+1]

    def ltrim(self, key, start, end):
        pass

    def delete(self, key):
        self.data.pop(key, None)
        self.hashes.pop(key, None)
        self.strings.pop(key, None)

    def hset(self, key, mapping=None):
        if key not in self.hashes:
            self.hashes[key] = {}
        self.hashes[key].update(mapping)

    def hgetall(self, key):
        return self.hashes.get(key, {})

    def set(self, key, value):
        self.strings[key] = value

    def get(self, key):
        return self.strings.get(key)

@pytest.fixture
def mock_redis():
    mock = MockRedis()
    with patch("redis.Redis", return_value=mock):
        yield mock

def test_analysis_pipeline(mock_redis):
    symbol = "TEST_SYMBOL"
    redis_client = RedisClient()
    
    # 2. Inject mock ticks (30 minutes of data to ensure enough for indicators)
    base_time = datetime.now(timezone.utc) - timedelta(minutes=30)
    for i in range(30):
        tick_time = base_time + timedelta(minutes=i)
        tick_data = {
            "price": 100.0 + i,
            "volume": 10,
            "timestamp": tick_time.isoformat()
        }
        redis_client.push_tick(symbol, tick_data)
        
    # 3. Run AnalysisWorker for this symbol
    worker = AnalysisWorker([symbol])
    asyncio.run(worker.process_symbol(symbol))
    
    # 4. Verify state in Redis
    state = redis_client.client.hgetall(f"state:{symbol}")
    
    assert state is not None
    assert state["symbol"] == symbol
    assert "close" in state
    assert float(state["close"]) == 129.0
    assert "sma_20" in state
    assert "rsi_14" in state
    assert "signal" in state
    assert "explanation" in state
    
    print(f"Verified state for {symbol}: Signal={state['signal']}, Explanation={state['explanation']}")

if __name__ == "__main__":
    # If run directly, mock and run
    mock = MockRedis()
    with patch("redis.Redis", return_value=mock):
        test_analysis_pipeline(mock)
