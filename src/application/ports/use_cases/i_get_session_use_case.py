from abc import ABC, abstractmethod

from src.application.data_types.dtos.session_dto import SessionDto
from src.application.data_types.requests.get_session_request import GetSessionRequest


class IGetSessionUseCase(ABC):
    @classmethod
    @abstractmethod
    async def get(cls, request: GetSessionRequest) -> SessionDto:
        pass
