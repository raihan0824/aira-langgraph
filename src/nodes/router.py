from langgraph.graph import StateGraph, MessagesState, START, END

def should_continue(state: MessagesState) -> str:
    """Routing logic."""
    messages = state["messages"]
    last_message = messages[-1]
    
    if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
        return "tools"
    return END
