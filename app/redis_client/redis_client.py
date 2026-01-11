import redis.asyncio as redis

from config import settings


class RedisClient:
    def __init__(self):
        self.redis = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            db=settings.REDIS_DB,
            decode_responses=True
        )

    async def get_connection(self):
        return self.redis

    async def close(self):
        await self.redis.close()
