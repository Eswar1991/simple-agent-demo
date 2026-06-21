from langchain_core.tools import tool
from schema.math_schema import AddArgs, MultiplyArgs, PowerArgs

@tool(args_schema=AddArgs)
def add(a: float, b: float) -> float:
    """Adds two numbers together."""
    return a + b

@tool(args_schema=MultiplyArgs)
def multiply(a: float, b: float) -> float:
    """Multiplies two numbers together."""
    return a * b

@tool(args_schema=PowerArgs)
def power(base: float, exponent: float) -> float:
    """Raises a base number to the power of an exponent."""
    return base ** exponent

local_tools = [add, multiply, power]
tools_map = {t.name: t for t in local_tools}
