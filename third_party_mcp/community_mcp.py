from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os


# {
#     "mcpServer":{
#         "ddg-search":{
#             "command":"uvx",
#             "args":["duckduckgo-mcp-server"],
#         }
#     }
# }

async def main():
    # create instance of the  multi servermpc client 
    client = MultiServerMCPClient(
    #  mcp server config (json)
    {
        "ddg-search":{
            "transport":"stdio",
            "command":"uvx",
            "args":["duckduckgo-mcp-server"],
        },
       
    }
    )

    # list the tools 
    tools = await client.get_tools()
    result = await tools[0].ainvoke({"query":"what is the capital of india"})
    print("this si the result",result)
    # for tool in tools:
    #     print(tool.name,"tool name")
    # print(f"Available tools: {tools}")

if __name__ == "__main__":
    asyncio.run(main())