from abc import ABC, abstractmethod
from typing import Any


class IRAGChatService(ABC):
    @classmethod
    @abstractmethod
    async def ask(cls, message: str) -> dict:
        pass
