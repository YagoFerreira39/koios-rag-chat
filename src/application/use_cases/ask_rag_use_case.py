from witch_doctor import WitchDoctor

from src.adapters.extensions.exceptions.extension_base_exception import (
    ExtensionBaseException,
)
from src.adapters.repositories.exceptions.repository_base_exception import (
    RepositoryBaseException,
)
from src.application.data_types.dtos.chat_dto import ChatDto
from src.application.data_types.requests.chat_request import ChatRequest
from src.application.exceptions.use_case_base_exception import UseCaseBaseException
from src.application.exceptions.use_case_exceptions import (
    UnexpectedUseCaseException,
    UnableToRetrieveSessionException,
    UnableToInsertMessageException,
)
from src.application.ports.extensions.i_chat_message_extension import (
    IChatMessageExtension,
)
from src.application.ports.extensions.i_chat_session_extension import (
    IChatSessionExtension,
)
from src.application.ports.repositories.mongodb.i_chat_repository import IChatRepository
from src.application.ports.service.i_rag_chat_service import IRAGChatService
from src.application.ports.use_cases.i_ask_rag_use_case import IAskRAGUseCase
from src.domain.entities.chat_message_entity import ChatMessageEntity
from src.domain.entities.chat_session_entity import ChatSessionEntity
from src.domain.models.chat_message_model import ChatMessageModel
from src.domain.models.chat_session_model import ChatSessionModel
from src.externals.service.exceptions.service_base_exception import ServiceBaseException


class AskRAGUseCase(IAskRAGUseCase):
    __chat_repository: IChatRepository
    __chat_session_extension: IChatSessionExtension
    __chat_message_extension: IChatMessageExtension
    __rag_chat_service: IRAGChatService

    @WitchDoctor.injection
    def __init__(
        self,
        chat_repository: IChatRepository,
        chat_session_extension: IChatSessionExtension,
        chat_message_extension: IChatMessageExtension,
        rag_chat_service: IRAGChatService,
    ):
        AskRAGUseCase.__chat_repository = chat_repository
        AskRAGUseCase.__chat_session_extension = chat_session_extension
        AskRAGUseCase.__chat_message_extension = chat_message_extension
        AskRAGUseCase.__rag_chat_service = rag_chat_service

    @classmethod
    async def ask(cls, request: ChatRequest) -> ChatDto:
        try:
            session_model_from_database = await cls.__get_session_from_database(
                request=request
            )

            rag_answer = await cls.__generate_answer(request=request)

            message_model = cls.__create_message_model(
                request=request, ai_answer=rag_answer.get("ai_answer", "")
            )

            await cls.__store_chat_history(
                user_id=request.user_id,
                session_id=str(session_model_from_database.session_id),
                model=message_model,
            )

            dto = cls.__create_dto(message_model=message_model)

            return dto

        except UseCaseBaseException as original_exception:
            raise original_exception

        except Exception as original_exception:
            raise UnexpectedUseCaseException(
                message="An unexpected error occurred.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    async def __get_session_from_database(
        cls, request: ChatRequest
    ) -> ChatSessionModel:
        try:
            session_model_from_database = await cls.__chat_repository.get_session(
                user_id=request.user_id, session_id=request.session_id
            )

            if not session_model_from_database:
                session_entity = cls.__create_session_entity(request=request)
                session_model = cls.__create_session_model(
                    session_entity=session_entity
                )

                await cls.__insert_session(session_model=session_model)
                await cls.__get_session_from_database(request=request)

            return session_model_from_database

        except RepositoryBaseException as original_exception:
            raise UnableToRetrieveSessionException(
                message="Unable to retrieve session.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    def __create_session_entity(cls, request: ChatRequest) -> ChatSessionEntity:
        try:
            session_entity = cls.__chat_session_extension.create_entity(
                user_id=request.user_id
            )
            return session_entity

        except ExtensionBaseException as original_exception:
            raise UnableToRetrieveSessionException(
                message="Unable to create session data object.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    def __create_session_model(
        cls, session_entity: ChatSessionEntity
    ) -> ChatSessionModel:
        try:
            session_model = cls.__chat_session_extension.from_entity_to_model(
                entity=session_entity
            )
            return session_model

        except ExtensionBaseException as original_exception:
            raise UnableToRetrieveSessionException(
                message="Unable to create session data object.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    async def __insert_session(cls, session_model: ChatSessionModel) -> None:
        try:
            await cls.__chat_repository.create_session(model=session_model)

        except RepositoryBaseException as original_exception:
            raise UnableToRetrieveSessionException(
                message="Unable to insert session.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    def __create_message_entity(
        cls, request: ChatRequest, ai_answer: str
    ) -> ChatMessageEntity:
        try:
            message_entity = cls.__chat_message_extension.from_request_to_entity(
                request=request, ai_answer=ai_answer
            )
            return message_entity

        except ExtensionBaseException as original_exception:
            raise UnableToInsertMessageException(
                message="Unable to create message data object.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    async def __generate_answer(cls, request: ChatRequest) -> dict:
        try:
            rag_answer = await cls.__rag_chat_service.ask(message=request.message)
            return rag_answer

        except ServiceBaseException as original_exception:
            raise UnableToInsertMessageException(
                message="Unable to generate answer.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    def __create_message_model(
        cls, request: ChatRequest, ai_answer: str
    ) -> ChatMessageModel:
        try:
            message_entity = cls.__create_message_entity(
                request=request, ai_answer=ai_answer
            )
            message_model = cls.__chat_message_extension.from_entity_to_model(
                entity=message_entity
            )
            return message_model

        except ExtensionBaseException as original_exception:
            raise UnableToInsertMessageException(
                message="Unable to create message data object.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    async def __store_chat_history(
        cls, user_id: str, session_id: str, model: ChatMessageModel
    ):
        try:
            await cls.__chat_repository.insert_message(
                model=model, user_id=user_id, session_id=session_id
            )

        except RepositoryBaseException as original_exception:
            raise UnableToInsertMessageException(
                message="Unable to insert message into database.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    def __create_dto(cls, message_model: ChatMessageModel) -> ChatDto:
        try:
            dto = cls.__chat_message_extension.create_dto(
                ai_answer=message_model.answer
            )
            return dto

        except ExtensionBaseException as original_exception:
            raise UnableToInsertMessageException(
                message="Unable to create message data object.",
                original_error=original_exception,
            ) from original_exception
