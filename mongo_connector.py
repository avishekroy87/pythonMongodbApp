"""MongoDB connector built on pymongo.

Configuration is read from environment variables (or a .env file):
    MONGODB_URI      Connection string (default: mongodb://localhost:27017)
    MONGODB_DB_NAME  Database name (default: test)
"""
import os
from typing import Optional

from pymongo import MongoClient
from pymongo.database import Database
from pymongo.errors import PyMongoError

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass


class MongoConnector:
    def __init__(
        self,
        uri: Optional[str] = None,
        db_name: Optional[str] = None,
        timeout_ms: int = 5000,
    ):
        self.uri = uri or os.environ.get("MONGODB_URI", "mongodb://localhost:27017")
        self.db_name = db_name or os.environ.get("MONGODB_DB_NAME", "login_app")
        self.timeout_ms = timeout_ms
        self._client: Optional[MongoClient] = None

    def connect(self) -> Database:
        """Open the connection, verify it with a ping, and return the database."""
        if self._client is None:
            self._client = MongoClient(
                self.uri, serverSelectionTimeoutMS=self.timeout_ms
            )
            try:
                self._client.admin.command("ping")
            except PyMongoError:
                self.close()
                raise
        return self._client[self.db_name]

    @property
    def db(self) -> Database:
        return self.connect()

    def close(self) -> None:
        if self._client is not None:
            self._client.close()
            self._client = None

    def __enter__(self) -> Database:
        return self.connect()

    def __exit__(self, exc_type, exc, tb) -> None:
        self.close()


if __name__ == "__main__":
    try:
        with MongoConnector() as db:
            print(f"Connected to database '{db.name}'")
            print("Collections:", db.list_collection_names())
    except PyMongoError as e:
        print(f"Connection failed: {e}")
        raise SystemExit(1)
