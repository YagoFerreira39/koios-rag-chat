from witch_doctor import WitchDoctor

from src.adapters.controllers import controller_error_handler
from src.adapters.ports.controllers.i_ask_rag_controller import IAskRAGController
from src.application.data_types.responses.chat_response import ChatResponse
from src.application.data_types.router_requests.chat_router_request import (
    ChatRouterRequest,
)
from src.application.ports.extensions.i_chat_message_extension import (
    IChatMessageExtension,
)
from src.application.ports.use_cases.i_ask_rag_use_case import IAskRAGUseCase


class AskRAGController(IAskRAGController):
    @classmethod
    @controller_error_handler
    @WitchDoctor.injection
    async def ask(
        cls,
        router_request: ChatRouterRequest,
        session_id: str,
        user_id: str,
        chat_message_extension: IChatMessageExtension,
        ask_rag_use_case: IAskRAGUseCase,
    ) -> ChatResponse:
        request = chat_message_extension.from_router_request_to_request(
            router_request=router_request, session_id=session_id, user_id=user_id
        )

        use_case_response = await ask_rag_use_case.ask(request=request)

        response = chat_message_extension.from_dto_to_response(dto=use_case_response)

        return response
