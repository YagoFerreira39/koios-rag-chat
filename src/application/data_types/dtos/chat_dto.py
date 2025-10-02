from dataclasses import dataclass
from typing import Optional

from src.application.data_types.dtos.source_chunk_dto import SourceChunkDto


@dataclass(slots=True)
class ChatDto:
    answer: Optional[str] = None
    sources: Optional[list[SourceChunkDto]] = None
