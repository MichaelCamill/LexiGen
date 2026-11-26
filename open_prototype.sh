#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "======================================================================="
echo "  LexiGen AI - Working AI Vocabulary Learning Assistant Prototype"
echo "======================================================================="
echo "Launching Interactive Prototype in your default browser..."

open "$SCRIPT_DIR/index.html"

echo "Prototype launched! To use the optional Python backend, run: ./start_ai_server.sh"
