import asyncio
import websockets
import json


async def chat():
    async with websockets.connect('ws://localhost:8000/chat/') as websocket:
        await websocket.send(json.dumps({"message": "Привет"}))

        response = await websocket.recv()
        print("Ответ:", json.loads(response))

asyncio.run(chat())
