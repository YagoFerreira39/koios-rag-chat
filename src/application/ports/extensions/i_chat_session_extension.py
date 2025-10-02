from abc import ABC, abstractmethod

from src.application.data_types.dtos.session_dto import SessionDto
from src.application.data_types.requests.get_session_request import GetSessionRequest
from src.application.data_types.responses.session_response import SessionResponse
from src.domain.entities.chat_session_entity import ChatSessionEntity
from src.domain.models.chat_session_model import ChatSessionModel


class IChatSessionExtension(ABC):
    @staticmethod
    @abstractmethod
    def from_database_result_to_model(result: dict) -> ChatSessionModel:
        pass

    @staticmethod
    @abstractmethod
    def from_router_request_to_request(
        user_id: str,
        session_id: str,
    ) -> GetSessionRequest:
        pass

    @staticmethod
    @abstractmethod
    def create_entity(user_id: str, session_id: str) -> ChatSessionEntity:
        pass

    @staticmethod
    @abstractmethod
    def from_entity_to_model(entity: ChatSessionEntity) -> ChatSessionModel:
        pass

    @staticmethod
    @abstractmethod
    def from_model_to_dto(model: ChatSessionModel) -> SessionDto:
        pass

    @staticmethod
    @abstractmethod
    def from_dto_to_response(dto: SessionDto) -> SessionResponse:
        pass
