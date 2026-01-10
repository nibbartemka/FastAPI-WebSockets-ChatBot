from abc import ABC, abstractmethod
import uuid


class IdGenerator(ABC):
    @staticmethod
    @abstractmethod
    def generate() -> str:
        pass


class UUIdGenerator:
    @staticmethod
    def generate() -> str:
        return str(uuid.uuid4())
