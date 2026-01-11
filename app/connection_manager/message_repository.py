from abc import ABC, abstractmethod
from asyncio import Lock as AsyncLock
import json

from .websocket_message import WebSocketMessage
from redis_client import RedisClient


class MessageRepository(ABC):
    @abstractmethod
    async def save_message(self, user_id: str,
                           message: WebSocketMessage) -> None:
        pass

    @abstractmethod
    async def delete_all_messages(self, user_id: str) -> None:
        pass

    @abstractmethod
    async def get_messages(self, user_id: str) -> list[WebSocketMessage]:
        pass


class DummyMessageRepository(MessageRepository):
    async def save_message(self, user_id: str,
                           message: WebSocketMessage) -> None:
        pass

    async def delete_all_messages(self, user_id: str) -> None:
        pass

    async def get_messages(self, user_id: str) -> list[WebSocketMessage]:
        pass


class MemoryMessageRepository(MessageRepository):
    def __init__(self) -> None:
        self.storage: dict[str, list[WebSocketMessage]] = {}
        self.lock: AsyncLock = AsyncLock()

    async def save_message(self, user_id: str,
                           message: WebSocketMessage) -> None:
        async with self.lock:
            if user_id in self.storage:
                self.storage[user_id].append(message)
            else:
                self.storage[user_id] = []

    async def delete_all_messages(self, user_id: str) -> None:
        async with self.lock:
            self.storage.pop(user_id, None)

    async def get_messages(self, user_id: str) -> list[WebSocketMessage]:
        async with self.lock:
            return self.storage[user_id]


class RedisMessageRepository(MessageRepository):
    def __init__(self, redis_client: RedisClient):
        self.redis = redis_client

    async def save_message(self, user_id: str,
                           message: WebSocketMessage) -> None:
        redis = await self.redis.get_connection()
        await redis.rpush(user_id, message.to_json())

    async def get_messages(self, user_id: str) -> list[WebSocketMessage]:
        redis = await self.redis.get_connection()
        messages_json = await redis.lrange(user_id, 0, -1)
        return [WebSocketMessage(**json.loads(msg)) for msg in messages_json]

    async def delete_all_messages(self, user_id: str) -> None:
        redis = await self.redis.get_connection()
        await redis.delete(user_id)
