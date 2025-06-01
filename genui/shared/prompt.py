import logging
from collections.abc import Callable
from pathlib import Path
from typing import Any, Literal, Sequence

from jinja2 import (
    BaseLoader,
    BytecodeCache,
    Environment,
    Template,
    defaults,
    ext,
    meta,
    runtime,
)


class RenderError(ValueError):
    def __init__(self, missing_variables: set[str], extra_variables: set[str]) -> None:
        self.msg = f"Missing variables required by template:\n{missing_variables}."
        if extra_variables:
            self.msg += f"\nExtra variables would be ignored:\n{extra_variables}"

        super().__init__(self.msg, missing_variables, extra_variables)


class EnvironmentError(RuntimeError):
    def __init__(self, *args) -> None:
        super().__init__(*args)


class PromptTemplate:
    def __init__(
        self,
        variables: set[str],
        template: Template,
    ) -> None:
        self.variables = variables
        self.template = template


class Prompt:
    _cached_templates = {}
    _env: Environment | None = None

    @classmethod
    def setup(
        cls,
        block_start_string: str = defaults.BLOCK_START_STRING,
        block_end_string: str = defaults.BLOCK_END_STRING,
        variable_start_string: str = defaults.VARIABLE_START_STRING,
        variable_end_string: str = defaults.VARIABLE_END_STRING,
        comment_start_string: str = defaults.COMMENT_START_STRING,
        comment_end_string: str = defaults.COMMENT_END_STRING,
        line_statement_prefix: str | None = defaults.LINE_STATEMENT_PREFIX,
        line_comment_prefix: str | None = defaults.LINE_COMMENT_PREFIX,
        trim_blocks: bool = defaults.TRIM_BLOCKS,
        lstrip_blocks: bool = defaults.LSTRIP_BLOCKS,
        newline_sequence: Literal["\n", "\r\n", "\r"] = defaults.NEWLINE_SEQUENCE,
        keep_trailing_newline: bool = defaults.KEEP_TRAILING_NEWLINE,
        extensions: Sequence[str | type[ext.Extension]] = (),
        optimized: bool = True,
        undefined: type[runtime.Undefined] = runtime.Undefined,
        finalize: Callable[..., Any] | None = None,
        autoescape: bool | Callable[[str | None], bool] = False,
        loader: BaseLoader | None = None,
        cache_size: int = 400,
        auto_reload: bool = True,
        bytecode_cache: BytecodeCache | None = None,
        enable_async: bool = False,
    ):
        if cls._env:
            logging.warning("Called `setup` with environment already configured")
            return

        cls._env = Environment(
            block_start_string=block_start_string,
            block_end_string=block_end_string,
            variable_start_string=variable_start_string,
            variable_end_string=variable_end_string,
            comment_start_string=comment_start_string,
            comment_end_string=comment_end_string,
            line_statement_prefix=line_statement_prefix,
            line_comment_prefix=line_comment_prefix,
            trim_blocks=trim_blocks,
            lstrip_blocks=lstrip_blocks,
            newline_sequence=newline_sequence,
            keep_trailing_newline=keep_trailing_newline,
            extensions=extensions,
            optimized=optimized,
            undefined=undefined,
            finalize=finalize,
            autoescape=autoescape,
            loader=loader,
            cache_size=cache_size,
            auto_reload=auto_reload,
            bytecode_cache=bytecode_cache,
            enable_async=enable_async,
        )

    @classmethod
    def load(cls, *, path: Path) -> PromptTemplate:
        if cls._env is None:
            raise EnvironmentError(
                "Prompt environment must be set before loading or rendering templates"
            )

        if prompt_template := cls._cached_templates.get(path):
            return prompt_template

        with open(path) as f:
            content = f.read()

        parsed_ast = cls._env.parse(content)
        variables = meta.find_undeclared_variables(parsed_ast)
        template = cls._env.from_string(content)

        prompt_template = PromptTemplate(
            variables=variables,
            template=template,
        )
        cls._cached_templates[path] = prompt_template
        return prompt_template

    @classmethod
    def render(cls, *, path: Path, strict: bool = False, **kwargs) -> str:
        prompt_template = cls.load(path=path)
        if not strict:
            return prompt_template.template.render(kwargs)

        missing_variables = prompt_template.variables.difference(kwargs.keys())
        if missing_variables:
            extra_variables = set(kwargs.keys()).difference(prompt_template.variables)
            raise RenderError(missing_variables, extra_variables)

        return prompt_template.template.render(kwargs)
