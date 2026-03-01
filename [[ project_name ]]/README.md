# [[ project_name ]]

[[ project_description ]]

## Getting Started

1. Open this project in VS Code
2. Reopen in Dev Container (Ctrl+Shift+P → "Dev Containers: Reopen in Container")
3. Dependencies are automatically installed via `uv sync`

## Development

```bash
# Install dependencies
uv sync --all-extras

# Install pre-commit hooks
pre-commit install

# Run linters
uv run ruff check .
uv run ruff format .
uv run mypy .

# Run tests
uv run pytest
```

## Project Structure

```
[[ project_name ]]/
├── src/
│   └── [[ project_name ]]/
│       └── __init__.py
├── .devcontainer/
├── pyproject.toml
└── README.md
```
