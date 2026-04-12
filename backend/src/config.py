import os

class Config:
    PORT = int(os.getenv("PORT", 6100))
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://host.docker.internal:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "ministral-3:3b")

    # MCP HTTP endpoints (full URLs including /mcp)
    MCP_MATRIX_URL = os.getenv("MCP_MATRIX_URL", "http://mcp-matrix:8000/mcp")
    MCP_HANOI_URL = os.getenv("MCP_HANOI_URL", "http://mcp-hanoi:8000/mcp")
    MCP_SEARCH_URL = os.getenv("MCP_SEARCH_URL", "http://mcp-search:8000/mcp")
    MCP_WEATHER_URL = os.getenv("MCP_WEATHER_URL", "http://mcp-weather:8000/mcp")
    MCP_TIME_URL = os.getenv("MCP_TIME_URL", "http://mcp-time:8000/mcp")

    SEARXNG_URL = os.getenv("SEARXNG_URL", "http://searxng:8080")

CONFIG = Config()
