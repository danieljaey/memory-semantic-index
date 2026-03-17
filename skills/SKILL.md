---
name: memory-semantic-index
description: Add local semantic retrieval for OpenClaw memory using Ollama embeddings while keeping native compatibility with `MEMORY.md` and `memory/*.md`. Use when setting up memory search, pulling `nomic-embed-text`, proving semantic recall works better than built-in memory search, or maintaining a workflow where memory writes are followed by local index refresh.
---

# Memory Semantic Index

Use this skill to keep OpenClaw's native memory layout unchanged while adding a local embedding index.

## Quick flow

1. Confirm Ollama exists and is running.
2. Pull `nomic-embed-text`.
3. Keep memory source-of-truth in `MEMORY.md` and `memory/*.md`.
4. Build `memory/.index.json` from those files.
5. After memory edits, refresh the index.
6. For hard recall tasks, compare built-in `memory_search` with local semantic search.

Read `references/workflow.md` if you need the full step list or command examples.

## Commands

From the workspace root:

```bash
bash skills/memory-semantic-index/scripts/setup.sh
python3 memory_index.py
./update_memory_index.sh
python3 memory_search_local.py "你的查询"
```

## Resources

### scripts/

- `setup.sh`: one-shot setup from model pull to first index build
- `memory_index.py`: build `memory/.index.json` from `MEMORY.md` and `memory/*.md`
- `memory_search_local.py`: semantic search over the local index
- `update_memory_index.sh`: refresh helper after memory edits

### references/

- `workflow.md`: concise workflow and operational notes

## Rules

- Treat `MEMORY.md` and `memory/*.md` as the only memory source of truth.
- Treat `memory/.index.json` as derived cache.
- Do not move long-term memory to a separate directory unless the user explicitly wants to break from OpenClaw native memory behavior.
- After any memory write, refresh the local index.
- When validating usefulness, use a paraphrased query and show the difference between built-in `memory_search` and local semantic search.
