from src.externals.infrastructure.mongodb.exceptions.mongo_db_base_infrastructure_exception import (
    MongoDbBaseInfrastructureException,
)
from src.externals.infrastructure.mongodb.exceptions.mongo_db_infrastructure_exceptions_reasons_enum import (
    MongoDbInfrastructureExceptionsReasonsEnum,
)


class MongoDbInfrastructureUnableToConnectException(MongoDbBaseInfrastructureException):
    _reason = MongoDbInfrastructureExceptionsReasonsEnum.UNABLE_TO_CONNECT_ERROR


class MongoDbInfrastructureUnexpectedException(MongoDbBaseInfrastructureException):
    _reason = MongoDbInfrastructureExceptionsReasonsEnum.UNEXPECTED_ERROR


class MongoDbInfrastructureConnectionBrokenException(
    MongoDbBaseInfrastructureException
):
    _reason = MongoDbInfrastructureExceptionsReasonsEnum.UNABLE_TO_COMMUNICATE_ERROR


class MongoDbInfrastructureWriteException(MongoDbBaseInfrastructureException):
    _reason = MongoDbInfrastructureExceptionsReasonsEnum.WRITE_ERROR


class MongoDbInfrastructureReadException(MongoDbBaseInfrastructureException):
    _reason = MongoDbInfrastructureExceptionsReasonsEnum.READ_ERROR
