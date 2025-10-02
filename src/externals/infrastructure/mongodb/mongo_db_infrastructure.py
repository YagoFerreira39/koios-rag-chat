import loglifos
import meeseeks
from decouple import config
from motor.motor_asyncio import (
    AsyncIOMotorClient,
)
from pymongo.errors import (
    ConfigurationError,
    ConnectionFailure,
)

from src.externals.infrastructure.mongodb.exceptions.mongo_db_infrastructure_exceptions import (
    MongoDbInfrastructureUnableToConnectException,
    MongoDbInfrastructureUnexpectedException,
)
from src.externals.infrastructure.mongodb.mongo_db_collection import MongoDbCollection
from src.externals.ports.infrastructure.mongodb.i_mongo_db_collection import (
    IMongoDbCollection,
)
from src.externals.ports.infrastructure.mongodb.i_mongo_db_infrastructure import (
    IMongoDbInfrastructure,
)


@meeseeks.OnlyOne()
class MongoDbInfrastructure(IMongoDbInfrastructure):
    def __init__(self):
        self._connection_string = config("MONGODB_STRING_CONNECTION")
        loglifos.debug(
            msg="Creating InfraMongoDb", connection_string=self._connection_string
        )
        self._client: AsyncIOMotorClient = None

    @property
    def client(self):
        if self._client is None:
            loglifos.debug(
                msg="Creating a AsyncIOMotorClient instance",
                _str_connection=self._connection_string,
            )
            try:
                self._client = AsyncIOMotorClient(self._connection_string)
            except (
                ConfigurationError,
                ConnectionFailure,
            ) as original_error:
                loglifos.debug(msg="Cleaning AsyncIOMotorClient client.")
                raise MongoDbInfrastructureUnableToConnectException(
                    message=f"Fail to connect to uri: {self._connection_string}",
                    original_error=original_error,
                ) from original_error
            except Exception as original_error:
                raise MongoDbInfrastructureUnexpectedException(
                    message="Unexpected MongoDbInfrastructure Error.",
                    original_error=original_error,
                ) from original_error
        return self._client

    def require_collection(self, database: str, collection: str) -> IMongoDbCollection:
        return MongoDbCollection(
            client=self.client, database=database, collection=collection
        )

    def get_client(self) -> AsyncIOMotorClient:
        return self.client
