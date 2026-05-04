import json
from datetime import datetime, date
from typing import Any, Awaitable, Callable
from redis.asyncio import Redis


def _default_serializer(obj: Any) -> Any:
    if isinstance(obj, (date, datetime)):
        return obj.isoformat()
    raise TypeError(f"不可序列化的类型:{type(obj)}")


async def cache_get_or_set(
    redis: Redis,
    key: str,
    loader: Callable[
        [], Awaitable[Any]
    ],  # loader 是一个不接受参数的函数,调用后返回一个协程(可以 await)。
    ttl: int,
) -> Any:
    cached = await redis.get(key)
    if cached is not None:
        return json.loads(cached)
    fresh = await loader()
    await redis.set(
        key,
        json.dumps(fresh, default=_default_serializer, ensure_ascii=False),
        ex=ttl,
    )
    return fresh


async def cache_invalidate(redis: Redis, *keys: str) -> None:
    if keys:
        await redis.delete(*keys)


async def cache_invalidate_pattern(redis: Redis, pattern: str) -> None:
    async for key in redis.scan_iter(
        match=pattern, count=200
    ):  # async for用于异步遍历redis.scan_iter返回异步生成器
        await redis.delete(key)
