from http import HTTPStatus

from src.application.exceptions.use_case_base_exception import UseCaseBaseException
from src.application.exceptions.use_case_exceptions_reasons_enum import (
    UseCaseExceptionsReasonsEnum,
)


class UnexpectedUseCaseException(UseCaseBaseException):
    _reason = UseCaseExceptionsReasonsEnum.UNEXPECTED_EXCEPTION_ERROR
    _http_status_code = HTTPStatus.INTERNAL_SERVER_ERROR


class UnableToInsertSessionException(UseCaseBaseException):
    _reason = UseCaseExceptionsReasonsEnum.UNABLE_TO_INSERT_SESSION_ERROR


class UnableToInsertMessageException(UseCaseBaseException):
    _reason = UseCaseExceptionsReasonsEnum.UNABLE_TO_INSERT_MESSAGE_ERROR


class UnableToRetrieveSessionException(UseCaseBaseException):
    _reason = UseCaseExceptionsReasonsEnum.UNABLE_TO_RETRIEVE_SESSION_ERROR
