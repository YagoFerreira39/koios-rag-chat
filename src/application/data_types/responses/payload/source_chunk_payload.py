from typing import Optional

from pydantic import BaseModel

from src.application.data_types import base_model_omit_none


@base_model_omit_none
class SourceChunkPayload(BaseModel):
    id: Optional[str] = None
    text: Optional[str] = None
    score: Optional[float] = None
    category: Optional[str] = None
