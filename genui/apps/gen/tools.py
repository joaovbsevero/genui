from typing import Any

from agents import RunContextWrapper, function_tool
from bs4 import BeautifulSoup
from lxml import html

from .schemas import HTMLContext


@function_tool
def search_html_xpath(
    ctx: RunContextWrapper[HTMLContext],
    xpath_query: str,
) -> list[str]:
    """
    Search the HTML content using an XPath expression.

    Args:
        xpath_query: XPath expression to execute.
    Returns:
        A list of stringified results from the XPath query.
    """

    if ctx.context.html_tree is None:
        ctx.context.html_tree = html.fromstring(ctx.context.html_source)

    hits = ctx.context.html_tree.xpath(xpath_query)
    return [str(item) for item in hits]


@function_tool
def search_html_css(
    ctx: RunContextWrapper[HTMLContext],
    css_selector: str,
) -> list[str]:
    """
    Search the HTML content using a CSS selector.

    Args:
        css_selector: CSS selector string to match elements.
    Returns:
        A list of HTML snippets matching the selector.
    """

    if ctx.context.html_soup is None:
        ctx.context.html_soup = BeautifulSoup(ctx.context.html_source, "lxml")

    elements = ctx.context.html_soup.select(css_selector)
    return [str(el) for el in elements]


@function_tool
def search_html_js(
    ctx: RunContextWrapper[HTMLContext],
    js_path: str,
) -> list[str]:
    """
    Evaluate a JavaScript Path expression against the HTML content.

    Args:
        js_path: JS expression (e.g., "document.querySelector('a').href").
    Returns:
        A one-element list with the JS evaluation result, or empty if none.
    """

    raise NotImplementedError


@function_tool
def read_html_lines(
    ctx: RunContextWrapper[HTMLContext],
    start_line: int,
    end_line: int,
) -> list[str]:
    """
    Reads the specified range of lines from the HTML page.

    Args:
        start_line: 1-based index of the first line to return (inclusive).
        end_line: 1-based index of the last line to return (inclusive).

    Returns:
        A list of strings, each representing one line from the requested range,
        including their original newline characters.

    Raises:
        ValueError: If the line range is invalid.
    """

    if start_line < 1 or end_line < start_line:
        raise ValueError("Invalid line range: ensure 1 ≤ start_line ≤ end_line")

    if ctx.context.html_lines is None:
        ctx.context.html_lines = ctx.context.html_source.splitlines()

    if end_line > len(ctx.context.html_lines):
        raise ValueError("Invalid line range: end line is bigger than the file")

    # Adjust for 0-based indexing
    # Slice will safely handle end_line beyond EOF without error
    selected = ctx.context.html_lines[start_line - 1 : end_line]
    return selected


@function_tool
def extract_html_metrics(
    ctx: RunContextWrapper[HTMLContext],
) -> dict[str, Any]:
    """
    Compute basic metrics from raw HTML source without DOM parsing.

    Returns:
        A dict containing:
          - length_chars: total number of characters
          - size_bytes: total byte size (UTF-8)
          - line_count: number of lines
          - word_count: number of whitespace-separated tokens
          - avg_line_length: average characters per line (chars/lines, 0 if no lines)
    """

    if ctx.context.html_metadata is not None:
        return ctx.context.html_metadata

    html_content = ctx.context.html_source

    length_chars = len(html_content)
    size_bytes = len(html_content.encode("utf-8"))

    # Count lines
    line_count = html_content.count("\n")

    # Count any whitespace
    word_count = html_content.count(" ")
    avg_line_length = (length_chars // line_count) if line_count > 0 else 0

    ctx.context.html_metadata = {
        "length_chars": length_chars,
        "size_bytes": size_bytes,
        "line_count": line_count,
        "word_count": word_count,
        "avg_line_length": avg_line_length,
    }
    return ctx.context.html_metadata


@function_tool
def inspect_context(
    ctx: RunContextWrapper[HTMLContext],
    json_pointer: str = "/",
) -> dict[str, Any]:
    """
    Provide a summary of the context (or a sub-context) identified by a JSON Pointer.

    Args:
        json_pointer: A JSON Pointer string (per RFC 6901) selecting which part of the
                      context to inspect. "/" or "" returns the top-level context.

    Returns:
        A dict with:
          - pointer: the JSON Pointer used
          - type: the Python type name of the selected value ("dict", "list", etc.)
          - summary:
              If dict:
                - total_keys: number of keys
                - keys: list of key names
              If list:
                - count: number of items
              Otherwise:
                - repr: a short string representation of the value (up to 100 chars)

    Raises:
        KeyError or IndexError if the pointer does not exist.
        IndexError: If a list index is out of range.
        ValueError: If a list index token is not a valid integer.
        TypeError if attempting to traverse a non-container.
    """
    html_context = ctx.context.html_context

    # --- JSON Pointer resolution ---
    # Empty or "/" means root
    if json_pointer in ("", "/"):
        current = html_context
    else:
        tokens = json_pointer.lstrip("/").split("/")
        current: Any = html_context
        for raw in tokens:
            token = raw.replace("~1", "/").replace("~0", "~")
            if isinstance(current, dict):
                current = current[token]
            elif isinstance(current, list):
                idx = int(token)
                current = current[idx]
            else:
                raise TypeError(
                    f"Cannot traverse into {type(current).__name__} at '{token}'"
                )

    # --- Build summary ---
    result: dict[str, Any] = {"pointer": json_pointer, "type": type(current).__name__}

    if isinstance(current, dict):
        result["summary"] = {"total_keys": len(current), "keys": list(current.keys())}
    elif isinstance(current, list):
        result["summary"] = {"count": len(current)}
    else:
        # Primitive or other types
        rep = repr(current)
        result["summary"] = {"repr": rep if len(rep) <= 100 else rep[:100] + "…"}

    return result


@function_tool
def get_context_value(
    ctx: RunContextWrapper[HTMLContext],
    json_pointer: str,
) -> Any:
    """
    Retrieve a value from a nested context object (dicts/lists) using a JSON Pointer.

    Args:
        json_pointer: A JSON Pointer string (e.g. "/user/profile/name" or "/items/2/price").
                      "/" refers to the root (returns the entire context).

    Returns:
        The value at the specified location in the context.

    Raises:
        KeyError or IndexError if the pointer does not exist.
        IndexError: If a list index is out of range.
        ValueError: If a list index token is not a valid integer.
        TypeError if attempting to traverse a non-container.
    """

    html_context = ctx.context.html_context

    # RFC 6901 JSON Pointer decoding
    if json_pointer in ("", "/"):
        return html_context

    # Strip leading slash and split into reference tokens
    tokens = json_pointer.lstrip("/").split("/")

    current: Any = html_context
    for raw_token in tokens:
        # Unescape "~1"->"/" and "~0"->"~"
        token = raw_token.replace("~1", "/").replace("~0", "~")

        if isinstance(current, dict):
            # Dictionary lookup
            current = current[token]
        elif isinstance(current, list):
            # List index lookup
            index = int(token)
            current = current[index]
        else:
            raise TypeError(
                f"Cannot traverse into {type(current).__name__} at token '{token}'"
            )

    return current
