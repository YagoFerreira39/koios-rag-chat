from src.application.data_types import base_model_omit_none
from src.application.data_types.responses.base.base_api_response import BaseApiResponse
from src.application.data_types.responses.payload.chat_response_payload import ChatResponsePayload


@base_model_omit_none
class ChatResponse(BaseApiResponse):
    payload: ChatResponsePayload = None