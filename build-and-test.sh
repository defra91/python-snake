#!/bin/bash
set -euo pipefail

# Sync
uv sync --all-extras --dev

# Check Code Formatting
uv run ruff format --check .

# Run Linter
uv run ruff check .

# Run Unit Tests
uv run pytest --cov=python_snake --cov-fail-under=60