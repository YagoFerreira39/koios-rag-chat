from abc import ABC, abstractmethod
from typing import Any


class IPineconeRepository(ABC):
    # @classmethod
    # @abstractmethod
    # def upsert(cls, items: list[dict[str, Any]], text_key: str = "a") -> None:
    #     pass

    @classmethod
    @abstractmethod
    def query(cls, query_text: str, top_k: int = 5) -> list[dict]:
        pass
