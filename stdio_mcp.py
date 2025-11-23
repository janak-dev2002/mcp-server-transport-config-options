from fastmcp import FastMCP

mcp = FastMCP("My MCP Server",instructions="A simple MCP server using FastMCP for greeting users.")

@mcp.tool(description="Greet a user by their name.")
def greet(name: str) -> str:
    
    return f"Hello from STdIO, {name}!"

if __name__ == "__main__":
    mcp.run()



