import asyncio
import pytest
from unittest.mock import MagicMock, patch
from src.main import IngestionPipeline

@pytest.mark.asyncio
async def test_on_ticker_received_redis_buffering():
    # Mock symbols
    symbols = ["005930"]
    
    # Mock QuestDBClient and RedisClient
    with patch('src.main.QuestDBClient'), \
         patch('src.main.RedisClient') as MockRedisClient, \
         patch('src.main.KISWebSocketManager'), \
         patch('src.main.AuthManager'):
        
        pipeline = IngestionPipeline(symbols)
        mock_redis = MockRedisClient.return_value
        
        # Sample ticker data
        test_data = {
            "symbol": "005930",
            "price": "70000",
            "volume": "1000",
            "side": "buy",
            "time": "120000"
        }
        
        # Call the method
        await pipeline._on_ticker_received(test_data)
        
        # Verify Redis push_tick was called with correct data
        mock_redis.push_tick.assert_called_once_with("005930", {
            "price": 70000.0,
            "volume": 1000,
            "time": "120000"
        })

if __name__ == "__main__":
    asyncio.run(test_on_ticker_received_redis_buffering())
    print("Verification passed!")
