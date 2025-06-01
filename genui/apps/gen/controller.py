from pathlib import Path

from agents import Agent, Runner

from genui.shared.prompt import Prompt


async def generate_content(html_page: str, instructions: str, context: str) -> str:
    Prompt.setup()

    input = Prompt.render(
        path=Path("resources/prompts/generate-html-input.j2"),
        strict=True,
        html_page=html_page,
        instructions=instructions,
        context=context,
    )

    agent_instructions = Prompt.render(
        path=Path("resources/prompts/generate-html-instructions.j2"),
    )
    html_generator = Agent(
        name="html_generator",
        model="o4-mini",
        instructions=agent_instructions,
    )

    # Mock
    import asyncio

    await asyncio.sleep(5)
    return "Mocked response"

    response = await Runner.run(
        starting_agent=html_generator,
        input=[{"role": "user", "content": input}],
    )
    return response.final_output
