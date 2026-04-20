import os
import time
from questdb.ingress import Sender, IngressError
from dotenv import load_dotenv

load_dotenv()

class QuestDBClient:
    def __init__(self):
        self.host = os.getenv("QUESTDB_HOST", "localhost")
        self.port = int(os.getenv("QUESTDB_PORT", "9000"))
        self._table_name = "tickers"

    def insert_ticker(self, symbol, price, volume, side):
        """
        Inserts ticker data into QuestDB using InfluxDB Line Protocol (ILP).
        """
        try:
            with Sender(self.host, self.port) as sender:
                sender.row(
                    self._table_name,
                    symbols={"symbol": symbol, "side": side},
                    columns={"price": float(price), "volume": float(volume)},
                    at=time.time_ns()
                )
                sender.flush()
        except IngressError as e:
            print(f"QuestDB Ingress Error: {e}")
            # In a real app, we might want to retry or log this more robustly
            raise
