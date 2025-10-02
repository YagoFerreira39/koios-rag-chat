from src.adapters.repositories.exceptions.repository_base_exception import (
    RepositoryBaseException,
)
from src.adapters.repositories.exceptions.repository_exceptions_reasons_enum import (
    RepositoryExceptionsReasonsEnum,
)


class FailToRetrieveInformationException(RepositoryBaseException):
    _reason = RepositoryExceptionsReasonsEnum.FAIL_TO_RETRIEVE_INFORMATION


class FailToInsertException(RepositoryBaseException):
    _reason = RepositoryExceptionsReasonsEnum.FAIL_TO_INSERT


class FailToUpdateException(RepositoryBaseException):
    _reason = RepositoryExceptionsReasonsEnum.FAIL_TO_UPDATE


class FailToDeleteException(RepositoryBaseException):
    _reason = RepositoryExceptionsReasonsEnum.FAIL_TO_DELETE


class RepositoryUnexpectedException(RepositoryBaseException):
    _reason = RepositoryExceptionsReasonsEnum.UNEXPECTED_EXCEPTION


class ExtensionConversionException(RepositoryBaseException):
    _reason = RepositoryExceptionsReasonsEnum.EXTENSION_CONVERSION_EXCEPTION


class FailToStoreVectorsException(RepositoryBaseException):
    _reason = RepositoryExceptionsReasonsEnum.FAIL_TO_STORE_VECTORS_ERROR
