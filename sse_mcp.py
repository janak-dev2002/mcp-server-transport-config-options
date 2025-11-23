from fastmcp import FastMCP

mcp = FastMCP("My-MCP-Instance")

@mcp.tool
def add(a: int, b: int) -> int:
    return a + b

@mcp.tool()
def greet(name: str) -> str:
    """Greet someone by name"""
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run(transport="sse", port=8000)
