import asyncio
from google.adk import Agent
from google.adk.tools import FunctionTool

class ToolContext:
    """Shared context for stateful tools"""
    def __init__(self):
        self.history = []
        self.variables = {}

context = ToolContext()

@FunctionTool
def store_variable(name: str, value: str) -> str:
    context.variables[name] = value
    context.history.append(f"Stored {name}={value}")
    return f"Stored '{name}' = '{value}'"

@FunctionTool
def get_variable(name: str) -> str:
    if name in context.variables:
        return context.variables[name]
    return f"Variable '{name}' not found"

@FunctionTool
def list_variables() -> dict:
    return context.variables.copy()

stateful_agent = Agent(
    model="gemini-2.0-flash",
    name="memory_agent",
    instruction="""You can store and retrieve information.

Use store_variable to remember things.
Use get_variable to recall stored information.
Use list_variables to see all stored data.""",
    tools=[store_variable, get_variable, list_variables]
)

async def main():
    await stateful_agent.run("Remember that my name is Alice")
    await stateful_agent.run("Store my favorite color as blue")
    response = await stateful_agent.run("What variables do you have stored?")
    print(response)

if __name__ == "__main__":
    asyncio.run(main())
