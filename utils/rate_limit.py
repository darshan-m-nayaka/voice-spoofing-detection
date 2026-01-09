from __future__ import annotations

import asyncio
import os
import time
from typing import Callable, Optional

from fastapi import HTTPException, Request

try:
    # redis>=4 provides asyncio client under redis.asyncio
    from redis.asyncio import Redis  # type: ignore
except Exception:
    Redis = None  # type: ignore


class InMemoryTokenBucket:
    """Simple per-key token bucket for rate limiting.

    Not distributed; intended as a fallback when Redis is not available.
    """

    def __init__(self, capacity: int, refill_rate_per_sec: float) -> None:
        self.capacity = capacity
        self.refill_rate_per_sec = refill_rate_per_sec
        self._buckets: dict[str, tuple[float, float]] = {}
        self._lock = asyncio.Lock()

    async def allow(self, key: str) -> bool:
        async with self._lock:
            now = time.monotonic()
            tokens, last = self._buckets.get(key, (float(self.capacity), now))
            # Refill
            elapsed = max(0.0, now - last)
            tokens = min(self.capacity, tokens + elapsed * self.refill_rate_per_sec)
            if tokens >= 1.0:
                tokens -= 1.0
                self._buckets[key] = (tokens, now)
                return True
            self._buckets[key] = (tokens, now)
            return False


class RateLimiter:
    """Redis-backed token bucket with in-memory fallback."""

    def __init__(self, capacity: int = 10, refill_rate_per_sec: float = 1.0) -> None:
        self.capacity = capacity
        self.refill_rate_per_sec = refill_rate_per_sec
        self.redis: Optional[Redis] = None

    async def init(self) -> None:
        redis_url = os.getenv("REDIS_URL") or os.getenv("REDIS_URI")
        if redis_url and Redis is not None:
            try:
                self.redis = Redis.from_url(redis_url, encoding="utf-8", decode_responses=True)
                await self.redis.ping()
            except Exception:
                self.redis = None
        if self.redis is None:
            self.fallback = InMemoryTokenBucket(self.capacity, self.refill_rate_per_sec)
        else:
            self.fallback = None  # type: ignore

    async def allow(self, key: str) -> bool:
        if self.redis is None:
            return await self.fallback.allow(key)  # type: ignore

        # Use Lua script to do atomic token bucket on Redis
        script = (
            "local key = KEYS[1]; "
            "local capacity = tonumber(ARGV[1]); "
            "local refill = tonumber(ARGV[2]); "
            "local now = tonumber(ARGV[3]); "
            "local last = tonumber(redis.call('HGET', key, 'last') or now); "
            "local tokens = tonumber(redis.call('HGET', key, 'tokens') or capacity); "
            "local elapsed = math.max(0, now - last); "
            "tokens = math.min(capacity, tokens + elapsed * refill); "
            "local allowed = 0; "
            "if tokens >= 1 then tokens = tokens - 1; allowed = 1 end; "
            "redis.call('HSET', key, 'tokens', tokens, 'last', now); "
            "redis.call('EXPIRE', key, math.ceil(capacity / math.max(0.001, refill))); "
            "return allowed;"
        )

        now = time.monotonic()
        try:
            allowed = int(
                await self.redis.eval(script, 1, f"ratelimit:{key}", self.capacity, self.refill_rate_per_sec, now)  # type: ignore
            )
            return allowed == 1
        except Exception:
            # Fallback to in-memory on Redis issue
            if not hasattr(self, "fallback"):
                self.fallback = InMemoryTokenBucket(self.capacity, self.refill_rate_per_sec)
            return await self.fallback.allow(key)


def rate_limit_dependency(limiter: RateLimiter, key_func: Callable[[Request], str], error_message: str = "Too Many Requests"):
    async def _dep(request: Request) -> None:
        key = key_func(request)
        allowed = await limiter.allow(key)
        if not allowed:
            raise HTTPException(status_code=429, detail=error_message)
    return _dep


































