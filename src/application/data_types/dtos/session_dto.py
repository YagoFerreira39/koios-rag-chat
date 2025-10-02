from dataclasses import dataclass
from datetime import datetime

from src.application.data_types.dtos.message_dto import MessageDto


@dataclass(slots=True)
class SessionDto:
    session_id: str = None
    messages: list[MessageDto] = None
    created_at: datetime = None
