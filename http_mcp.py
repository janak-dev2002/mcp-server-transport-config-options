from fastmcp import FastMCP

mcp = FastMCP("My-MCP-Instance")

@mcp.tool(description="Add two numbers together.")
def add(a: int, b: int) -> int:
    return a + b

@mcp.tool(description="Greet a user by their name.")
def greet(name: str) -> str:
    """Greet someone by name"""
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run(transport="http", port=8000)
