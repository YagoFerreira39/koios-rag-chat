from abc import ABC, abstractmethod

from src.application.data_types.responses.chat_response import ChatResponse
from src.application.data_types.router_requests.chat_router_request import (
    ChatRouterRequest,
)


class IAskRAGController(ABC):
    @classmethod
    @abstractmethod
    async def ask(
        cls, router_request: ChatRouterRequest, session_id: str, user_id: str
    ) -> ChatResponse:
        pass
