from src.domain.exceptions.track_base_exception import TrackBaseException
from src.externals.infrastructure.mongodb.exceptions.mongo_db_infrastructure_exceptions_reasons_enum import (
    MongoDbInfrastructureExceptionsReasonsEnum,
)


class MongoDbBaseInfrastructureException(TrackBaseException):
    _reason = MongoDbInfrastructureExceptionsReasonsEnum
