from uuid import UUID

from src.adapters.controllers.exceptions.controller_exceptions_reasons_enum import (
    ControllerExceptionsReasonsEnum,
)
from src.domain.exceptions.track_base_exception import TrackBaseException


class ControllerBaseException(TrackBaseException):
    _reason: ControllerExceptionsReasonsEnum

    def __init__(
        self,
        message: str,
        reason: ControllerExceptionsReasonsEnum = None,
        error_id: UUID = None,
        original_error: Exception = None,
    ):
        super().__init__(
            message=message,
            reason=reason,
            error_id=error_id,
            original_error=original_error,
        )
