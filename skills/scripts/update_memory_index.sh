#!/usr/bin/env bash
set -euo pipefail
cd /root/.openclaw/workspace
python3 memory_index.py "$@"
