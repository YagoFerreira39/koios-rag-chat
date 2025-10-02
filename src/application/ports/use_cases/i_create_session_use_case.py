from abc import ABC, abstractmethod

from src.application.data_types.dtos.session_dto import SessionDto


class ICreateSessionUseCase(ABC):
    @classmethod
    @abstractmethod
    async def create(cls) -> SessionDto:
        pass