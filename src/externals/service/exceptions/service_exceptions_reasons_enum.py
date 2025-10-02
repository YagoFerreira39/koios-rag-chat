from enum import IntEnum


class ServiceExceptionsReasonsEnum(IntEnum):
    # RepositoryExceptionsCodes  500-599

    UNABLE_TO_CONNECT_ERROR = 500
    UNEXPECTED_ERROR = 501
    UNABLE_TO_COMMUNICATE_ERROR = 502
    UNABLE_TO_GENERATE_QUERY_EMBEDDING_ERROR = 503
