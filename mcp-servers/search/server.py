# server_search.py
import os
import requests
from fastmcp import FastMCP

mcp = FastMCP("mcp-search")


@mcp.tool
def search_internet(query: str) -> dict:
    """
    Search the web for information using SearXNG.
    Returns top 10 results with title, url, and snippet.
    """
    searxng_url = os.getenv("SEARXNG_URL", "http://searxng:8080")
    try:
        res = requests.get(
            f"{searxng_url}/search",
            params={"q": query, "format": "json"},
            timeout=10,
        )
        res.raise_for_status()
        data = res.json()
        results = data.get("results", [])

        valid = [
            {
                "title": r.get("title"),
                "url": r.get("url"),
                "snippet": r.get("content"),
            }
            for r in results
            if r.get("url", "").startswith("http")
        ][:10]

        return {"results": valid if valid else "No results found."}
    except Exception as e:
        return {"error": f"Search Error: {str(e)}"}


if __name__ == "__main__":
    # HTTP MCP server at /mcp
    # Logs are fine here – HTTP transport is not using stdout for JSON-RPC lines only.
    mcp.run(transport="http", host="0.0.0.0", port=8000)
