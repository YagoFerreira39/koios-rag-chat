from dataclasses import dataclass


@dataclass(slots=True)
class GetSessionRequest:
    session_id: str
    user_id: str
