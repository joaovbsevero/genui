from typing import Any, Literal, Self

from bs4 import BeautifulSoup
from pydantic import BaseModel, ConfigDict, Field


class HTMLContext(BaseModel):
    html_source: str
    html_context: dict[str, Any]

    html_tree: Any = None
    html_soup: BeautifulSoup | None = None
    html_lines: list[str] | None = None
    html_metadata: dict[str, int] | None = None

    model_config = ConfigDict(arbitrary_types_allowed=True)


class GenerationRequest(BaseModel):
    html_page: str = Field(
        description="HTML page where the content will be inserted",
    )
    instructions: str = Field(
        description="Custom instructions to guide the content generation",
    )
    context: dict[str, Any] = Field(
        default_factory=dict,
        description="Additional information to contextualize content generation",
    )


class Attribute(BaseModel):
    """Arbitrary attribute for the UI component"""

    name: str = Field(
        description="The name of the attribute, for example onClick or className"
    )
    value: str = Field(description="The value of the attribute")


class Component(BaseModel):
    """Dynamically generated component"""

    type: Literal[
        "h1",
        "p",
        "span",
        "div",
        "article",
        "section",
        "header",
        "footer",
        "ul",
        "li",
        "ol",
        "dl",
        "dt",
        "blockquote",
        "pre",
        "code",
        "figure",
        "table",
        "thread",
        "tbody",
        "caption",
        "colgroup",
        "col",
        "style",
        "hr",
        "br",
    ] = Field(description="Component tag type")
    label: str = Field(description="Component label")
    children: list[Self] = Field(description="Nested components")
    attributes: list[Attribute] = Field(
        description="Arbitrary attributes for the UI component, suitable for any element"
    )


class OutputSchema(BaseModel):
    component: Component = Field(description="Root component")
    reasoning: str = Field(description="Explanation behind the component design")
