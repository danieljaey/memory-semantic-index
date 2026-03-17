# memory-semantic-index

Reusable OpenClaw skill for adding local semantic retrieval on top of native memory files.

## What it does

- Keeps OpenClaw-native memory in `MEMORY.md` and `memory/*.md`
- Pulls Ollama model `nomic-embed-text`
- Builds local semantic index at `memory/.index.json`
- Refreshes the index after memory edits
- Lets you compare built-in `memory_search` with local embedding search

## Repo contents

- `skills/memory-semantic-index/` — skill source
- `dist/memory-semantic-index.skill` — packaged release artifact

## Quick start

```bash
bash skills/memory-semantic-index/scripts/setup.sh /root/.openclaw/workspace
```

Then use:

```bash
python3 memory_search_local.py "your query"
./update_memory_index.sh
```

## Why this exists

Built-in OpenClaw memory works with `MEMORY.md` and `memory/*.md`, but paraphrased recall can miss. This adds a local embedding index without breaking native compatibility.

## Publish recommendation

- Commit `skills/memory-semantic-index/` to GitHub
- Attach `dist/memory-semantic-index.skill` to a release
- Let other instances audit the source first, then install the packaged skill if desired
