# Workflow

## Goal

Keep OpenClaw-compatible memory in `MEMORY.md` and `memory/*.md`, while adding local semantic retrieval through Ollama `nomic-embed-text`.

## Steps

1. Confirm Ollama is installed and running.
2. Pull `nomic-embed-text` with `ollama pull nomic-embed-text`.
3. Ensure `MEMORY.md` and `memory/` exist.
4. Build `memory/.index.json` from `MEMORY.md` and `memory/*.md`.
5. After every memory write, refresh the index.
6. When recall quality matters, compare built-in `memory_search` with local semantic search.

## Commands

```bash
bash skills/memory-semantic-index/scripts/setup.sh
python3 memory_index.py
./update_memory_index.sh
python3 memory_search_local.py "你的查询"
```

## Notes

- Built-in OpenClaw memory still reads `MEMORY.md` and `memory/*.md`.
- `memory/.index.json` is only a local semantic index, not the source of truth.
- If built-in `memory_search` misses a paraphrased query, local semantic search may still find the right chunk.
