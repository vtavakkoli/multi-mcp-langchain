# src/tools.py
import datetime
from langchain_core.tools import tool

@tool
def get_local_time_local() -> str:
    """Returns the current backend server time (local tool)."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

LOCAL_TOOLS = [get_local_time_local]
