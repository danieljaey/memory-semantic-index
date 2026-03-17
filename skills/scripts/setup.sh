#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="${1:-/root/.openclaw/workspace}"
MODEL="${OLLAMA_EMBED_MODEL:-nomic-embed-text}"

cd "$WORKSPACE"

command -v ollama >/dev/null 2>&1 || { echo 'ollama not found' >&2; exit 1; }
python3 --version >/dev/null

mkdir -p memory
[ -f MEMORY.md ] || touch MEMORY.md

ollama pull "$MODEL"
python3 memory_index.py

echo
echo "DONE"
echo "- model: $MODEL"
echo "- index: $WORKSPACE/memory/.index.json"
echo "- refresh: $WORKSPACE/update_memory_index.sh"
