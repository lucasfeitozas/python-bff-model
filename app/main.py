import logging

from fastapi import FastAPI

from app.config import get_settings
from app.exceptions import BFFError, bff_error_handler
from app.middlewares.correlation_id import CorrelationIdMiddleware
from app.middlewares.logging import LoggingMiddleware
from app.middlewares.security_headers import SecurityHeadersMiddleware
from app.routers import users

settings = get_settings()
logging.basicConfig(level=settings.log_level)

app = FastAPI(title=settings.app_name)

# ordem importa: correlation_id precisa rodar antes do logging para o log já ter o id
app.add_middleware(LoggingMiddleware)
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(CorrelationIdMiddleware)

app.add_exception_handler(BFFError, bff_error_handler)

app.include_router(users.router)


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}
