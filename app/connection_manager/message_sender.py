from typing import TypeAlias

from fastapi import WebSocket

from .websocket_message import WebSocketMessage
from .message_repository import MessageRepository, DummyMessageRepository


Connection: TypeAlias = tuple[str, WebSocket]


class WebSocketMessageSender:
    def __init__(self, message_repository: MessageRepository | None = None):
        if not message_repository:
            message_repository = DummyMessageRepository()
        self.message_repository = message_repository

    async def send_personal(self, user_id: str, socket: WebSocket,
                            message: WebSocketMessage) -> None:
        try:
            await socket.send_json(message.to_dict())
            await self.message_repository.save_message(user_id, message)
        except Exception:
            pass

    async def send_broadcast(self, message: WebSocketMessage,
                             *connections: list[Connection]) -> None:
        for user_id, socket in connections:
            await self.send_personal(user_id, socket, message)

    async def get_messages(self, user_id: str) -> list[WebSocketMessage]:
        return await self.message_repository.get_messages(user_id)
