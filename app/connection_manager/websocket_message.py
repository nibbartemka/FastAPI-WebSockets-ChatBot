from dataclasses import dataclass, asdict
from enum import StrEnum
from datetime import datetime
import json
from abc import ABC, abstractmethod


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
    timestamp: str | None = None
    user_id: str | None = None
    user_type: senderType = senderType.BOT

    def __post_init__(self):
        self.message = self.message.strip()

        if not self.message:
            raise ValueError("Message cannot be empty")

        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()

    def to_dict(self) -> dict:
        return asdict(self)

    def to_json(self) -> str:
        return json.dumps(self.to_dict())


class MessageFactory(ABC):
    @staticmethod
    @abstractmethod
    def create_message(message: str,
                       user_id: str) -> WebSocketMessage:
        pass


class BotMessageFactory(MessageFactory):
    @staticmethod
    def create_message(message: str,
                       user_id: str = None) -> WebSocketMessage:
        return WebSocketMessage(
            message,
            MessageType.TEXT,
            user_id=None,
            user_type=senderType.BOT
        )


class UserMessageFactory(MessageFactory):
    @staticmethod
    def create_message(message: str,
                       user_id: str) -> WebSocketMessage:
        return WebSocketMessage(
            message,
            MessageType.TEXT,
            user_id=user_id,
            user_type=senderType.USER
        )
