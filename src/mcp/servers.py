from langchain_mcp_adapters.client import MultiServerMCPClient
from typing import List, Any
from schema.config import Config
import asyncio
import concurrent.futures

async def get_mcp_tools(config: Config) -> List[Any]:
    """Get MCP tools from server."""
    try:
        client = MultiServerMCPClient({
            config.mcp_server_name: {
                "transport": "sse",
                "url": config.mcp_sse_url
            }
        })
        tools = await client.get_tools()
        print(f"Retrieved {len(tools)} MCP tools")
        return tools
    except Exception as e:
        print(f"Error connecting to MCP server: {e}")
        return []


def sync_get_tools(config: Config) -> List[Any]:
    """Get MCP tools synchronously."""
    def runner():
        return asyncio.run(get_mcp_tools(config))
    
    with concurrent.futures.ThreadPoolExecutor() as executor:
        future = executor.submit(runner)
        return future.result()