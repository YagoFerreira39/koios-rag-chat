from abc import ABC

from src.application.data_types.responses.session_response import SessionResponse


class ISessionController(ABC):
    @classmethod
    async def create(cls) -> SessionResponse:
        pass

    @classmethod
    async def get_session(cls, session_id: str, user_id: str) -> SessionResponse:
        pass
