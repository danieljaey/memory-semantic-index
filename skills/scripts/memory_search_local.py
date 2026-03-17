#!/usr/bin/env python3
import argparse
import json
import math
import os
import pathlib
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


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if not na or not nb:
        return 0.0
    return dot / (na * nb)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('query')
    ap.add_argument('-n', '--top', type=int, default=5)
    ap.add_argument('--index', default=str(DEFAULT_INDEX))
    args = ap.parse_args()

    index = json.loads(pathlib.Path(args.index).read_text(encoding='utf-8'))
    qv = embed(args.query)
    scored = []
    for item in index.get('items', []):
        scored.append((cosine(qv, item['embedding']), item))
    scored.sort(key=lambda x: x[0], reverse=True)

    for score, item in scored[: args.top]:
        print(f"[{score:.4f}] {item['path']}:{item['start_line']}-{item['end_line']} (chunk {item['chunk']})")
        print(item['text'][:400].strip())
        print('-' * 60)


if __name__ == '__main__':
    main()
