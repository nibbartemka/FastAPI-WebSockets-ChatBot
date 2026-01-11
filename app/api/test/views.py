from fastapi import APIRouter
from fastapi.responses import HTMLResponse


router: APIRouter = APIRouter(prefix="/chat")


@router.get("/", response_class=HTMLResponse)
async def test_websocket_page():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>WebSocket ChatBot Test</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
            }
            #chat {
                border: 1px solid #ccc;
                height: 400px;
                overflow-y: auto;
                padding: 10px;
                margin-bottom: 10px;
            }
            .message {
                margin: 5px 0;
                padding: 8px;
                border-radius: 5px;
            }
            .user {
                background-color: #e3f2fd;
                text-align: right;
            }
            .bot {
                background-color: #f1f8e9;
                text-align: left;
            }
            .system {
                background-color: #fff3e0;
                font-style: italic;
            }
            #messageInput {
                width: calc(100% - 100px);
                padding: 10px;
                margin-right: 10px;
            }
            button {
                padding: 10px 20px;
                background-color: #4CAF50;
                color: white;
                border: none;
                cursor: pointer;
            }
        </style>
    </head>
    <body>
        <h1>WebSocket ChatBot Test</h1>
        <div id="chat"></div>
        <div>
            <input type="text" id="messageInput" placeholder="Введите сообщение...">
            <button onclick="sendMessage()">Отправить</button>
            <button onclick="connect()">Подключиться</button>
            <button onclick="disconnect()">Отключиться</button>
        </div>
        
        <script>
            let ws = null;
            const chatDiv = document.getElementById('chat');
            const messageInput = document.getElementById('messageInput');
            
            function addMessage(content, type) {
                const messageDiv = document.createElement('div');
                messageDiv.className = `message ${type}`;
                messageDiv.textContent = `[${type}] ${content}`;
                chatDiv.appendChild(messageDiv);
                chatDiv.scrollTop = chatDiv.scrollHeight;
            }
            
            function connect() {
                if (ws && ws.readyState === WebSocket.OPEN) {
                    addMessage('Уже подключено', 'system');
                    return;
                }
                
                const userId = prompt('Введите ID пользователя (или оставьте пустым для автоматического):') || '';
                const url = userId ? `ws://${window.location.host}/ws/chat/${userId}` : `ws://${window.location.host}/ws/chat/`;
                
                ws = new WebSocket(url);
                
                ws.onopen = () => {
                    addMessage('Подключено к WebSocket', 'system');
                };
                
                ws.onmessage = (event) => {
                    try {
                        const data = JSON.parse(event.data);
                        addMessage(data.message, data.message_type);
                    } catch (e) {
                        addMessage(event.data, 'system');
                    }
                };
                
                ws.onclose = () => {
                    addMessage('Отключено от WebSocket', 'system');
                };
                
                ws.onerror = (error) => {
                    addMessage('Ошибка WebSocket: ' + error, 'system');
                };
            }
            
            function sendMessage() {
                if (!ws || ws.readyState !== WebSocket.OPEN) {
                    addMessage('Не подключено к WebSocket', 'system');
                    return;
                }
                
                const message = messageInput.value.trim();
                if (message) {
                    ws.send(JSON.stringify({ message: message }));
                    addMessage(message, 'user');
                    messageInput.value = '';
                }
            }
            
            function disconnect() {
                if (ws) {
                    ws.close();
                    ws = null;
                }
            }
            
            // Автоподключение при загрузке
            window.onload = connect;
            
            // Отправка по Enter
            messageInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    sendMessage();
                }
            });
        </script>
    </body>
    </html>
    """
