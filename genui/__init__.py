import contextlib

from fastapi import FastAPI
from fastapi import status as s

from genui.settings import Settings

from . import apps
from .dependencies import cors, openai_key


def create_app() -> FastAPI:
    settings = Settings.get()
    app = FastAPI()

    cors.init_app(app, settings)
    openai_key.set_openai_key(settings)
    apps.init_app(app)

    with contextlib.suppress(ModuleNotFoundError):
        from fastapi_mcp import FastApiMCP

        mcp = FastApiMCP(app)
        mcp.mount()

    @app.get("/", status_code=s.HTTP_200_OK, tags=["health"])
    def _() -> dict[str, str]:
        return {"status": "ok"}

    return app
