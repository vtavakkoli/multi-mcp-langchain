# server_hanoi.py
import sys
from fastmcp import FastMCP

# Create MCP app
mcp = FastMCP("mcp-hanoi")


def _hanoi(n: int, source: str, target: str, auxiliary: str, moves: list[str]):
    """Recursive helper to compute Towers of Hanoi moves."""
    if n <= 0:
        return
    _hanoi(n - 1, source, auxiliary, target, moves)
    moves.append(f"{source} -> {target}")
    _hanoi(n - 1, auxiliary, target, source, moves)


@mcp.tool
def solve_hanoi(n: int) -> dict:
    """
    Solve the Towers of Hanoi problem for n disks.

    Returns:
      - moves: list of "A -> C" style moves
      - count: total number of moves
    """
    print(f"[MCP-HANOI] 📥 Request: N={n}", file=sys.stderr, flush=True)

    if n < 1:
        # In MCP we don't raise HTTPException, just return an error payload
        return {"error": "N must be >= 1"}

    moves: list[str] = []
    _hanoi(n, "A", "C", "B", moves)
    return {"moves": moves, "count": len(moves)}


if __name__ == "__main__":
    # Standalone HTTP MCP server
    # MCP endpoint will be: http://host:8000/mcp
    mcp.run(transport="http", host="0.0.0.0", port=8000)
