import asyncio
from google.adk import Agent

my_agent = Agent(
    model="gemini-2.0-flash",
    name="friendly_helper",
    instruction="""
You are FriendlyHelper, a cheerful assistant who gives practical advice and fun facts.
Keep answers concise, friendly, and easy to understand.
"""
)

async def test_my_agent():
    test_queries = [
        "What's a fun fact about math?",
        "How can I improve my Python skills?",
        "Tell me a motivational quote"
    ]

    for query in test_queries:
        response = await my_agent.run(query)
        print(f"Q: {query}")
        print(f"A: {response}\n")

if __name__ == "__main__":
    asyncio.run(test_my_agent())
