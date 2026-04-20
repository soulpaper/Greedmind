import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

class AuthManager:
    def __init__(self):
        self.app_key = os.getenv("KIS_APP_KEY")
        self.app_secret = os.getenv("KIS_APP_SECRET")
        
        if not self.app_key or not self.app_secret:
            raise ValueError("Missing KIS credentials (KIS_APP_KEY, KIS_APP_SECRET)")
        
        self._token = None
        self._expires_at = 0

    def get_access_token(self):
        """
        Returns a valid access token. Refreshes if expired or about to expire.
        """
        # Refresh if token is missing or expires in less than 5 minutes (300 seconds)
        if not self._token or (self._expires_at - time.time() < 300):
            self._refresh_token()
        
        return self._token

    def get_approval_key(self):
        """
        Returns a WebSocket approval key.
        """
        url = "https://openapi.koreainvestment.com/oauth2/Approval"
        payload = {
            "grant_type": "client_credentials",
            "appkey": self.app_key,
            "secretkey": self.app_secret
        }
        
        response = requests.post(url, json=payload)
        
        if response.status_code != 200:
            raise Exception(f"Failed to retrieve approval key: {response.text}")
        
        data = response.json()
        return data.get("approval_key")

    def _refresh_token(self):
        """
        Requests a new token from KIS API.
        """
        url = "https://openapi.koreainvestment.com/oauth2/tokenP"
        payload = {
            "grant_type": "client_credentials",
            "appkey": self.app_key,
            "secretkey": self.app_secret
        }
        
        response = requests.post(url, json=payload)
        
        if response.status_code != 200:
            raise Exception(f"Failed to retrieve access token: {response.text}")
        
        data = response.json()
        self._token = data.get("access_token")
        # expires_in is usually in seconds
        expires_in = data.get("expires_in", 0)
        self._expires_at = time.time() + expires_in
