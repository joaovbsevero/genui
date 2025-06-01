from pydantic import BaseModel, Field


class GenerationRequest(BaseModel):
    html_page: str = Field(
        description="HTML page where the content will be inserted",
    )
    instructions: str = Field(
        description="Custom instructions to guide the content generation",
    )
    context: str = Field(
        default="",
        description="Additional information to contextualize content generation",
    )
