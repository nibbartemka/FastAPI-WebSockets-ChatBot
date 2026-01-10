from abc import ABC, abstractmethod
from typing import Dict
from asyncio import Lock as AsyncLock

from fastapi import WebSocket


class ConnectionRepository(ABC):
    @abstractmethod
    async def add(self, user_id: str, socket: WebSocket) -> None:
        pass

    @abstractmethod
    async def delete(self, user_id: str) -> None:
        pass

    @abstractmethod
    async def get_socket(self, user_id: str) -> WebSocket:
        pass


class MemoryConnectionRepository(ConnectionRepository):
    def __init__(self) -> None:
        self.active_connections: Dict[str, WebSocket] = {}
        self.lock: AsyncLock = AsyncLock()

    async def add(self, user_id: str, socket: WebSocket) -> None:
        async with self.lock:
            self.active_connections[user_id] = socket

    async def delete(self, user_id: str) -> None:
        async with self.lock:
            self.active_connections.pop(user_id, None)

    async def get_socket(self, user_id: str) -> WebSocket:
        async with self.lock:
            return self.active_connections.get(user_id, None)
