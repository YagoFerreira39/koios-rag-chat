from abc import abstractmethod, ABC
from typing import AsyncIterator

from motor.motor_asyncio import AsyncIOMotorCollection


class IMongoDbCollection(ABC):
    @abstractmethod
    async def with_collection(self) -> AsyncIterator[AsyncIOMotorCollection]:
        pass
