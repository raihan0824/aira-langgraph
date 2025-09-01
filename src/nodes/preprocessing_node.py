from langgraph.graph import MessagesState

async def preprocessing_node(state: MessagesState) -> dict:
    """Preprocessing node."""
    messages = state["messages"]
    print(f"Preprocessing {len(messages)} messages")
    return {"messages": messages}