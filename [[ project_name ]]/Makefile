.PHONY: help install test lint typecheck format check clean docs build publish

help:
	@echo "Available targets:"
	@echo "  install     - Install dependencies"
	@echo "  test        - Run tests"
	@echo "  lint        - Run linters"
	@echo "  typecheck   - Run type checker"
	@echo "  format      - Format code"
	@echo "  check       - Run all checks"
	@echo "  docs        - Build documentation"
	@echo "  clean       - Clean build artifacts"
	@echo "  build       - Build package"
	@echo "  publish     - Publish to PyPI"

install:
	uv sync --all-extras

test:
	uv run pytest -v

lint:
	uv run ruff check .
	uv run ruff format --check .

typecheck:
	uv run mypy . || uv run pyright .

format:
	uv run ruff check --fix .
	uv run ruff format .

check: lint typecheck test

clean:
	rm -rf build/ dist/ *.egg-info
	rm -rf .pytest_cache .mypy_cache .ruff_cache
	rm -rf docs/_build

docs:
	uv run sphinx-build -b html docs docs/_build/html

build:
	uv build

publish:
	uv publish
