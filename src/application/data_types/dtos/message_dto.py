from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class MessageDto:
    role: str = None
    user_message: str = None
    answer: str = None
    created_at: datetime = None
