from dataclasses import dataclass


@dataclass(slots=True)
class ChatRequest:
    message: str
    user_id: str
    session_id: str
