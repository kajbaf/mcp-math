"""A small stdio MCP server for arithmetic and scientific functions."""

import math
from typing import Literal

from mcp.server.fastmcp import FastMCP


mcp = FastMCP("mcp-math")


def _format_result(value: float) -> str:
    value = float(value)
    if not math.isfinite(value):
        raise ValueError("The operation has no finite real result.")
    if value == 0:
        return "0"
    if value.is_integer():
        return str(int(value))
    return str(value)


@mcp.tool()
def arithmetic(
    operation: Literal["add", "subtract", "multiply", "divide", "power"],
    a: float,
    b: float,
) -> str:
    """Apply add, subtract, multiply, divide, or power to two numbers."""
    operations = {
        "add": lambda: a + b,
        "subtract": lambda: a - b,
        "multiply": lambda: a * b,
        "divide": lambda: a / b,
        "power": lambda: a**b,
    }
    if operation not in operations:
        raise ValueError(f"Unknown arithmetic operation: {operation}")
    try:
        return _format_result(operations[operation]())
    except (OverflowError, ZeroDivisionError, TypeError, ValueError) as error:
        raise ValueError("The operation has no finite real result.") from error


@mcp.tool()
def scientific(
    operation: Literal[
        "sqrt", "abs", "exp", "log", "log10", "sin", "cos", "tan",
        "asin", "acos", "atan", "floor", "ceil", "round",
    ],
    value: float,
) -> str:
    """Apply a scientific function; trigonometric angles are in radians."""
    operations = {
        "sqrt": math.sqrt,
        "abs": abs,
        "exp": math.exp,
        "log": math.log,
        "log10": math.log10,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "asin": math.asin,
        "acos": math.acos,
        "atan": math.atan,
        "floor": math.floor,
        "ceil": math.ceil,
        # Match JavaScript Math.round: ties go toward positive infinity.
        "round": lambda x: math.floor(x + 0.5),
    }
    if operation not in operations:
        raise ValueError(f"Unknown scientific operation: {operation}")
    try:
        return _format_result(float(operations[operation](value)))
    except (OverflowError, ValueError) as error:
        raise ValueError("The operation has no finite real result.") from error


if __name__ == "__main__":
    mcp.run(transport="stdio")
