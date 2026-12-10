
from agents import Agent, Runner, RunContextWrapper
from dotenv import load_dotenv
from pathlib import Path
from dataclasses import dataclass

load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env", override=True)


# Define user context
@dataclass
class UserContext:
    name: str


# Dynamic instructions
def dynamic_instructions(
    context: RunContextWrapper[UserContext],
    agent: Agent[UserContext]
) -> str:
    return f"The user's name is {context.context.name}. Help them with their questions."


# Create agent
agent = Agent[UserContext](
    name="Hello Agent",
    instructions=dynamic_instructions,
)


# Run agent with user context
result = Runner.run_sync(
    agent,
    "Hey there Agent!",
    context=UserContext(name="Aakash")
)

print(result.final_output)
