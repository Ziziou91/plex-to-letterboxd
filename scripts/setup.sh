#!/usr/bin/env bash
# setup.sh - Full dev environment setup for plex-to-letterboxd

set -euo pipefail

echo ""
echo "==> Checking for Python..."

PYTHON_CMD=""
for cmd in python python3; do
    if command -v "$cmd" &>/dev/null; then
        version=$("$cmd" --version 2>&1)
        minor=$(echo "$version" | grep -oP '3\.\K\d+')
        if [ -n "$minor" ] && [ "$minor" -ge 11 ]; then
            PYTHON_CMD="$cmd"
            break
        fi
    fi
done

if [ -z "$PYTHON_CMD" ]; then
    echo "ERROR: Python 3.11+ is required but was not found. Please install it from https://www.python.org/downloads/"
    exit 1
fi
echo "    Found: $($PYTHON_CMD --version)"

echo ""
echo "==> Creating virtual environment..."
if [ -d ".venv" ]; then
    echo "    .venv already exists, skipping."
else
    "$PYTHON_CMD" -m venv .venv
    echo "    Created .venv"
fi

echo ""
echo "==> Activating virtual environment..."
# shellcheck disable=SC1091
if [ -f ".venv/bin/activate" ]; then
    source .venv/bin/activate          # macOS/Linux
elif [ -f ".venv/Scripts/activate" ]; then
    source .venv/Scripts/activate      # Windows (Git Bash)
else
    echo "ERROR: Could not find venv activate script."
    exit 1
fi

echo ""
echo "==> Installing dev dependencies..."
pip install -r requirements-dev.txt --quiet
echo "    Done."

echo ""
echo "==> Installing pre-commit hooks..."
pre-commit install --install-hooks
echo "    Hooks installed. Commits will run pre-commit checks automatically."
echo "    (Use git commit --no-verify to bypass if absolutely necessary.)"

echo ""
echo "==> Setup complete. Activate your environment with:"
if [ -f ".venv/bin/activate" ]; then
    echo "    source .venv/bin/activate"
else
    echo "    source .venv/Scripts/activate"
fi
