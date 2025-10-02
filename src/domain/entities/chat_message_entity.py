from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal

Role = Literal["user", "assistant", "system"]


@dataclass
class ChatMessageEntity:
    __role: Role
    __user_message: str
    __answer: str = None
    __ts: datetime = field(default_factory=datetime.now)

    def __init__(self, role: Role, user_message: str, answer: str):
        self.__role = role
        self.__user_message = user_message
        self.__answer = answer

    @property
    def role(self) -> str:
        return self.__role

    @property
    def user_message(self) -> str:
        return self.__user_message

    @property
    def answer(self) -> str:
        return self.__answer
