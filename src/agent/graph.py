"""LangGraph agent with MCP integration - simple single file version."""

from langgraph.graph import StateGraph, MessagesState, START, END

from src.nodes.preprocessing_node import preprocessing_node
from src.nodes.router import should_continue
from src.nodes.agents.kubernetes import kubernetes_agent, kubernetes_tool_node

def graph():
    """Create the graph."""

    # Build graph
    workflow = StateGraph(MessagesState)
    
    # Add nodes
    workflow.add_node("preprocessing", preprocessing_node)
    workflow.add_node("kubernetes_agent", kubernetes_agent)
    workflow.add_node("kubernetes_tools", kubernetes_tool_node)
    
    # Add edges
    workflow.add_edge(START, "preprocessing")
    workflow.add_edge("preprocessing", "kubernetes_agent")
    workflow.add_conditional_edges(
        "kubernetes_agent",
        should_continue,
        {
            "tools": "kubernetes_tools",
            END: END,
        }
    )
    workflow.add_edge("kubernetes_tools", "kubernetes_agent")
    
    return workflow.compile()