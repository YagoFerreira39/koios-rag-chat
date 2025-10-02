from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from src.application.data_types import base_model_omit_none
from src.application.data_types.responses.payload.message_response_payload import (
    MessageResponsePayload,
)


@base_model_omit_none
class SessionResponsePayload(BaseModel):
    session_id: Optional[str] = None
    messages: Optional[list[MessageResponsePayload]] = None
    created_at: Optional[datetime] = None
