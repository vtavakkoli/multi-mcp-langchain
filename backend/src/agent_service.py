# src/agent_service.py

import asyncio
from typing import Optional, Dict, List

from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage, AIMessage, BaseMessage

from langchain_mcp_adapters.client import MultiServerMCPClient

from .config import CONFIG
from .tools import LOCAL_TOOLS

llm = ChatOllama(
    model=CONFIG.OLLAMA_MODEL,
    base_url=CONFIG.OLLAMA_BASE_URL,
    temperature=0,
)

SYSTEM_PROMPT = """You are a helpful assistant.

FORMATTING RULES:
1. Math Matrices: Use LaTeX 'bmatrix': $$ \\begin{bmatrix} a & b \\\\ c & d \\end{bmatrix} $$
2. Currency: Use standard text notation (e.g. $450).
3. Tools: Use the provided tools (including MCP tools) whenever they help you answer more accurately.
4. If you used tools, summarize results clearly in the final answer.
"""

mcp_client = MultiServerMCPClient(
    {
        "matrix": {"transport": "http", "url": CONFIG.MCP_MATRIX_URL},
        "hanoi":  {"transport": "http", "url": CONFIG.MCP_HANOI_URL},
        "search": {"transport": "http", "url": CONFIG.MCP_SEARCH_URL},
        "weather":{"transport": "http", "url": CONFIG.MCP_WEATHER_URL},
        "time":   {"transport": "http", "url": CONFIG.MCP_TIME_URL},
    }
)

_agent: Optional[object] = None
_agent_lock = asyncio.Lock()

# 🔹 simple global conversation history (one shared chat)
conversation_history: List[BaseMessage] = []


async def get_agent():
    global _agent
    if _agent is not None:
        return _agent

    async with _agent_lock:
        if _agent is not None:
            return _agent

        mcp_tools = await mcp_client.get_tools()
        tools = list(LOCAL_TOOLS) + list(mcp_tools)

        _agent = create_agent(
            model=llm,
            tools=tools,
            system_prompt=SYSTEM_PROMPT,
        )
        return _agent


async def run_agent(message: str) -> str:
    """
    Invokes the agent with conversation history and returns the final text reply.
    """
    global conversation_history

    agent = await get_agent()

    # 1) Add new user message to history
    conversation_history.append(HumanMessage(content=message))

    # 2) Call agent with full history
    result = await agent.ainvoke({"messages": conversation_history})

    # 3) Take the last AI message, append it to history, return content
    final_msg = result["messages"][-1]
    if isinstance(final_msg, AIMessage):
        conversation_history.append(final_msg)
        return final_msg.content
    else:
        # Fallback if it's some other message type
        conversation_history.append(final_msg)
        return str(final_msg)
