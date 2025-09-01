from src.nodes.agents import agent_node
from src.mcp.servers import sync_get_tools
from src.config import load_config
from functools import partial
from langgraph.prebuilt import ToolNode
from langchain_openai import ChatOpenAI

config = load_config(mcp_sse_url="http://localhost:8024/mcp-server/sse", # kubernetes mcp sse url
                     mcp_server_name="mcp_kubernetes") 

# Create LLM
llm = ChatOpenAI(
    base_url=config.llm_base_url,
    api_key=config.llm_api_key,
    model=config.llm_model,
    temperature=config.llm_temperature
)

# Get tools
tools = sync_get_tools(config)

# Bind tools to LLM
llm_with_tools = llm.bind_tools(tools)

# Create tool node
kubernetes_tool_node = ToolNode(tools)

# Create agent node with LLM
kubernetes_agent = partial(agent_node, llm_with_tools=llm_with_tools)