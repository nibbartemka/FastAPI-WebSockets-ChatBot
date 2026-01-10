from typing import Annotated

from fastapi import APIRouter, WebSocket, Path

from .handlers import handle_websocket


router: APIRouter = APIRouter(prefix="/chat")


@router.websocket("/")
async def start_chat(websocket: WebSocket):
    await handle_websocket(websocket)


@router.websocket("/{user_id}")
async def start_chat_user_id(websocket: WebSocket,
                             user_id: Annotated[str, Path]):
    await handle_websocket(websocket, user_id)
