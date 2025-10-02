from src.adapters.extensions.exceptions.extension_exceptions import (
    ExtensionUnexpectedException,
)
from src.application.data_types.dtos.message_dto import MessageDto
from src.application.data_types.dtos.session_dto import SessionDto
from src.application.data_types.requests.get_session_request import GetSessionRequest
from src.application.data_types.responses.payload.message_response_payload import (
    MessageResponsePayload,
)
from src.application.data_types.responses.payload.session_response_payload import (
    SessionResponsePayload,
)
from src.application.data_types.responses.session_response import SessionResponse
from src.application.ports.extensions.i_chat_session_extension import (
    IChatSessionExtension,
)
from src.domain.entities.chat_session_entity import ChatSessionEntity
from src.domain.models.chat_message_model import ChatMessageModel
from src.domain.models.chat_session_model import ChatSessionModel


class ChatSessionExtension(IChatSessionExtension):
    @staticmethod
    def from_database_result_to_model(result: dict) -> ChatSessionModel:
        try:
            messages = [
                ChatMessageModel(
                    role=msg.get("role"),
                    user_message=msg.get("user_message"),
                    answer=msg.get("answer"),
                    created_at=msg.get("ts"),
                )
                for msg in result.get("messages", [])
            ]

            model = ChatSessionModel(
                session_id=result.get("session_id"),
                user_id=result.get("user_id"),
                messages=messages,
            )

            return model

        except Exception as original_exception:
            raise ExtensionUnexpectedException(
                message="Unexpected Extension Exception.",
                original_error=original_exception,
            ) from original_exception

    @staticmethod
    def from_router_request_to_request(
        user_id: str, session_id: str
    ) -> GetSessionRequest:
        try:
            request = GetSessionRequest(session_id=session_id, user_id=user_id)

            return request

        except Exception as original_exception:
            raise ExtensionUnexpectedException(
                message="Unexpected Extension Exception.",
                original_error=original_exception,
            ) from original_exception

    @staticmethod
    def create_entity(user_id: str, session_id: str) -> ChatSessionEntity:
        try:
            entity = ChatSessionEntity(user_id=user_id)

            return entity

        except Exception as original_exception:
            raise ExtensionUnexpectedException(
                message="Unexpected Extension Exception.",
                original_error=original_exception,
            ) from original_exception

    @staticmethod
    def from_entity_to_model(entity: ChatSessionEntity) -> ChatSessionModel:
        try:
            model = ChatSessionModel(user_id=entity.user_id)

            return model

        except Exception as original_exception:
            raise ExtensionUnexpectedException(
                message="Unexpected Extension Exception.",
                original_error=original_exception,
            ) from original_exception

    @staticmethod
    def from_model_to_dto(model: ChatSessionModel) -> SessionDto:
        try:
            messages = [
                MessageDto(
                    role=msg.role,
                    user_message=msg.user_message,
                    answer=msg.answer,
                    created_at=msg.created_at,
                )
                for msg in model.messages
            ]
            dto = SessionDto(session_id=str(model.session_id), messages=messages)

            return dto

        except Exception as original_exception:
            raise ExtensionUnexpectedException(
                message="Unexpected Extension Exception.",
                original_error=original_exception,
            ) from original_exception

    @staticmethod
    def from_dto_to_response(dto: SessionDto) -> SessionResponse:
        try:
            messages = [
                MessageResponsePayload(
                    role=msg.role,
                    user_message=msg.user_message,
                    answer=msg.answer,
                    created_at=msg.created_at,
                )
                for msg in dto.messages
            ]
            payload = SessionResponsePayload(
                session_id=str(dto.session_id), messages=messages
            )
            response = SessionResponse(status=True, payload=payload)

            return response

        except Exception as original_exception:
            raise ExtensionUnexpectedException(
                message="Unexpected Extension Exception.",
                original_error=original_exception,
            ) from original_exception
