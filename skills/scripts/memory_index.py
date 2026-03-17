#!/usr/bin/env python3
import argparse
import json
import os
import pathlib
import sys
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[3]
DEFAULT_INDEX = ROOT / 'memory' / '.index.json'
OLLAMA_URL = os.environ.get('OLLAMA_URL', 'http://127.0.0.1:11434')
MODEL = os.environ.get('OLLAMA_EMBED_MODEL', 'nomic-embed-text')


def embed(text: str):
    payload = json.dumps({'model': MODEL, 'input': text}).encode()
    req = urllib.request.Request(
        OLLAMA_URL + '/api/embed',
        data=payload,
        headers={'Content-Type': 'application/json'},
        method='POST',
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode())
    embeddings = data.get('embeddings') or []
    if not embeddings:
        raise RuntimeError('No embedding returned from Ollama')
    return embeddings[0]


def chunk_text(text: str, max_chars=1200):
    lines = text.splitlines()
    chunks = []
    buf = []
    size = 0
    start = 1
    line_no = 1
    for line in lines:
        add = len(line) + 1
        if buf and size + add > max_chars:
            chunks.append({'text': '\n'.join(buf).strip(), 'start_line': start, 'end_line': line_no - 1})
            buf = []
            size = 0
            start = line_no
        buf.append(line)
        size += add
        line_no += 1
    if buf:
        chunks.append({'text': '\n'.join(buf).strip(), 'start_line': start, 'end_line': line_no - 1})
    return [c for c in chunks if c['text']]


def iter_memory_files(root: pathlib.Path):
    memory_md = root / 'MEMORY.md'
    if memory_md.exists():
        yield memory_md
    memory_dir = root / 'memory'
    if memory_dir.exists():
        for path in sorted(memory_dir.glob('*.md')):
            yield path


def rel_label(path: pathlib.Path):
    return str(path.relative_to(ROOT))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=str(ROOT))
    ap.add_argument('--index', default=str(DEFAULT_INDEX))
    args = ap.parse_args()

    root = pathlib.Path(args.root)
    index_path = pathlib.Path(args.index)
    index_path.parent.mkdir(parents=True, exist_ok=True)

    items = []
    for path in iter_memory_files(root):
        rel = rel_label(path)
        try:
            text = path.read_text(encoding='utf-8')
        except Exception as e:
            print(f'skip {rel}: {e}', file=sys.stderr)
            continue
        for i, chunk in enumerate(chunk_text(text), start=1):
            vec = embed(chunk['text'])
            items.append({
                'path': rel,
                'chunk': i,
                'start_line': chunk['start_line'],
                'end_line': chunk['end_line'],
                'text': chunk['text'],
                'embedding': vec,
            })
            print(f'indexed {rel}#{i} lines {chunk["start_line"]}-{chunk["end_line"]}', file=sys.stderr)

    index = {
        'version': 1,
        'model': MODEL,
        'ollama_url': OLLAMA_URL,
        'updated_at': int(time.time()),
        'items': items,
    }
    index_path.write_text(json.dumps(index, ensure_ascii=False), encoding='utf-8')
    print(f'wrote {index_path} with {len(items)} chunks')


if __name__ == '__main__':
    main()
