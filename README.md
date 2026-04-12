# multi-mcp-langchain

A Docker-first **Multi-MCP agent system** built with **LangChain**, **FastAPI**, **Ollama**, and **SearXNG**.

This repository demonstrates a practical architecture for exposing multiple domain tools through MCP servers and orchestrating them from a backend agent service consumed by a lightweight frontend.

## Project Overview

`multi-mcp-langchain` is designed as a modular reference implementation for:

- Running multiple MCP tool servers (matrix, hanoi, search, weather, time).
- Connecting those servers to a LangChain-powered backend agent.
- Serving a simple frontend to interact with the agent.
- Using SearXNG for private/self-hostable web search.
- Operating the full stack through Docker Compose.

## Architecture Summary

- **Frontend (NGINX static app)** sends user prompts to backend `/chat`.
- **Backend (FastAPI + LangChain)** coordinates model calls and MCP tool usage.
- **MCP servers** provide specialized capabilities behind `/mcp` endpoints.
- **SearXNG** is used by the search MCP server for web search results.
- **Ollama** provides the local LLM runtime consumed by backend.

> Keep the existing architecture diagram as the primary visual reference:

![Architecture](architecture.svg)

## Repository Structure

```text
multi-mcp-langchain/
├── architecture.svg
├── docker-compose.yml
├── .env.example
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── src/
├── frontend/
│   ├── Dockerfile
│   ├── default.conf
│   └── html/
├── mcp-servers/
│   ├── hanoi/
│   ├── matrix/
│   ├── search/
│   ├── time/
│   └── weather/
├── searxng/
│   ├── settings.yml
│   └── uwsgi.ini
└── .github/workflows/
```

## Prerequisites

- Docker Engine 24+ (or Docker Desktop)
- Docker Compose v2+
- (Optional but recommended) Ollama installed on host machine
- Git

## Docker Quick Start

1. **Clone the repository**

   ```bash
   git clone <your-fork-or-repo-url>
   cd multi-mcp-langchain
   ```

2. **Create environment file**

   ```bash
   cp .env.example .env
   ```

3. **Start the stack**

   ```bash
   docker compose up --build
   ```

4. **Access services**

   - Frontend: <http://localhost:6180>
   - Backend health: <http://localhost:6100/health>
   - SearXNG: <http://localhost:6190>

5. **Stop services**

   ```bash
   docker compose down
   ```

## Optional Local Development Setup

You can run only the backend locally while keeping MCP servers in Docker.

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn src.main:app --reload --host 0.0.0.0 --port 6100
```

Then ensure local environment variables point to running MCP endpoints.

## Environment Variables

Primary configuration values are listed in `.env.example`.

| Variable | Purpose | Default |
|---|---|---|
| `OLLAMA_BASE_URL` | Ollama endpoint used by backend | `http://host.docker.internal:11434` |
| `OLLAMA_MODEL` | Model identifier for LangChain/Ollama | `ministral-3:3b` |
| `MCP_MATRIX_URL` | Matrix MCP endpoint | `http://mcp-matrix:8000/mcp` |
| `MCP_HANOI_URL` | Hanoi MCP endpoint | `http://mcp-hanoi:8000/mcp` |
| `MCP_SEARCH_URL` | Search MCP endpoint | `http://mcp-search:8000/mcp` |
| `MCP_WEATHER_URL` | Weather MCP endpoint | `http://mcp-weather:8000/mcp` |
| `MCP_TIME_URL` | Time MCP endpoint | `http://mcp-time:8000/mcp` |
| `SEARXNG_URL` | Internal SearXNG URL used by search MCP | `http://searxng:8080` |
| `BACKEND_PORT` | Backend host port mapping | `6100` |
| `FRONTEND_PORT` | Frontend host port mapping | `6180` |
| `SEARXNG_PORT` | SearXNG host port mapping | `6190` |

## MCP Server Overview

The repository includes the following MCP servers:

- **matrix**: matrix/math-oriented utility tools.
- **hanoi**: Tower of Hanoi helper logic.
- **search**: search abstraction over SearXNG.
- **weather**: weather-related tooling.
- **time**: time and date utility tooling.

Each MCP service exposes `/mcp` on internal container port `8000` and is published via Docker Compose host ports `6101`–`6105`.

## Service Ports

| Service | Container Port | Host Port |
|---|---:|---:|
| frontend | 80 | 6180 |
| backend | 6100 | 6100 |
| mcp-matrix | 8000 | 6101 |
| mcp-hanoi | 8000 | 6102 |
| mcp-search | 8000 | 6103 |
| mcp-weather | 8000 | 6104 |
| mcp-time | 8000 | 6105 |
| searxng | 8080 | 6190 |

## Troubleshooting

- **Backend cannot reach Ollama**
  - Ensure Ollama is running on host and model is pulled.
  - On Linux, `host.docker.internal` may require Docker host-gateway mapping.
- **Search tool returns empty/failed results**
  - Verify SearXNG container health and `SEARXNG_URL` value.
- **Port conflicts**
  - Change published host ports in `docker-compose.yml` or `.env` values.
- **MCP tool call failures**
  - Confirm each MCP service is healthy and endpoint includes `/mcp`.

## Contributing

Please see [CONTRIBUTING.md](CONTRIBUTING.md) for development workflow and contribution standards.

## Security

Please see [SECURITY.md](SECURITY.md) for responsible disclosure instructions.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

## Author

Written by **Vahid Tavakkoli**, 2026.
