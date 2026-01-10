from fastapi import WebSocket

from .connection_repository import ConnectionRepository
from .message_sender import WebSocketMessageSender, Connection
from .id_generator import IdGenerator
from .websocket_message import WebSocketMessage


class ConnectionManager:
    def __init__(
        self,
        repository: ConnectionRepository,
        id_generator: IdGenerator,
        message_sender: WebSocketMessageSender,
    ) -> None:
        self.repository = repository
        self.id_generator = id_generator
        self.message_sender = message_sender

    async def connect_user(self, websocket: WebSocket,
                           user_id: str = None) -> str:
        await websocket.accept()

        if user_id is None:
            user_id = self.id_generator.generate()

        await self.repository.add(user_id, websocket)
        return user_id

    async def disconnect_user(self, user_id: str) -> None:
        await self.repository.delete(user_id)

    async def send_message(self, message: WebSocketMessage,
                           user_id: str) -> None:
        socket: WebSocket = await self.repository.get_socket(user_id)
        if socket:
            await self.message_sender.send_personal(user_id, socket, message)

    async def broadcast(self, message: WebSocketMessage,
                        user_ids: list[str]) -> None:
        connections: list[Connection] = [
            (user_id, socket) for user_id in user_ids
            if (socket := await self.repository.get_socket(user_id))
        ]

        await self.message_sender.send_broadcast(message, connections)
