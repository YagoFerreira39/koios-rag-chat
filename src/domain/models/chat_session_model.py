from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal, Optional

from bson import ObjectId

from src.domain.models.chat_message_model import ChatMessageModel

Role = Literal["user", "assistant", "system"]


@dataclass(slots=True)
class ChatSessionModel:
    session_id: ObjectId = field(default_factory=ObjectId)
    user_id: Optional[str] = None
    messages: list[ChatMessageModel] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)

    def __as_dict(self) -> dict:
        _messages = []
        for msg in self.messages:
            _messages.append(msg.to_insert())

        model_dict = {
            "_id": self.session_id,
            "user_id": self.user_id,
            "messages": _messages,
        }

        return model_dict

    def to_insert(self) -> dict:
        __to_insert = self.__as_dict()
        __to_insert["created_at"] = self.created_at

        return __to_insert
