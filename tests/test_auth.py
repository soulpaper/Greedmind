import pytest
import os
from src.auth import AuthManager

def test_auth_manager_init(monkeypatch):
    monkeypatch.setenv("KIS_APP_KEY", "test_key")
    monkeypatch.setenv("KIS_APP_SECRET", "test_secret")
    
    auth = AuthManager()
    assert auth.app_key == "test_key"
    assert auth.app_secret == "test_secret"

def test_auth_manager_missing_env(monkeypatch):
    monkeypatch.delenv("KIS_APP_KEY", raising=False)
    monkeypatch.delenv("KIS_APP_SECRET", raising=False)
    
    with pytest.raises(ValueError, match="Missing KIS credentials"):
        AuthManager()

def test_get_access_token(monkeypatch, requests_mock):
    monkeypatch.setenv("KIS_APP_KEY", "test_key")
    monkeypatch.setenv("KIS_APP_SECRET", "test_secret")
    
    auth = AuthManager()
    
    # Mocking KIS OAuth2 endpoint
    mock_response = {
        "access_token": "mock_token",
        "expires_in": 86400,
        "token_type": "Bearer"
    }
    requests_mock.post("https://openapi.koreainvestment.com/oauth2/tokenP", json=mock_response)
    
    token = auth.get_access_token()
    assert token == "mock_token"
    assert auth._token == "mock_token"

def test_token_refresh_logic(monkeypatch, requests_mock, mocker):
    monkeypatch.setenv("KIS_APP_KEY", "test_key")
    monkeypatch.setenv("KIS_APP_SECRET", "test_secret")
    
    auth = AuthManager()
    
    # Set token that expires soon (in 4 minutes)
    auth._token = "old_token"
    auth._expires_at = mocker.patch("time.time", return_value=1000).return_value + 240
    
    # Mocking KIS OAuth2 endpoint for refresh
    mock_response = {
        "access_token": "new_token",
        "expires_in": 86400,
        "token_type": "Bearer"
    }
    requests_mock.post("https://openapi.koreainvestment.com/oauth2/tokenP", json=mock_response)
    
    # Since it expires in 4 minutes (< 5 minutes), it should refresh
    token = auth.get_access_token()
    assert token == "new_token"
