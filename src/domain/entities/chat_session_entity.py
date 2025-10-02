from dataclasses import dataclass, field
from typing import Literal, Optional
from src.domain.entities.chat_message_entity import ChatMessageEntity


@dataclass
class ChatSessionEntity:
    __session_id: str = None
    __user_id: Optional[str] = None
    __messages: list[ChatMessageEntity] = field(default_factory=list)

    def __init__(
        self,
        user_id: str,
        messages: list[ChatMessageEntity] = None,
        session_id: str = None,
    ):
        self.__user_id = user_id
        self.__messages = messages if messages else self.__messages
        self.__session_id = session_id

    @property
    def user_id(self) -> str:
        return self.__user_id

    @property
    def messages(self) -> list[ChatMessageEntity]:
        return self.__messages

    @property
    def session_id(self) -> str:
        return self.__session_id
