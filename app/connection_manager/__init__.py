from .connection_manager import ConnectionManager
from .connection_repository import MemoryConnectionRepository
from .id_generator import UUIdGenerator
from .message_sender import WebSocketMessageSender


manager: ConnectionManager = ConnectionManager(
    MemoryConnectionRepository(),
    UUIdGenerator,
    WebSocketMessageSender()
)
