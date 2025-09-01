from langgraph.graph import MessagesState
from src.config import load_config

config = load_config()

async def agent_node(state: MessagesState, llm_with_tools) -> dict:
    """Agent node that processes messages with LLM."""
    messages = state["messages"]
    response = await llm_with_tools.ainvoke(messages)
    return {"messages": [response]}