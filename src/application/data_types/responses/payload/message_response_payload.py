from datetime import datetime
from typing import Optional

from pydantic import BaseModel

from src.application.data_types import base_model_omit_none


@base_model_omit_none
class MessageResponsePayload(BaseModel):
    role: Optional[str] = None
    user_message: Optional[str] = None
    answer: Optional[str] = None
    created_at: Optional[datetime] = None
