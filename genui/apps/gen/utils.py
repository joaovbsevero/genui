from html import escape

from .schemas import Attribute, Component

_VOID_ELEMENTS = {"br", "hr"}


def render_attributes(attrs: list[Attribute]) -> str:
    """
    Convert a list of Attribute models into an HTML attribute string.
    """
    parts = []
    for attr in attrs:
        # Escape attribute names and values to prevent injection
        attr_name = escape(attr.name, quote=True)
        attr_val = escape(attr.value, quote=True)
        parts.append(f'{attr_name}="{attr_val}"')

    return " " + " ".join(parts) if parts else ""


def render_component(comp: Component) -> str:
    """
    Recursively render a Component model into an HTML string.
    """
    tag = comp.type
    attrs = render_attributes(comp.attributes)
    if tag in _VOID_ELEMENTS:
        # Self-closing void element
        return f"<{tag}{attrs} />"

    # Render children recursively
    children_html = "".join(render_component(child) for child in comp.children)
    # Escape label for safe HTML output
    content = escape(comp.label)
    return f"<{tag}{attrs}>{content}{children_html}</{tag}>"
