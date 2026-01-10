from fastapi import WebSocket, WebSocketDisconnect

from connection_manager import manager
from connection_manager.websocket_message import WebSocketMessage


async def handle_websocket(websocket: WebSocket,
                           user_id: str = None):
    connected_user_id: str = await manager.connect_user(websocket, user_id)

    try:
        while True:
            data = await websocket.receive_text()
            print(data)

            # ===Here will be bot logic===
            await manager.send_message(WebSocketMessage("Бойся машрумовна"),
                                       connected_user_id)
            # ============================
    except WebSocketDisconnect:
        await manager.disconnect_user(connected_user_id)
