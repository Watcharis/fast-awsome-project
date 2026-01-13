from redis import asyncio as async_redis
from contextlib import asynccontextmanager


def create_redis_client() -> async_redis.Redis:
    """Create and return a Redis asyncio client (no connection opened yet)."""
    connection_pool = async_redis.ConnectionPool(host="localhost", port=6379, db=0, max_connections=10)
    redis_client = async_redis.Redis(connection_pool=connection_pool, decode_responses=True)
    return redis_client


@asynccontextmanager
async def get_redis_client():
    """Async context manager / dependency that yields a Redis client and closes it afterwards."""
    client = create_redis_client()
    try:
        yield client
    finally:
        # close async client when done
        try:
            await client.aclose()
        except Exception:
            # ignore close errors
            pass
    