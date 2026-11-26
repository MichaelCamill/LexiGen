#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "========================================================"
echo " LexiGen AI - Live Generative AI Model Backend Server"
echo "========================================================"

if ! command -v python3 >/dev/null 2>&1; then
  echo "Error: python3 is not installed. Install it via Homebrew (brew install python) or python.org."
  exit 1
fi

if [ ! -d ".venv" ]; then
  echo "Creating virtual environment (.venv)..."
  python3 -m venv .venv
fi

source .venv/bin/activate

if ! python -c "import fastapi, uvicorn, requests, pydantic" >/dev/null 2>&1; then
  echo "Installing dependencies from requirements.txt..."
  python -m pip install --upgrade pip
  python -m pip install -r requirements.txt
fi

echo "Starting FastAPI + Uvicorn server on http://localhost:8000..."
echo "Open http://localhost:8000 in your browser (Ctrl+C to stop)."
exec python server.py
