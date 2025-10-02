from abc import ABC, abstractmethod

from src.application.data_types.dtos.chat_dto import ChatDto
from src.application.data_types.requests.chat_request import ChatRequest
from src.application.data_types.responses.chat_response import ChatResponse
from src.application.data_types.router_requests.chat_router_request import (
    ChatRouterRequest,
)
from src.domain.entities.chat_message_entity import ChatMessageEntity
from src.domain.models.chat_message_model import ChatMessageModel


class IChatMessageExtension(ABC):
    @staticmethod
    @abstractmethod
    def from_router_request_to_request(
        router_request: ChatRouterRequest, session_id: str, user_id: str
    ) -> ChatRequest:
        pass

    @staticmethod
    @abstractmethod
    def from_request_to_entity(
        request: ChatRequest, ai_answer: str
    ) -> ChatMessageEntity:
        pass

    @staticmethod
    @abstractmethod
    def from_entity_to_model(entity: ChatMessageEntity) -> ChatMessageModel:
        pass

    @staticmethod
    @abstractmethod
    def create_dto(ai_answer: str) -> ChatDto:
        pass

    @staticmethod
    @abstractmethod
    def from_dto_to_response(dto: ChatDto) -> ChatResponse:
        pass
