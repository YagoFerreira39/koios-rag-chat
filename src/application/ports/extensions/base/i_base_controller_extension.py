from abc import ABC, abstractmethod

from starlette.responses import JSONResponse

from src.adapters.controllers.exceptions.controller_base_exception import (
    ControllerBaseException,
)


class IBaseControllerExtension(ABC):
    @staticmethod
    @abstractmethod
    def create_error_response(exception: ControllerBaseException) -> JSONResponse:
        pass
