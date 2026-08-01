from fastmcp import FastMCP

# Create an MCP server instance named "Math Server"
mcp = FastMCP("Math Server")

@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """
    Add two numbers together.
    
    Args:
        a: The first number.
        b: The second number.
    """
    return a + b

if __name__ == "__main__":
    mcp.run()
