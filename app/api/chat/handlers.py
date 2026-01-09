from fastapi import WebSocket, WebSocketDisconnect

from connection_manager import manager


async def handle_websocket(websocket: WebSocket,
                           user_id: str = None):
    connected_user_id: str = await manager.connect_user(websocket, user_id)

    try:
        while True:
            data = await websocket.receive_text()

            # ===Here will be bot logic===
            await manager.send_message(connected_user_id,
                                       data)
            # ============================
    except WebSocketDisconnect:
        manager.disconnect_user(connected_user_id)
