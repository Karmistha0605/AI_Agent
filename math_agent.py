import asyncio
import math
from google.adk import Agent
from google.adk.tools import FunctionTool

@FunctionTool
def add(a: float, b: float) -> float:
    return a + b

@FunctionTool
def subtract(a: float, b: float) -> float:
    return a - b

@FunctionTool
def multiply(a: float, b: float) -> float:
    return a * b

@FunctionTool
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

@FunctionTool
def power(base: float, exponent: float) -> float:
    return math.pow(base, exponent)

@FunctionTool
def square_root(n: float) -> float:
    if n < 0:
        raise ValueError("Cannot take square root of negative number")
    return math.sqrt(n)

# Calculator agent
calculator = Agent(
    model="gemini-2.0-flash",
    name="calculator",
    instruction="""You are a helpful calculator assistant. Use math tools to solve problems and show step by step.""",
    tools=[add, subtract, multiply, divide, power, square_root]
)

async def main():
    print("Calculator Agent")
    calc_tests = ["15 + 27", "144 / 12", "sqrt(256)", "2^10"]
    for q in calc_tests:
        response = await calculator.run(f"Calculate {q}")
        print(f"{q} -> {response}")

if __name__ == "__main__":
    asyncio.run(main())