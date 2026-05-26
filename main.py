from fastmcp import FastMCP
import random

mcp = FastMCP("Remote Math MCP")


@mcp.tool()
def generate_random_number(start: int, end: int) -> int:
    return random.randint(start, end)


@mcp.tool()
def multiply_numbers(a: float, b: float) -> float:
    return a * b


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=8000
    )