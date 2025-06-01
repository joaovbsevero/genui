from fastapi import APIRouter


def get_router() -> APIRouter:
    from .router import router

    return router
