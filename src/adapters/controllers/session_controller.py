from witch_doctor import WitchDoctor

from src.adapters.controllers import controller_error_handler
from src.adapters.ports.controllers.i_session_controller import ISessionController
from src.application.data_types.responses.session_response import SessionResponse
from src.application.ports.extensions.i_chat_session_extension import (
    IChatSessionExtension,
)
from src.application.ports.use_cases.i_create_session_use_case import (
    ICreateSessionUseCase,
)
from src.application.ports.use_cases.i_get_session_use_case import IGetSessionUseCase


class SessionController(ISessionController):
    @classmethod
    @controller_error_handler
    @WitchDoctor.injection
    async def create(
        cls,
        create_session_use_case: ICreateSessionUseCase,
        session_extension: IChatSessionExtension,
    ) -> SessionResponse:
        use_case_response = await create_session_use_case.create()

        response = session_extension.from_dto_to_response(dto=use_case_response)

        return response

    @classmethod
    @controller_error_handler
    @WitchDoctor.injection
    async def get_session(
        cls,
        user_id: str,
        session_id: str,
        get_session_use_case: IGetSessionUseCase,
        session_extension: IChatSessionExtension,
    ) -> SessionResponse:
        request = session_extension.from_router_request_to_request(
            user_id=user_id, session_id=session_id
        )
        use_case_response = await get_session_use_case.get(request=request)

        response = session_extension.from_dto_to_response(dto=use_case_response)

        return response
