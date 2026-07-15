from fastapi import Request
from fastapi.responses import JSONResponse


class BFFError(Exception):
    """Base error for the BFF layer."""

    def __init__(self, message: str, status_code: int = 502):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class BackendUnavailableError(BFFError):
    def __init__(self, message: str = "Backend indisponível"):
        super().__init__(message, status_code=503)


class BackendNotFoundError(BFFError):
    def __init__(self, message: str = "Recurso não encontrado no backend"):
        super().__init__(message, status_code=404)


async def bff_error_handler(request: Request, exc: BFFError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.__class__.__name__,
            "message": exc.message,
            "correlation_id": getattr(request.state, "correlation_id", None),
        },
    )
