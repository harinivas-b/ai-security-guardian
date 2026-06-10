"""
Async MongoDB connection using Motor.
Call connect_db() on startup, close_db() on shutdown.
"""
import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

_client: AsyncIOMotorClient | None = None
_db = None


async def connect_db():
    global _client, _db
    url  = os.getenv("MONGODB_URL", "mongodb://localhost:27017/guardian_db")
    name = url.rstrip("/").split("/")[-1].split("?")[0] or "guardian_db"
    _client = AsyncIOMotorClient(url)
    _db     = _client[name]
    # Ensure indexes
    await _db.threats.create_index([("created_at", -1)])
    await _db.audit_logs.create_index([("timestamp", -1)])
    await _db.policies.create_index([("id", 1)], unique=True)
    print(f"[DB] Connected to MongoDB — database: {name}")


async def close_db():
    global _client
    if _client:
        _client.close()
        print("[DB] MongoDB connection closed")


def get_db():
    """Return the active database handle."""
    if _db is None:
        raise RuntimeError("Database not initialised. Call connect_db() first.")
    return _db
