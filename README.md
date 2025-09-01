# AIRA - AI Agent with MCP Integration

A modular LangGraph agent with native MCP (Model Context Protocol) tool integration, specifically designed for Kubernetes operations. Built for easy extension and customization with support for multiple specialized agents.

## Features

- 🤖 **Modular Architecture** - Easy to add new agent types and modify the graph
- 🔧 **MCP Integration** - Native support for MCP tools via SSE endpoint
- ☸️ **Kubernetes Agent** - Specialized agent for Kubernetes operations with dedicated MCP tools
- ⚙️ **Environment Configuration** - All settings configurable via environment variables
- 🧪 **Testing Framework** - Integration and unit test suites
- 📦 **Clean Structure** - Well-organized codebase for easy maintenance

## Project Structure

```
aira/
├── src/
│   ├── agent/
│   │   └── graph.py           # Main workflow graph definition
│   ├── config.py              # Configuration management
│   ├── mcp/
│   │   └── servers.py         # MCP server client and tool management
│   └── nodes/
│       ├── agents/
│       │   ├── __init__.py    # Base agent node implementation
│       │   └── kubernetes.py  # Kubernetes-specific agent
│       ├── preprocessing_node.py  # Message preprocessing
│       └── router.py          # Conditional routing logic
├── schema/
│   └── config.py              # Configuration data classes
├── tests/
│   ├── integration_tests/     # Integration test suite
│   └── unit_tests/           # Unit test suite
├── langgraph.json            # LangGraph configuration
├── pyproject.toml            # Project metadata and dependencies
├── requirements.txt          # Python dependencies
└── README.md
```

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

For development, also install the LangGraph CLI:

```bash
pip install "langgraph-cli[inmem]>=0.2.8"
```

### 2. Configure Environment

Create a `.env` file with your configuration:

```env
# LLM Configuration
LLM_BASE_URL=https://your-llm-endpoint.com/v1
LLM_API_KEY=your-api-key
LLM_MODEL=your-model-name
LLM_TEMPERATURE=0.7

# MCP Server Configuration (for Kubernetes agent)
MCP_SSE_URL=http://localhost:8024/mcp-server/sse
MCP_SERVER_NAME=mcp_kubernetes
```

### 3. Run the Agent

```bash
# Using LangGraph CLI (opens LangGraph Studio)
langgraph dev

# Or run tests
pytest tests/ -v
```

## Adding Custom Agents

The modular architecture makes it easy to add new specialized agents:

### 1. Create a New Agent

Create a new agent file in `src/nodes/agents/`:

```python
# src/nodes/agents/my_agent.py
from src.nodes.agents import agent_node
from src.mcp.servers import sync_get_tools
from src.config import load_config
from functools import partial
from langgraph.prebuilt import ToolNode
from langchain_openai import ChatOpenAI

# Configure for your specific MCP server
config = load_config(
    mcp_sse_url="http://localhost:8025/my-mcp-server/sse",
    mcp_server_name="my_mcp_server"
)

# Create LLM
llm = ChatOpenAI(
    base_url=config.llm_base_url,
    api_key=config.llm_api_key,
    model=config.llm_model,
    temperature=config.llm_temperature
)

# Get tools specific to your agent
tools = sync_get_tools(config)

# Bind tools to LLM
llm_with_tools = llm.bind_tools(tools)

# Create tool node and agent
my_tool_node = ToolNode(tools)
my_agent = partial(agent_node, llm_with_tools=llm_with_tools)
```

### 2. Update the Graph

Modify `src/agent/graph.py` to use your new agent:

```python
from src.nodes.agents.my_agent import my_agent, my_tool_node

def graph():
    workflow = StateGraph(MessagesState)
    
    # Add nodes
    workflow.add_node("preprocessing", preprocessing_node)
    workflow.add_node("my_agent", my_agent)
    workflow.add_node("my_tools", my_tool_node)
    
    # Define the workflow
    workflow.add_edge(START, "preprocessing")
    workflow.add_edge("preprocessing", "my_agent")
    workflow.add_conditional_edges(
        "my_agent",
        should_continue,
        {"tools": "my_tools", END: END}
    )
    workflow.add_edge("my_tools", "my_agent")
    
    return workflow.compile()
```

