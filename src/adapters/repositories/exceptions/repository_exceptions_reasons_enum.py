from enum import IntEnum


class RepositoryExceptionsReasonsEnum(IntEnum):
    # RepositoryExceptionsCodes  200-299

    FAIL_TO_RETRIEVE_INFORMATION = 200
    FAIL_TO_INSERT = 201
    FAIL_TO_UPDATE = 202
    FAIL_TO_DELETE = 203
    UNEXPECTED_EXCEPTION = 204
    EXTENSION_CONVERSION_EXCEPTION = 205
    FAIL_TO_STORE_VECTORS_ERROR = 206
