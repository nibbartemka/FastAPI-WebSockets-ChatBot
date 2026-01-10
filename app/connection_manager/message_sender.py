from fastapi import WebSocket

from .websocket_message import WebSocketMessage


class WebSocketMessageSender:
    @classmethod
    async def send_personal(cls, socket: WebSocket,
                            message: WebSocketMessage) -> None:
        try:
            await socket.send_json(message.to_dict())
        except Exception:
            pass

    @classmethod
    async def send_broadcast(cls, message: WebSocketMessage,
                             *sockets: list[WebSocket]) -> None:
        for socket in sockets:
            await cls.send_personal(socket, message)
