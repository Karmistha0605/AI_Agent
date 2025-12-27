import asyncio
from google.adk import Agent
from google.adk.tools import FunctionTool

@FunctionTool
def convert_temperature(value: float, from_unit: str, to_unit: str) -> dict:
    """Convert temperature between Celsius, Fahrenheit, and Kelvin.

    Args:
        value: The temperature value to convert.
        from_unit: Source unit ('celsius', 'fahrenheit', or 'kelvin').
        to_unit: Target unit ('celsius', 'fahrenheit', or 'kelvin').

    Returns:
        Dictionary with original and converted values.
    """
    
    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit == 'celsius':
        celsius = value
    elif from_unit == 'fahrenheit':
        celsius = (value - 32) * 5/9
    elif from_unit == 'kelvin':
        celsius = value - 273.15
    else:
        raise ValueError(f"Unknown unit: {from_unit}")

    if to_unit == 'celsius':
        result = celsius
    elif to_unit == 'fahrenheit':
        result = celsius * 9/5 + 32
    elif to_unit == 'kelvin':
        result = celsius + 273.15
    else:
        raise ValueError(f"Unknown unit: {to_unit}")

    return {
        "original": {"value": value, "unit": from_unit},
        "converted": {"value": round(result, 2), "unit": to_unit}
    }

@FunctionTool
def convert_length(value: float, from_unit: str, to_unit: str) -> dict:
    """Convert length between different units.

    Args:
        value: The length value to convert.
        from_unit: Source unit (meters, feet, inches, km, miles, cm).
        to_unit: Target unit (meters, feet, inches, km, miles, cm).

    Returns:
        Dictionary with original and converted values.
    """
    to_meters = {
        'meters': 1,
        'm': 1,
        'feet': 0.3048,
        'ft': 0.3048,
        'inches': 0.0254,
        'in': 0.0254,
        'kilometers': 1000,
        'km': 1000,
        'miles': 1609.34,
        'mi': 1609.34,
        'centimeters': 0.01,
        'cm': 0.01
    }

    from_unit = from_unit.lower()
    to_unit = to_unit.lower()

    if from_unit not in to_meters:
        raise ValueError(f"Unknown unit: {from_unit}")
    if to_unit not in to_meters:
        raise ValueError(f"Unknown unit: {to_unit}")

    meters = value * to_meters[from_unit]
    result = meters / to_meters[to_unit]

    return {
        "original": {"value": value, "unit": from_unit},
        "converted": {"value": round(result, 4), "unit": to_unit}
    }

converter = Agent(
    model="gemini-2.0-flash",
    name="unit_converter",
    instruction="""You are a unit conversion specialist.

Available conversions:
- Temperature: Celsius, Fahrenheit, Kelvin
- Length: meters, feet, inches, km, miles, cm

When converting:
1. Identify the value and units
2. Use the appropriate conversion tool
3. Explain the conversion clearly
4. Provide the result with proper units""",
    tools=[convert_temperature, convert_length]
)

async def main():
    conversions = [
        "Convert 100 Fahrenheit to Celsius",
        "How many kilometers is 26.2 miles?",
        "What is 0 Kelvin in Fahrenheit?",
        "Convert 6 feet to centimeters"
    ]
    for query in conversions:
        response = await converter.run(query)
        print(f"Query: {query}")
        print(f"Response: {response}\n")

if __name__ == "__main__":
    asyncio.run(main())
