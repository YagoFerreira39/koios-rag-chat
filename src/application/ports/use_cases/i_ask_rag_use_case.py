from abc import ABC, abstractmethod

from src.application.data_types.dtos.chat_dto import ChatDto
from src.application.data_types.requests.chat_request import ChatRequest


class IAskRAGUseCase(ABC):
    @classmethod
    @abstractmethod
    async def ask(cls, request: ChatRequest) -> ChatDto:
        pass
