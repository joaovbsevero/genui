from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from genui.settings import Settings


def init_app(app: FastAPI, settings: Settings) -> None:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=("*"),
    )
