from fastapi import WebSocket, WebSocketDisconnect

from connection_manager import manager
from connection_manager.websocket_message import (BotMessageFactory, 
                                                  UserMessageFactory)


async def handle_websocket(websocket: WebSocket,
                           user_id: str = None):
    connected_user_id: str = await manager.connect_user(websocket, user_id)

    try:
        while True:
            message_text = await websocket.receive_text()

            message = UserMessageFactory.create_message(message_text,
                                                        connected_user_id)

            await manager.message_repository.save_message(connected_user_id,
                                                          message)

            # ===Here will be bot logic===
            await manager.send_message(BotMessageFactory.create_message("Бойся машрумовна"),
                                       connected_user_id)
            # ============================
    except WebSocketDisconnect:
        await manager.disconnect_user(connected_user_id)
