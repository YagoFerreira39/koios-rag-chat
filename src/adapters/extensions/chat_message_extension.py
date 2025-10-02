from src.adapters.extensions.exceptions.extension_exceptions import (
    ExtensionUnexpectedException,
)
from src.application.data_types.dtos.chat_dto import ChatDto
from src.application.data_types.requests.chat_request import ChatRequest
from src.application.data_types.responses.chat_response import ChatResponse
from src.application.data_types.responses.payload.chat_response_payload import (
    ChatResponsePayload,
)
from src.application.data_types.router_requests.chat_router_request import (
    ChatRouterRequest,
)
from src.application.ports.extensions.i_chat_message_extension import (
    IChatMessageExtension,
)
from src.domain.entities.chat_message_entity import ChatMessageEntity
from src.domain.models.chat_message_model import ChatMessageModel


class ChatMessageExtension(IChatMessageExtension):
    @staticmethod
    def from_router_request_to_request(
        router_request: ChatRouterRequest, session_id: str, user_id: str
    ) -> ChatRequest:
        try:
            request = ChatRequest(
                message=router_request.message, user_id=user_id, session_id=session_id
            )

            return request

        except Exception as original_exception:
            raise ExtensionUnexpectedException(
                message="Unexpected Extension Exception.",
                original_error=original_exception,
            ) from original_exception

    @staticmethod
    def from_request_to_entity(
        request: ChatRequest, ai_answer: str
    ) -> ChatMessageEntity:
        try:
            entity = ChatMessageEntity(
                role="user",
                user_message=request.message,
                answer=ai_answer,
            )

            return entity

        except Exception as original_exception:
            raise ExtensionUnexpectedException(
                message="Unexpected Extension Exception.",
                original_error=original_exception,
            ) from original_exception

    @staticmethod
    def from_entity_to_model(entity: ChatMessageEntity) -> ChatMessageModel:
        try:
            model = ChatMessageModel(
                role=entity.role,
                user_message=entity.user_message,
                answer=entity.answer,
            )

            return model

        except Exception as original_exception:
            raise ExtensionUnexpectedException(
                message="Unexpected Extension Exception.",
                original_error=original_exception,
            ) from original_exception

    @staticmethod
    def create_dto(ai_answer: str) -> ChatDto:
        try:
            dto = ChatDto(answer=ai_answer)

            return dto

        except Exception as original_exception:
            raise ExtensionUnexpectedException(
                message="Unexpected Extension Exception.",
                original_error=original_exception,
            ) from original_exception

    @staticmethod
    def from_dto_to_response(dto: ChatDto) -> ChatResponse:
        try:
            payload = ChatResponsePayload(answer=dto.answer)
            response = ChatResponse(
                status=True,
                payload=payload,
            )

            return response

        except Exception as original_exception:
            raise ExtensionUnexpectedException(
                message="Unexpected Extension Exception.",
                original_error=original_exception,
            ) from original_exception
