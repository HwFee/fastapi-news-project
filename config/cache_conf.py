from redis.asyncio import Redis, ConnectionPool
from typing import AsyncIterator
from config.settings import settings

pool = ConnectionPool(
    host=settings.redis_host,
    port=settings.redis_port,
    db=settings.redis_db,
    password=settings.redis_password,
    decode_responses=True,
    max_connections=50,
)


async def get_redis() -> AsyncIterator[Redis]:
    client = Redis(connection_pool=pool)
    try:
        yield client
    finally:
        await client.close()
