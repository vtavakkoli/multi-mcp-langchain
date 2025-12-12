# server_time.py
import datetime
from fastmcp import FastMCP

mcp = FastMCP("mcp-time")


@mcp.tool
def get_local_time() -> dict:
    """
    Returns the current server time in 'YYYY-MM-DD HH:MM:SS' format.
    """
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return {"time": now}


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
