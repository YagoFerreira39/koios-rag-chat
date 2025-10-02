from http import HTTPStatus

from fastapi import APIRouter
from starlette.routing import Router

from src.adapters.controllers.ask_rag_controller import AskRAGController
from src.adapters.controllers.session_controller import SessionController
from src.application.data_types.responses.chat_response import ChatResponse
from src.application.data_types.responses.session_response import SessionResponse
from src.application.data_types.router_requests.chat_router_request import (
    ChatRouterRequest,
)


class ChatRouter(Router):
    __chat_router = APIRouter(prefix="/chat", tags=["chat"])

    @staticmethod
    def get_router() -> APIRouter:
        return ChatRouter.__chat_router

    @staticmethod
    @__chat_router.post(
        "/sessions",
        response_model=SessionResponse,
        response_model_exclude_none=True,
        status_code=HTTPStatus.CREATED,
    )
    async def create_session():
        response = SessionController.create()
        return response

    @staticmethod
    @__chat_router.get(
        "/sessions/{session_id}/messages/{user_id}",
        response_model=SessionResponse,
        response_model_exclude_none=True,
        status_code=HTTPStatus.OK,
    )
    async def get_session(session_id: str, user_id: str):
        response = SessionController.get_session(user_id=user_id, session_id=session_id)
        return response

    @staticmethod
    @__chat_router.post(
        path="/sessions/{session_id}/messages/{user_id}",
        response_model=ChatResponse,
        response_model_exclude_none=True,
        status_code=HTTPStatus.OK,
    )
    async def send_message(
        router_request: ChatRouterRequest, session_id: str, user_id: str
    ):
        response = await AskRAGController.ask(
            router_request=router_request, user_id=user_id, session_id=session_id
        )
        return response
