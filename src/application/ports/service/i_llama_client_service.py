from abc import ABC, abstractmethod


class ILlamaClientService(ABC):
    @classmethod
    async def generate(cls, prompt: str) -> str:
        pass
