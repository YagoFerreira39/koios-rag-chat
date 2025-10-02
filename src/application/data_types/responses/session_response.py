from src.application.data_types import base_model_omit_none
from src.application.data_types.responses.base.base_api_response import BaseApiResponse
from src.application.data_types.responses.payload.session_response_payload import (
    SessionResponsePayload,
)


@base_model_omit_none
class SessionResponse(BaseApiResponse):
    payload: SessionResponsePayload = None
