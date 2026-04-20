import pytest
from unittest.mock import MagicMock, patch
from src.database import QuestDBClient

@pytest.fixture
def mock_conf():
    with patch('os.getenv') as mocked_env:
        mocked_env.side_effect = lambda k, d=None: {
            "QUESTDB_HOST": "localhost",
            "QUESTDB_PORT": "9000"
        }.get(k, d)
        yield mocked_env

def test_questdb_client_init(mock_conf):
    client = QuestDBClient()
    assert client.host == "localhost"
    assert client.port == 9000

@patch('src.database.Sender')
def test_questdb_client_insert(mock_sender_class, mock_conf):
    mock_sender = MagicMock()
    mock_sender_class.return_value.__enter__.return_value = mock_sender
    
    client = QuestDBClient()
    client.insert_ticker("AAPL", 150.5, 100, "BUY")
    
    # Verify row was added
    mock_sender.row.assert_called_once()
    mock_sender.flush.assert_called_once()
