from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class ChatMessageModel:
    role: str
    user_message: str
    answer: str = None
    created_at: datetime = field(default_factory=datetime.now)

    def __as_dict(self) -> dict:
        model_dict = {
            "role": self.role,
            "user_message": self.user_message,
            "answer": self.answer,
        }

        return model_dict

    def to_insert(self) -> dict:
        __to_insert = self.__as_dict()
        __to_insert["created_at"] = self.created_at

        return __to_insert
