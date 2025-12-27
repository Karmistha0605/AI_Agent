import asyncio
from google.adk import Agent


simple_agent = Agent(
    model="gemini-2.0-flash",
    name="assistant",
    instruction="""You are a friendly assistant named Ada.
    You help users with general questions.
    Keep responses concise and helpful."""
)

async def test_simple_agent():
    response = await simple_agent.run("What's the capital of France?")
    print(f"Agent: {response}")

    response = await simple_agent.run("Tell me an interesting fact about it.")
    print(f"Agent: {response}")

if __name__ == "__main__":
    asyncio.run(test_simple_agent())
