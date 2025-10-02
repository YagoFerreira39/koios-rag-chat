from src.externals.service.exceptions.service_base_exception import ServiceBaseException
from src.externals.service.exceptions.service_exceptions_reasons_enum import (
    ServiceExceptionsReasonsEnum,
)


class OllamaServiceUnableToConnectException(ServiceBaseException):
    _reason = ServiceExceptionsReasonsEnum.UNABLE_TO_CONNECT_ERROR


class OllamaServiceUnexpectedException(ServiceBaseException):
    _reason = ServiceExceptionsReasonsEnum.UNEXPECTED_ERROR


class OllamaServiceConnectionBrokenException(ServiceBaseException):
    _reason = ServiceExceptionsReasonsEnum.UNABLE_TO_COMMUNICATE_ERROR


class UnableToGenerateQueryEmbeddingException(ServiceBaseException):
    _reason = ServiceExceptionsReasonsEnum.UNABLE_TO_GENERATE_QUERY_EMBEDDING_ERROR
