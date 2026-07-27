"""Simple calculator MCP server built with the official mcp Python SDK."""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Calculator")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide a by b. Raises an error if b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


@mcp.tool()
def power(base: float, exponent: float) -> float:
    """Raise base to the power of exponent."""
    return base**exponent


@mcp.tool()
def square_root(n: float) -> float:
    """Return the square root of a number. Raises an error for negative values."""
    if n < 0:
        raise ValueError("Cannot take the square root of a negative number")
    return n**0.5


if __name__ == "__main__":
    mcp.run()
