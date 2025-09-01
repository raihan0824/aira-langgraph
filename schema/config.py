from dataclasses import dataclass

@dataclass
class Config:
    """Simple configuration."""
    llm_base_url: str 
    llm_api_key: str
    llm_model: str
    llm_temperature: float
    mcp_sse_url: str
    mcp_server_name: str
