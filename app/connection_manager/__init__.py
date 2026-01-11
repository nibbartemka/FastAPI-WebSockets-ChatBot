from .connection_manager import ConnectionManager
from .connection_repository import MemoryConnectionRepository
from .id_generator import UUIdGenerator
from .message_sender import WebSocketMessageSender
from .message_repository import RedisMessageRepository
from redis_client import client


manager: ConnectionManager = ConnectionManager(
    MemoryConnectionRepository(),
    UUIdGenerator,
    WebSocketMessageSender,
    RedisMessageRepository(client)
)
