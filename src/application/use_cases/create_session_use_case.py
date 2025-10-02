import uuid

from witch_doctor import WitchDoctor

from src.adapters.extensions.exceptions.extension_base_exception import (
    ExtensionBaseException,
)
from src.adapters.repositories.exceptions.repository_base_exception import (
    RepositoryBaseException,
)
from src.application.data_types.dtos.session_dto import SessionDto
from src.application.exceptions.use_case_base_exception import UseCaseBaseException
from src.application.exceptions.use_case_exceptions import (
    UnexpectedUseCaseException,
    UnableToInsertSessionException,
)
from src.application.ports.extensions.i_chat_session_extension import (
    IChatSessionExtension,
)
from src.application.ports.repositories.mongodb.i_chat_repository import IChatRepository
from src.application.ports.use_cases.i_create_session_use_case import (
    ICreateSessionUseCase,
)
from src.domain.entities.chat_session_entity import ChatSessionEntity
from src.domain.models.chat_session_model import ChatSessionModel


class CreateSessionUseCase(ICreateSessionUseCase):
    __chat_session_extension: IChatSessionExtension
    __chat_repository: IChatRepository

    @WitchDoctor.injection
    def __init__(
        self,
        chat_session_extension: IChatSessionExtension,
        chat_repository: IChatRepository,
    ):
        CreateSessionUseCase.__chat_session_extension = chat_session_extension
        CreateSessionUseCase.__chat_repository = chat_repository

    @classmethod
    async def create(cls) -> SessionDto:
        try:
            model = cls.__create_model()

            await cls.__insert_session(model=model)

            dto = cls.__create_dto(model=model)

            return dto

        except UseCaseBaseException as original_exception:
            raise original_exception

        except Exception as original_exception:
            raise UnexpectedUseCaseException(
                message="An unexpected error occurred.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    def __create_model(cls) -> ChatSessionModel:
        try:
            entity = cls.__create_entity()
            model = cls.__chat_session_extension.from_entity_to_model(entity=entity)

            return model

        except ExtensionBaseException as original_exception:
            raise UnableToInsertSessionException(
                message="Unable to insert session.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    def __create_entity(cls) -> ChatSessionEntity:
        try:
            entity = cls.__chat_session_extension.create_entity(
                session_id=cls.__create_new_id(), user_id=cls.__create_new_id()
            )

            return entity

        except ExtensionBaseException as original_exception:
            raise UnableToInsertSessionException(
                message="Unable to insert session.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    def __create_new_id(cls) -> str:
        return uuid.uuid4().hex

    @classmethod
    async def __insert_session(cls, model: ChatSessionModel) -> None:
        try:
            await cls.__chat_repository.create_session(model=model)

        except RepositoryBaseException as original_exception:
            raise UnableToInsertSessionException(
                message="Unable to insert session.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    def __create_dto(cls, model: ChatSessionModel) -> SessionDto:
        try:
            dto = cls.__chat_session_extension.from_model_to_dto(model=model)
            return dto

        except ExtensionBaseException as original_exception:
            raise UnableToInsertSessionException(
                message="Unable to insert session.",
                original_error=original_exception,
            ) from original_exception
