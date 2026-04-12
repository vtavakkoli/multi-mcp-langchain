# Contributing

Thank you for your interest in contributing to `multi-mcp-langchain`.

## Development Workflow

1. Fork the repository.
2. Create a feature branch from `main`.
3. Make small, focused changes.
4. Run checks locally.
5. Open a pull request with a clear description.

## Local Checks

- Validate Docker Compose:

  ```bash
  docker compose config
  ```

- Validate backend dependencies can install:

  ```bash
  pip install -r backend/requirements.txt
  ```

## Pull Request Guidelines

- Keep architectural boundaries intact (frontend, backend, MCP servers, SearXNG).
- Do not introduce unnecessary complexity or major refactors.
- Update docs when behavior/configuration changes.
- Add or update environment variable documentation if needed.

## Code Style

- Keep code and configuration concise and readable.
- Prefer explicit configuration over hidden defaults.
- Maintain Docker-based workflow compatibility.
