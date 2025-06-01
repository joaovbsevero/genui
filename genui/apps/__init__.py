from fastapi import APIRouter, FastAPI

from . import gen


def init_app(app: FastAPI) -> None:
    router = APIRouter(prefix="/api")
    router.include_router(gen.get_router())

    app.include_router(router)
