import os
from schema.config import Config

def load_config(
    llm_base_url: str = None,
    llm_api_key: str = None,
    llm_model: str = None,
    llm_temperature: float = None,
    mcp_sse_url: str = None,
    mcp_server_name: str = None
) -> Config:
    """Load config from environment variables with optional overrides."""
    return Config(
        llm_base_url=llm_base_url or os.getenv("LLM_BASE_URL"),
        llm_api_key=llm_api_key or os.getenv("LLM_API_KEY"),
        llm_model=llm_model or os.getenv("LLM_MODEL"),
        llm_temperature=llm_temperature if llm_temperature is not None else float(os.getenv("LLM_TEMPERATURE", "0.7")),
        mcp_sse_url=mcp_sse_url or os.getenv("MCP_SSE_URL"),
        mcp_server_name=mcp_server_name or os.getenv("MCP_SERVER_NAME")
    )