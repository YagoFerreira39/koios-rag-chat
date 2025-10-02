from bson import ObjectId
from decouple import config
from motor.motor_asyncio import AsyncIOMotorCollection
from pymongo.results import UpdateResult
from witch_doctor import WitchDoctor

from src.adapters.repositories.exceptions.repository_exceptions import (
    FailToInsertException,
    FailToRetrieveInformationException,
)
from src.application.ports.extensions.i_chat_session_extension import (
    IChatSessionExtension,
)
from src.application.ports.repositories.mongodb.i_chat_repository import IChatRepository
from src.domain.models.chat_message_model import ChatMessageModel
from src.domain.models.chat_session_model import ChatSessionModel
from src.externals.infrastructure.mongodb.exceptions.mongo_db_base_infrastructure_exception import (
    MongoDbBaseInfrastructureException,
)
from src.externals.ports.infrastructure.mongodb.i_mongo_db_collection import (
    IMongoDbCollection,
)
from src.externals.ports.infrastructure.mongodb.i_mongo_db_infrastructure import (
    IMongoDbInfrastructure,
)


class ChatRepository(IChatRepository):
    __mongodb_infrastructure: IMongoDbInfrastructure
    __collection: IMongoDbCollection
    __chat_session_extension: IChatSessionExtension

    @WitchDoctor.injection
    def __init__(
        self,
        mongodb_infrastructure: IMongoDbInfrastructure,
        chat_session_extension: IChatSessionExtension,
    ):
        ChatRepository.__mongodb_infrastructure = mongodb_infrastructure
        ChatRepository.__collection = (
            ChatRepository.__mongodb_infrastructure.require_collection(
                database=config("CHAT_DATABASE"),
                collection=config("CHAT_COLLECTION"),
            )
        )
        ChatRepository.__chat_session_extension = chat_session_extension

    @classmethod
    async def create_session(cls, model: ChatSessionModel) -> ChatSessionModel:
        try:
            async with cls.__collection.with_collection() as collection:
                collection: AsyncIOMotorCollection

                await collection.insert_one(model.to_insert())

                return model

        except MongoDbBaseInfrastructureException as original_exception:
            raise FailToInsertException(
                message="Failed to insert session.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    async def get_session(cls, user_id: str, session_id: str) -> ChatSessionModel:
        try:
            async with cls.__collection.with_collection() as collection:
                model = None
                query = {"user_id": user_id, "_id": ObjectId(session_id)}

                if result := await collection.find_one(query):
                    model = cls.__chat_session_extension.from_database_result_to_model(
                        result=result
                    )

                return model

        except MongoDbBaseInfrastructureException as original_exception:
            raise FailToRetrieveInformationException(
                message="Failed to retrieve session.",
                original_error=original_exception,
            ) from original_exception

    @classmethod
    async def insert_message(
        cls, model: ChatMessageModel, session_id: str, user_id: str
    ) -> bool:
        try:
            async with cls.__collection.with_collection() as collection:
                collection: AsyncIOMotorCollection

                to_insert = model.to_insert()
                update_result: UpdateResult = await collection.update_one(
                    {"_id": ObjectId(session_id)},
                    {"$push": {"messages": {**to_insert}}},
                )

                is_content_event_updated = bool(update_result.matched_count) and bool(
                    update_result.modified_count
                )

                return is_content_event_updated

        except MongoDbBaseInfrastructureException as original_exception:
            raise FailToInsertException(
                message="Failed to insert message.",
                original_error=original_exception,
            ) from original_exception
