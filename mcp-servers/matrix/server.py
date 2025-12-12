# server_matrix.py
import sys
from typing import List

import numpy as np
from fastmcp import FastMCP

mcp = FastMCP("mcp-matrix")


def _to_square_matrix(matrix: List[List[float]]) -> np.ndarray:
    """Validate and convert to a 2D square numpy array."""
    a = np.array(matrix, dtype=float)
    if a.ndim != 2:
        raise ValueError("Matrix must be 2D")
    if a.shape[0] != a.shape[1]:
        raise ValueError("Matrix must be square")
    return a


def _to_2d_matrix(matrix: List[List[float]]) -> np.ndarray:
    """Validate and convert to a 2D numpy array (not necessarily square)."""
    a = np.array(matrix, dtype=float)
    if a.ndim != 2:
        raise ValueError("Matrix must be 2D")
    return a


@mcp.tool
def invert_matrix(matrix: List[List[float]]) -> dict:
    """
    Compute the inverse of a square matrix.
    Returns:
      { "inverse": [[...], ...] }
    """
    print(f"[MCP-MATRIX] 📥 invert_matrix Request: {matrix}", file=sys.stderr, flush=True)
    try:
        a = _to_square_matrix(matrix)
        inv = np.linalg.inv(a).tolist()
        return {"inverse": inv}
    except Exception as e:
        print(f"[MCP-MATRIX] ❌ invert_matrix Error: {e}", file=sys.stderr, flush=True)
        return {"error": str(e)}


@mcp.tool
def matrix_determinant(matrix: List[List[float]]) -> dict:
    """
    Compute the determinant of a square matrix.
    Returns:
      { "determinant": float }
    """
    print(f"[MCP-MATRIX] 📥 matrix_determinant Request: {matrix}", file=sys.stderr, flush=True)
    try:
        a = _to_square_matrix(matrix)
        det = float(np.linalg.det(a))
        return {"determinant": det}
    except Exception as e:
        print(f"[MCP-MATRIX] ❌ matrix_determinant Error: {e}", file=sys.stderr, flush=True)
        return {"error": str(e)}


@mcp.tool
def matrix_rank(matrix: List[List[float]]) -> dict:
    """
    Compute the rank of a matrix.
    Returns:
      { "rank": int }
    """
    print(f"[MCP-MATRIX] 📥 matrix_rank Request: {matrix}", file=sys.stderr, flush=True)
    try:
        a = _to_2d_matrix(matrix)
        r = int(np.linalg.matrix_rank(a))
        return {"rank": r}
    except Exception as e:
        print(f"[MCP-MATRIX] ❌ matrix_rank Error: {e}", file=sys.stderr, flush=True)
        return {"error": str(e)}


@mcp.tool
def matrix_multiply(a: List[List[float]], b: List[List[float]]) -> dict:
    """
    Multiply two matrices A and B (A @ B).
    Returns:
      { "product": [[...], ...] }
    """
    print(f"[MCP-MATRIX] 📥 matrix_multiply Request: A={a}, B={b}", file=sys.stderr, flush=True)
    try:
        A = _to_2d_matrix(a)
        B = _to_2d_matrix(b)
        if A.shape[1] != B.shape[0]:
            raise ValueError(f"Incompatible shapes for multiplication: {A.shape} and {B.shape}")
        prod = (A @ B).tolist()
        return {"product": prod}
    except Exception as e:
        print(f"[MCP-MATRIX] ❌ matrix_multiply Error: {e}", file=sys.stderr, flush=True)
        return {"error": str(e)}


@mcp.tool
def eigen_decomposition(matrix: List[List[float]]) -> dict:
    """
    Compute eigenvalues and eigenvectors of a square matrix.

    Returns:
      {
        "eigenvalues": [ ... ],
        "eigenvectors": [[...], ...]  # columns are eigenvectors
      }
    """
    print(f"[MCP-MATRIX] 📥 eigen_decomposition Request: {matrix}", file=sys.stderr, flush=True)
    try:
        a = _to_square_matrix(matrix)
        vals, vecs = np.linalg.eig(a)
        # convert complex numbers to { "real": ..., "imag": ... } if needed
        def _to_json_compatible(x):
            if isinstance(x, complex):
                return {"real": x.real, "imag": x.imag}
            return float(x)

        eigenvalues = [_to_json_compatible(v) for v in vals]
        eigenvectors = [[_to_json_compatible(x) for x in col] for col in vecs.T]

        return {
            "eigenvalues": eigenvalues,
            "eigenvectors": eigenvectors,
        }
    except Exception as e:
        print(f"[MCP-MATRIX] ❌ eigen_decomposition Error: {e}", file=sys.stderr, flush=True)
        return {"error": str(e)}


if __name__ == "__main__":
    # Standalone HTTP MCP server
    # MCP endpoint will be available at: http://host:8000/mcp
    mcp.run(transport="http", host="0.0.0.0", port=8000)
