from typing import Union
import math
from google.adk.tools import FunctionTool

@FunctionTool
def safe_divide(a: float, b: float) -> Union[float, str]:
    """Safely divide two numbers with error handling.

    Args:
        a: The numerator.
        b: The denominator.

    Returns:
        The quotient, or an error message if division fails.
    """
    try:
        if b == 0:
            return "Error: Cannot divide by zero"
        result = a / b
        if math.isinf(result):
            return "Error: Result is infinity"
        return round(result, 6)
    except Exception as e:
        return f"Error: {str(e)}"

@FunctionTool
def fetch_data(url: str) -> dict:
    """Fetch data from a URL with error handling.

    Args:
        url: The URL to fetch data from.

    Returns:
        Dictionary with status and data or error message.
    """
    import urllib.request
    import json

    try:
        # Validate URL
        if not url.startswith(('http://', 'https://')):
            return {"status": "error", "message": "Invalid URL format"}

        # Fetch data
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode())
            return {"status": "success", "data": data}

    except urllib.error.URLError as e:
        return {"status": "error", "message": f"Network error: {e.reason}"}
    except json.JSONDecodeError:
        return {"status": "error", "message": "Invalid JSON response"}
    except Exception as e:
        return {"status": "error", "message": str(e)}