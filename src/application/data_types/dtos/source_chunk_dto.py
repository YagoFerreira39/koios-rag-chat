from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class SourceChunkDto:
    id: Optional[str] = None
    text: Optional[str] = None
    score: Optional[float] = None
    category: Optional[str] = None
