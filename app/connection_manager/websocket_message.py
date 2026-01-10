from dataclasses import dataclass, asdict
from enum import StrEnum
from datetime import datetime
import json


class MessageType(StrEnum):
    TEXT = "text"
    SYSTEM = "system"
    ERROR = "error"


class senderType(StrEnum):
    USER = "user"
    BOT = "BOT"


@dataclass
class WebSocketMessage:
    message: str
    message_type: MessageType = MessageType.TEXT
    timestamp: str = datetime.now().isoformat()
    user_id: str | None = None
    user_type: senderType = senderType.BOT

    def to_dict(self) -> dict:
        return asdict(self)

    def to_json(self) -> str:
        return json.dumps(self.to_dict())
