from pathlib import Path

from agents import Agent, Runner

from genui.shared.prompt import Prompt

from .schemas import HTMLContext, OutputSchema
from .utils import render_component


async def generate_content(html_page: str, instructions: str, context: dict) -> str:
    Prompt.setup()

    agent_instructions = Prompt.render(
        path=Path("resources/prompts/generate-html-instructions.j2"),
    )
    html_generator = Agent(
        name="html_generator",
        model="o4-mini",
        instructions=agent_instructions,
        output_type=OutputSchema,
    )

    response = await Runner.run(
        starting_agent=html_generator,
        input=[{"role": "user", "content": instructions}],
        context=HTMLContext(
            html_source=html_page,
            html_context=context,
        ),
    )
    output = response.final_output_as(OutputSchema)
    return render_component(output.component)
