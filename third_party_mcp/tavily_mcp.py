
from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
import os
from dotenv import load_dotenv
load_dotenv()



async def main():
    # create instance of the  multi servermpc client 
    client = MultiServerMCPClient(
    #  mcp server config (json)
    {
        "tavily-remote-mcp":{
            "transport":"streamable-http",
            "url":"https://mcp.tavily.com/mcp/?tavilyApiKey=" + os.getenv("TAVILY_API_KEY")
        },
       
    }
    )

    # list the tools 
    tools = await client.get_tools()
    # result = await tools[0].ainvoke({"query":"what is the capital of india"})
    # print("this si the result",result)
    for tool in tools:
        print(tool.name,"tool name")

    tool_search = [tool for tool in tools if tool.name == "tavily_search"][0]
    result = await tool_search.ainvoke({"query":"what is the capital of india"})
    print("this si the result",result)
    print(f"Available tools: ",len(tools))

if __name__ == "__main__":
    asyncio.run(main())