from witch_doctor import WitchDoctor

from src.adapters.extensions.exceptions.extension_base_exception import (
    ExtensionBaseException,
)
from src.adapters.repositories.exceptions.repository_base_exception import (
    RepositoryBaseException,
)
from src.application.data_types.dtos.session_dto import SessionDto
from src.application.data_types.requests.get_session_request import GetSessionRequest
from src.application.exceptions.use_case_base_exception import UseCaseBaseException
from src.application.exceptions.use_case_exceptions import (
    UnexpectedUseCaseException,
    UnableToRetrieveSessionException,
)
from src.application.ports.extensions.i_chat_session_extension import (
    IChatSessionExtension,
)
from src.application.ports.repositories.mongodb.i_chat_repository import IChatRepository
from src.application.ports.use_cases.i_get_session_use_case import IGetSessionUseCase
from src.domain.models.chat_session_model import ChatSessionModel


class GetSessionUseCase(IGetSessionUseCase):
    __chat_session_extension: IChatSessionExtension
    __chat_repository: IChatRepository

    @WitchDoctor.injection
    def __init__(
        self,
        chat_session_extension: IChatSessionExtension,
        chat_repository: IChatRepository,
    ):
        GetSessionUseCase.__chat_session_extension = chat_session_extension
        GetSessionUseCase.__chat_repository = chat_repository

    @classmethod
    async def get(cls, request: GetSessionRequest) -> SessionDto:
        try:
            model = await cls.__get_session_from_database(request=request)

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
    async def __get_session_from_database(
        cls, request: GetSessionRequest
    ) -> ChatSessionModel:
        try:
            model = await cls.__chat_repository.get_session(
                user_id=request.user_id, session_id=request.session_id
            )
            return model

        except RepositoryBaseException as original_exception:
            raise UnableToRetrieveSessionException(
                message="Unable to retrieve session.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    def __create_dto(cls, model: ChatSessionModel) -> SessionDto:
        try:
            dto = cls.__chat_session_extension.from_model_to_dto(model=model)
            return dto

        except ExtensionBaseException as original_exception:
            raise UnableToRetrieveSessionException(
                message="Unable to retrieve session.",
                original_error=original_exception,
            ) from original_exception
