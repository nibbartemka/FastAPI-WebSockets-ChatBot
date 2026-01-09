from typing import Dict
from asyncio import Lock as AsyncLock
from datetime import datetime
import uuid

from fastapi import WebSocket


class ConnectionManager:
    def __init__(self) -> None:
        self.active_connections: Dict[str, WebSocket] = {}
        self.lock: AsyncLock = AsyncLock()

    async def connect_user(self, websocket: WebSocket,
                           user_id: str = None) -> None:
        await websocket.accept()

        if user_id is None:
            user_id = str(uuid.uuid4())

        async with self.lock:
            self.active_connections[user_id] = websocket

        return user_id

    async def disconnect_user(self, user_id: str) -> str:
        async with self.lock:
            if user_id not in self.active_connections:
                raise ValueError("No such user_id")

            del self.active_connections[user_id]

            return user_id

    async def send_message(self, user_id: str, message: str) -> None:
        if user_id not in self.active_connections:
            raise ValueError("No such user_id")

        try:
            socket: WebSocket = self.active_connections[user_id]
            await socket.send_json({
                "message": message
            })
        except Exception:
            await self.disconnect_user(user_id)


manager: ConnectionManager = ConnectionManager()
