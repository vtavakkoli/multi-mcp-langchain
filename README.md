
# MCP Test with LangChain

This repository demonstrates a **Multi‑MCP (Model Context Protocol) setup integrated with LangChain**.
It shows how to expose tools via MCP servers and consume them from a LangChain agent while keeping the
architecture modular and extensible.

## ✨ Features

- 🔌 MCP server exposing tools via FastMCP
- 🧠 LangChain agent consuming multiple MCP tools
- 🌐 Example web search tool (SearXNG)
- 🐳 Docker‑friendly setup
- 🧩 Clean separation between tools, agent logic, and frontend

## 📂 Project Structure

```
multi-mcp-tool/
├─ docker-compose.yml
├─ README.md
├─ backend/
├─ frontend/
├─ mcp-servers/
│  ├─ matrix/
│  ├─ hanoi/
│  ├─ search/
│  ├─ weather/
│  └─ time/
└─ searxng/
```

### Key folders

- **backend/**: LangChain agent service (exposes API on `:6100`)
- **frontend/**: static UI served by NGINX (exposes UI on `:6180`)
- **mcp-servers/**: one folder per MCP tool server (each exposes `/mcp` on container port `8000`)
- **searxng/**: custom SearXNG image + configuration (exposes `:6190`)


## 🚀 Quick Start (Docker)

### Prerequisites
- Docker Desktop (or Docker Engine) with **Docker Compose v2**
- (Optional) Ollama running on the host at `http://localhost:11434`

> The backend container connects to Ollama via:
> `OLLAMA_BASE_URL=http://host.docker.internal:11434`

### 1️⃣ Build & run everything
From the repository root:

```bash
docker compose up --build
```

### 2️⃣ Open the UI
- Frontend: `http://localhost:6180`

### 3️⃣ Verify services (optional)
- Backend: `http://localhost:6100`
- SearXNG: `http://localhost:6190`
- MCP endpoints:
  - matrix: `http://localhost:6101/mcp`
  - hanoi: `http://localhost:6102/mcp`
  - search: `http://localhost:6103/mcp`
  - weather: `http://localhost:6104/mcp`
  - time: `http://localhost:6105/mcp`

### 4️⃣ Stop
```bash
docker compose down
```

### Troubleshooting
- If Ollama is not running, start it on the host (or change `OLLAMA_BASE_URL` / `OLLAMA_MODEL` in `docker-compose.yml`).
- On Linux, `host.docker.internal` may not work by default; use `--add-host=host.docker.internal:host-gateway` or set `OLLAMA_BASE_URL` to your host IP.


## 🐳 Docker Compose Details

This project is designed to run **fully containerized** with Docker Compose:

- **frontend** → `http://localhost:6180`
- **backend** → `http://localhost:6100`
- **searxng** → `http://localhost:6190`
- MCP tool servers:
  - matrix → `http://localhost:6101/mcp`
  - hanoi → `http://localhost:6102/mcp`
  - search → `http://localhost:6103/mcp`
  - weather → `http://localhost:6104/mcp`
  - time → `http://localhost:6105/mcp`

### Run
```bash
docker compose up --build
```

### How it’s wired

The **backend** container calls MCP servers via internal Docker DNS:

- `MCP_MATRIX_URL=http://mcp-matrix:8000/mcp`
- `MCP_HANOI_URL=http://mcp-hanoi:8000/mcp`
- `MCP_SEARCH_URL=http://mcp-search:8000/mcp`
- `MCP_WEATHER_URL=http://mcp-weather:8000/mcp`
- `MCP_TIME_URL=http://mcp-time:8000/mcp`

The backend also talks to Ollama running on the host:

- `OLLAMA_BASE_URL=http://host.docker.internal:11434`
- `OLLAMA_MODEL=ministral-3:3b`

The **mcp-search** server uses SearXNG:

- `SEARXNG_URL=http://searxng:8080`



## 🔍 Example Tool

**Internet Search Tool**
- Powered by SearXNG
- Returns top results with title, URL, and snippet
- Can be extended with more MCP tools easily

![Architecture](architecture.svg)

## 🛠️ Environment Variables

| Variable        | Description                       | Default |
|-----------------|-----------------------------------|---------|
| SEARXNG_URL     | SearXNG instance URL              | http://searxng:8080 |

## 📌 Notes

- MCP keeps tool context **small and explicit**
- Ideal for **agent‑to‑agent** or **tool‑centric architectures**
- Avoids prompt bloat by delegating logic to tools

## 📜 License

MIT License

---

Made with ❤️ for experimenting with **Agentic AI + MCP + LangChain**
