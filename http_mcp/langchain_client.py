from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
async def main():
    # create instance of the  multi servermpc client 
    client = MultiServerMCPClient(
    #  mcp server config (json)
    {
        "data_fetching_mcp_sdtio":{
            "transport":"stdio",
            "command":"python",
            "args":["create_mcp-1/first_mcp_server_stdio.py"],
        },
         "data_fetching_mcp_http":{
            "transport":"streamable-http",
            "url":"http://localhost:8050/mcp",
        }
    }
    )

    # list the tools 
    tools = await client.get_tools()
    print(f"Available tools: {tools}")

if __name__ == "__main__":
    asyncio.run(main())