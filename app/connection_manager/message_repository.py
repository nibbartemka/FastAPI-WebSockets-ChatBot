from abc import ABC, abstractmethod
from asyncio import Lock as AsyncLock

from .websocket_message import WebSocketMessage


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
        self.storage: dict[str, list[WebSocketMessage]] = []
        self.lock: AsyncLock = AsyncLock()

    async def save_message(self, user_id: str,
                           message: WebSocketMessage) -> None:
        async with self.lock:
            self.storage[user_id].append(message)

    async def delete_all_messages(self, user_id: str) -> None:
        async with self.lock:
            self.storage.pop(user_id, None)

    async def get_messages(self, user_id: str) -> list[WebSocketMessage]:
        async with self.lock:
            return self.storage[user_id]
