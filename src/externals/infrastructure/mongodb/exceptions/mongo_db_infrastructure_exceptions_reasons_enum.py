from enum import IntEnum


class MongoDbInfrastructureExceptionsReasonsEnum(IntEnum):
    # MongoDbInfraExceptionCodes 500-599

    UNEXPECTED_ERROR = 500
    UNABLE_TO_CONNECT_ERROR = 501
    WRITE_ERROR = 502
    READ_ERROR = 503
    UNABLE_TO_COMMUNICATE_ERROR = 504
