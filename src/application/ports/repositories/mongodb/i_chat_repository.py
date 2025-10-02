from abc import ABC, abstractmethod

from src.domain.models.chat_message_model import ChatMessageModel
from src.domain.models.chat_session_model import ChatSessionModel


class IChatRepository(ABC):
    @classmethod
    @abstractmethod
    async def create_session(cls, model: ChatSessionModel) -> ChatSessionModel:
        pass

    @classmethod
    @abstractmethod
    async def get_session(cls, user_id: str, session_id: str) -> ChatSessionModel:
        pass

    @classmethod
    @abstractmethod
    async def insert_message(
        cls, model: ChatMessageModel, session_id: str, user_id: str
    ) -> bool:
        pass
