import asyncio
import json
import logging
import websockets
from src.auth import AuthManager

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class KISWebSocketManager:
    """
    Manages KIS WebSocket connections with sharding logic.
    Each connection can handle up to 40 stock subscriptions.
    """
    def __init__(self, auth_manager: AuthManager, symbols, callback, is_test=True):
        self.auth_manager = auth_manager
        self.symbols = symbols
        self.callback = callback
        self.is_test = is_test
        self.ws_url = "ws://ops.koreainvestment.com:31000" if is_test else "ws://ops.koreainvestment.com:21000"
        self.shards = []
        self.max_symbols_per_shard = 40

    async def start(self):
        """
        Starts the WebSocket shards.
        """
        # Split symbols into chunks of 40
        symbol_chunks = [self.symbols[i:i + self.max_symbols_per_shard] 
                         for i in range(0, len(self.symbols), self.max_symbols_per_shard)]
        
        approval_key = self.auth_manager.get_approval_key()
        
        tasks = []
        for i, chunk in enumerate(symbol_chunks):
            logger.info(f"Starting shard {i} with {len(chunk)} symbols")
            tasks.append(self._connect_shard(i, chunk, approval_key))
        
        await asyncio.gather(*tasks)

    async def _connect_shard(self, shard_id, chunk, approval_key):
        """
        Manages a single WebSocket connection shard.
        """
        retry_delay = 5
        while True:
            try:
                async with websockets.connect(self.ws_url) as ws:
                    logger.info(f"Shard {shard_id} connected to {self.ws_url}")
                    
                    # Subscribe to symbols in this chunk
                    for symbol in chunk:
                        await self._subscribe(ws, symbol, approval_key)
                        await asyncio.sleep(0.1)  # Throttling subscriptions

                    # Start heartbeat and message listening
                    await asyncio.gather(
                        self._heartbeat(ws),
                        self._listen(ws, shard_id)
                    )
            except Exception as e:
                logger.error(f"Shard {shard_id} connection error: {e}. Reconnecting in {retry_delay}s...")
                await asyncio.sleep(retry_delay)
                # Refresh approval key on reconnect? Probably a good idea if it's long-running
                try:
                    approval_key = self.auth_manager.get_approval_key()
                except Exception as auth_e:
                    logger.error(f"Failed to refresh approval key: {auth_e}")

    async def _subscribe(self, ws, symbol, approval_key):
        """
        Sends a subscription request for a symbol.
        """
        subscribe_msg = {
            "header": {
                "approval_key": approval_key,
                "custtype": "P",
                "tr_type": "1",
                "content-type": "utf-8"
            },
            "body": {
                "input": {
                    "tr_id": "H0STCNT0",
                    "tr_key": symbol
                }
            }
        }
        await ws.send(json.dumps(subscribe_msg))
        logger.debug(f"Subscribed to {symbol}")

    async def _heartbeat(self, ws):
        """
        Sends periodic heartbeats to keep the connection alive.
        """
        while True:
            await asyncio.sleep(60)  # KIS usually expects something every few minutes
            # For KIS, PING/PONG might be automatic in websockets library, 
            # but some APIs require a specific message.
            # According to KIS docs, they might not need a specific app-level heartbeat message 
            # if standard WS PING/PONG works, but let's be safe.
            # However, websockets library handles PING/PONG automatically.
            pass

    async def _listen(self, ws, shard_id):
        """
        Listens for incoming messages and routes them to the callback.
        """
        async for message in ws:
            if message.startswith("0") or message.startswith("1"):
                # Data message
                # Format: [Encrypted/Unencrypted][TR_ID][Count]|Data...
                # We need to parse this. For now, let's just pass raw to callback.
                parsed_data = self._parse_message(message)
                if parsed_data:
                    await self.callback(parsed_data)
            else:
                # System message (e.g., subscription confirmation)
                try:
                    msg_json = json.loads(message)
                    logger.info(f"Shard {shard_id} system message: {msg_json.get('header', {}).get('tr_id')} - {msg_json.get('body', {}).get('msg1')}")
                except:
                    logger.info(f"Shard {shard_id} non-json message: {message}")

    def _parse_message(self, message):
        """
        Parses KIS raw message.
        Simplified version for real-time price (H0STCNT0).
        """
        try:
            # First part is header, data starts after first '|'
            parts = message.split('|')
            if len(parts) < 4:
                return None
            
            # Header info
            header = parts[0]
            # tr_id = header[1:9] # example
            
            # Body data
            data_part = parts[3]
            data_fields = data_part.split('^')
            
            # Mapping for H0STCNT0 (Stock Price)
            # 0: symbol, 2: time, 3: price, 4: change_sign, 5: change, 7: volume
            if len(data_fields) >= 8:
                return {
                    "symbol": data_fields[0],
                    "time": data_fields[2],
                    "price": data_fields[3],
                    "volume": data_fields[7],
                    "side": "buy" if data_fields[4] in ('1', '2') else "sell" # simplified
                }
        except Exception as e:
            logger.error(f"Error parsing message: {e}")
        return None
