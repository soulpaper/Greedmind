import unittest
from unittest.mock import MagicMock, patch
from src.redis_client import RedisClient

class TestRedisClient(unittest.TestCase):
    @patch('redis.Redis')
    def test_push_tick(self, mock_redis):
        client = RedisClient()
        mock_instance = mock_redis.return_value
        
        tick_data = {'price': 100, 'volume': 10}
        client.push_tick('005930', tick_data)
        
        # Check if rpush was called
        self.assertTrue(mock_instance.rpush.called)
        # Check if ltrim was called
        self.assertTrue(mock_instance.ltrim.called)

    @patch('redis.Redis')
    def test_get_ticks(self, mock_redis):
        client = RedisClient()
        mock_instance = mock_redis.return_value
        mock_instance.lrange.return_value = ['{"price": 100, "volume": 10}']
        
        ticks = client.get_ticks('005930', 1)
        self.assertEqual(len(ticks), 1)
        self.assertEqual(ticks[0]['price'], 100)

if __name__ == '__main__':
    unittest.main()
