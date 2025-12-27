from google.adk.tools import google_search
import datetime

@FunctionTool
def get_current_time() -> str:
    """Get the current date and time.

    Returns:
        Current date and time as a formatted string.
    """
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@FunctionTool
def calculate_days_between(date1: str, date2: str) -> int:
    """Calculate the number of days between two dates.

    Args:
        date1: First date in YYYY-MM-DD format.
        date2: Second date in YYYY-MM-DD format.

    Returns:
        Number of days between the dates (absolute value).
    """
    from datetime import datetime
    d1 = datetime.strptime(date1, "%Y-%m-%d")
    d2 = datetime.strptime(date2, "%Y-%m-%d")
    return abs((d2 - d1).days)

@FunctionTool
def summarize_text(text: str, max_sentences: int = 3) -> str:
    """Create a brief summary of the provided text.

    Args:
        text: The text to summarize.
        max_sentences: Maximum number of sentences in summary.

    Returns:
        A brief summary of the text.
    """
    # Simple extractive summary (first N sentences)
    sentences = text.replace('!', '.').replace('?', '.').split('.')
    sentences = [s.strip() for s in sentences if s.strip()]
    summary = '. '.join(sentences[:max_sentences])
    return summary + '.' if summary else "Unable to summarize."

# Create research assistant
research_assistant = Agent(
    model="gemini-2.0-flash",
    name="research_assistant",
    instruction="""You are a research assistant with multiple capabilities.

    Available tools:
    - google_search: Search the web for information
    - get_current_time: Get current date/time
    - calculate_days_between: Calculate days between dates
    - summarize_text: Summarize long text
    - Calculator tools: add, subtract, multiply, divide

    When researching:
    1. Search for relevant information
    2. Summarize key findings
    3. Cite your sources
    4. Provide dates when relevant""",
    tools=[
        google_search,
        get_current_time,
        calculate_days_between,
        summarize_text,
        add, subtract, multiply, divide
    ]
)

# Test research queries
research_queries = [
    "What's the current time and date?",
    "How many days until New Year's Day 2026?",
    "Search for recent news about AI agents and summarize the key points"
]
async def main():
    for query in research_queries:
        print(f"Query: {query}")
        response = await research_assistant.run(query)
        print(f"Response: {response}\n")
if __name__ == "__main__":
    import asyncio
    asyncio.run(main())