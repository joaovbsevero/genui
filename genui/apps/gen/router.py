from fastapi import APIRouter
from fastapi import status as s

from . import controller
from .schemas import GenerationRequest

router = APIRouter(tags=["html-generation"])


@router.post(
    "/generate",
    status_code=s.HTTP_200_OK,
    responses={
        s.HTTP_200_OK: {
            "description": "Generated HTML content",
            "content": {"text/html": {}},
        },
        s.HTTP_500_INTERNAL_SERVER_ERROR: {
            "description": "An unknown error occurred",
            "content": {"text/plain": {}},
        },
    },
)
async def generate_content(body: GenerationRequest) -> str:
    """
    Generate HTML content with context from the page where it will be inserted.

    Args:
        body (GenerationRequest): The request body containing parameters for content generation.

    Returns:
        Response: The generated HTML content wrapped in a response object.
    """
    response = await controller.generate_content(
        html_page=body.html_page,
        instructions=body.instructions,
        context=body.context,
    )
    return response
