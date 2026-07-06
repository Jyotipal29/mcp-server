import os 
from mcp.client.stdio import stdio_client
from mcp import ClientSession, StdioServerParameters, client
import asyncio
# path tot the mcp server script

mcp_server_script_path = os.path.join(os.path.dirname(__file__), "first_mcp_server_stdio.py")
print(f"Starting MCP server from script: {mcp_server_script_path}")


# create a client session 

server_params = StdioServerParameters(command="python",args=[str(mcp_server_script_path)],env={})

async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # call the fetch tool
          await session.initialize()
          tools = await session.list_tools()
          print(f"Available tools: {tools.tools}")
          result = await session.call_tool("process", arguments={"path": "path/to/data"})
          print(f"Result from process tool: {result}")

if __name__ == "__main__":
    asyncio.run(main())