from fastmcp import FastMCP


mcp = FastMCP()


@mcp.tool()
def fetch():
    """
    use this tool to fetch data from the source
    """
    return {"data":"hello MCP"}


@mcp.tool()
def process(path: str):
    """
    use this tool to process data
    """
    return {"processed_data": "data has been processed:" + path}


if __name__ == "__main__":
    """
     Run the MCP server
    """
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8050)