## Configuration

Configuration is managed through the `load_config()` function which reads from environment variables:

### Required Environment Variables

#### LLM Settings
- `LLM_BASE_URL` - Base URL for your LLM API endpoint
- `LLM_API_KEY` - API key for authentication  
- `LLM_MODEL` - Model name to use (e.g., "gpt-4", "claude-3")
- `LLM_TEMPERATURE` - Temperature for response generation (default: 0.7)

#### MCP Settings
- `MCP_SSE_URL` - Server-Sent Events endpoint for MCP server
- `MCP_SERVER_NAME` - Name identifier for the MCP server

### Agent-Specific Configuration

Each agent can override MCP settings for specialized servers:

```python
# Kubernetes agent uses specific MCP server
config = load_config(
    mcp_sse_url="http://localhost:8024/mcp-server/sse",
    mcp_server_name="mcp_kubernetes"
)
```

## Testing

Run the test suite:

```bash
# All tests
pytest tests/ -v

# Integration tests only
pytest tests/integration_tests/ -v

# Unit tests only  
pytest tests/unit_tests/ -v

# With async support
pytest tests/ -v --asyncio-mode=auto
```

## Architecture

### Workflow Graph

The current implementation uses a simple linear flow with conditional tool usage:

```
START → preprocessing → kubernetes_agent → kubernetes_tools (if needed) → kubernetes_agent → END
                                          ↓                             ↑
                                         END                     (loop back)
```

### Key Components

- **Graph Definition** (`src/agent/graph.py`) - Main workflow orchestration
- **Configuration** (`src/config.py`, `schema/config.py`) - Environment-based configuration management  
- **MCP Integration** (`src/mcp/servers.py`) - Handles MCP server connections and tool retrieval
- **Agent Nodes** (`src/nodes/agents/`) - Specialized agents for different domains
- **Routing Logic** (`src/nodes/router.py`) - Conditional flow control based on tool usage
- **Preprocessing** (`src/nodes/preprocessing_node.py`) - Message preparation and validation

## Development

### MCP Server Integration

The system is designed to work with MCP (Model Context Protocol) servers. Each agent can connect to different MCP servers:

1. **Configure MCP endpoint** in your agent file
2. **Use `sync_get_tools(config)`** to retrieve available tools
3. **Bind tools to your LLM** using `llm.bind_tools(tools)`
4. **Create ToolNode** for tool execution

### Extending the Workflow

The workflow is defined in `src/agent/graph.py`. You can:

- **Add new agents** by creating files in `src/nodes/agents/`
- **Modify routing logic** in `src/nodes/router.py`
- **Add preprocessing steps** in `src/nodes/preprocessing_node.py`
- **Change the graph structure** by modifying edge connections

### Multi-Agent Setup

To support multiple agents simultaneously, modify the graph to include routing between different agents based on user intent or message content.

## Troubleshooting

### Common Issues

1. **Import Errors** - Ensure all imports use the correct `src.` prefix
2. **MCP Connection Errors** - Verify your MCP server is running and accessible
3. **Authentication Errors** - Check your LLM API key and endpoint configuration
4. **Module Not Found** - Make sure to run from the project root directory

### Debug Mode

Enable verbose logging and debugging:

```env
PYTHONPATH=.
LANGGRAPH_DEBUG=true
```

Run with LangGraph Studio for visual debugging:

```bash
langgraph dev
```

## Dependencies

### Core Dependencies
- **LangGraph** (>=0.6.6) - Workflow orchestration
- **LangChain OpenAI** (>=0.3.32) - LLM integration
- **LangChain MCP Adapters** (>=0.1.9) - MCP protocol support

### Development Dependencies
- **pytest** (>=8.0.0) - Testing framework
- **pytest-asyncio** (>=0.21.0) - Async test support

## License

This project is licensed under the MIT License - see the LICENSE file for details.