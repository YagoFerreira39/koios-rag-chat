from typing import Optional

from pydantic import BaseModel

from src.application.data_types import base_model_omit_none
from src.application.data_types.responses.payload.source_chunk_payload import (
    SourceChunkPayload,
)


@base_model_omit_none
class ChatResponsePayload(BaseModel):
    answer: Optional[str] = None
    sources: Optional[list[SourceChunkPayload]] = None
