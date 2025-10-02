from src.adapters.controllers.exceptions.controller_base_exception import (
    ControllerBaseException,
)
from src.adapters.controllers.exceptions.controller_exceptions_reasons_enum import (
    ControllerExceptionsReasonsEnum,
)




class UnexpectedControllerException(ControllerBaseException):
    _reason = ControllerExceptionsReasonsEnum.UNEXPECTED_EXCEPTION