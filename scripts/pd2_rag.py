#!/usr/bin/env python3
"""
Minimal local RAG for PD2 Helper using Ollama (embeddings + chat) and SQLite.
Zero external dependencies beyond `requests`.

Usage:
  set OLLAMA_HOST=http://<x79-ip>:11434
  python scripts/pd2_rag.py index
  python scripts/pd2_rag.py ask "What are the Barbarian FHR breakpoints?"
  python scripts/pd2_rag.py chat
"""
import argparse
import hashlib
import json
import math
import os
import re
import sqlite3
import sys
from array import array
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = ROOT / "rag_db.sqlite"

# Directories and files to index (relative to repo root)
INDEX_GLOBS = [
    "data/*.md",
    "pd2wiki/pages/*.md",
    "guides/*.md",
    "docs/*.md",
    "character.md",
    "goals.md",
    "stash.md",
]


def load_dotenv():
    """Load simple KEY=VALUE pairs from .env if present."""
    env_path = ROOT / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def init_db(db_path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS files (
            path TEXT PRIMARY KEY,
            sha256 TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT NOT NULL,
            heading TEXT NOT NULL,
            content TEXT NOT NULL,
            embedding BLOB NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def chunk_markdown(text: str, rel_path: str, max_chars: int = 1200, overlap: int = 150):
    """Split markdown by headings first, then by size with overlap."""
    sections = re.split(r"(?m)^(#{1,3}\s+.+)$", text)
    chunks = []
    current_heading = rel_path
    buf = ""

    def flush(heading: str, body: str):
        body = body.strip()
        if not body:
            return
        if len(body) <= max_chars:
            chunks.append((heading, f"[Source: {rel_path} | Section: {heading}]\n{body}"))
            return
        start = 0
        while start < len(body):
            end = start + max_chars
            piece = body[start:end].strip()
            if piece:
                chunks.append((heading, f"[Source: {rel_path} | Section: {heading}]\n{piece}"))
            if end >= len(body):
                break
            start = max(0, end - overlap)

    for part in sections:
        if re.match(r"^#{1,3}\s+", part):
            flush(current_heading, buf)
            current_heading = part.lstrip("#").strip()
            buf = ""
        else:
            buf += part
    flush(current_heading, buf)
    return chunks


def ollama_embed(host: str, model: str, texts: list[str]) -> list[list[float]]:
    r = requests.post(
        f"{host.rstrip('/')}/api/embed",
        json={"model": model, "input": texts},
        timeout=120,
    )
    r.raise_for_status()
    return r.json()["embeddings"]


def cosine_similarity(a: array, norm_a: float, b_bytes: bytes) -> float:
    b = array("f")
    b.frombytes(b_bytes)
    dot = sum(x * y for x, y in zip(a, b))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)


def cmd_index(args):
    conn = init_db(Path(args.db))
    files = []
    for pattern in INDEX_GLOBS:
        files.extend(sorted(ROOT.glob(pattern)))
    files = [f for f in files if f.is_file() and f.name != "README.md"]

    if not files:
        print("No markdown files found to index.")
        return

    existing = dict(conn.execute("SELECT path, sha256 FROM files").fetchall())
    current_paths = set()
    updated = 0

    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        current_paths.add(rel)
        raw = f.read_text(encoding="utf-8", errors="replace")
        digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
        if existing.get(rel) == digest:
            continue

        chunks = chunk_markdown(raw, rel)
        if not chunks:
            continue

        # Delete old chunks for this file before inserting new ones
        conn.execute("DELETE FROM chunks WHERE file_path = ?", (rel,))

        # Embed in batches of 16
        for i in range(0, len(chunks), 16):
            batch = chunks[i : i + 16]
            # nomic-embed-text performs best with task prefixes
            inputs = [f"search_document: {c[1]}" for c in batch]
            vectors = ollama_embed(args.host, args.embed_model, inputs)
            for (heading, content), vec in zip(batch, vectors):
                blob = array("f", vec).tobytes()
                conn.execute(
                    "INSERT INTO chunks (file_path, heading, content, embedding) VALUES (?, ?, ?, ?)",
                    (rel, heading, content, blob),
                )

        conn.execute(
            "INSERT OR REPLACE INTO files (path, sha256) VALUES (?, ?)",
            (rel, digest),
        )
        conn.commit()
        updated += 1
        print(f"Indexed {rel} ({len(chunks)} chunks)")

    # Remove deleted files from index
    for old_path in set(existing.keys()) - current_paths:
        conn.execute("DELETE FROM chunks WHERE file_path = ?", (old_path,))
        conn.execute("DELETE FROM files WHERE path = ?", (old_path,))
        conn.commit()
        print(f"Removed {old_path}")

    total_chunks = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    print(f"Done. Updated {updated} file(s). Total chunks in DB: {total_chunks}")


def retrieve(conn: sqlite3.Connection, host: str, embed_model: str, query: str, top_k: int):
    q_vec_list = ollama_embed(host, embed_model, [f"search_query: {query}"])[0]
    q_vec = array("f", q_vec_list)
    norm_q = math.sqrt(sum(x * x for x in q_vec))

    scored = []
    for file_path, heading, content, emb_blob in conn.execute(
        "SELECT file_path, heading, content, embedding FROM chunks"
    ):
        score = cosine_similarity(q_vec, norm_q, emb_blob)
        scored.append((score, file_path, heading, content))

    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:top_k]


def ask_ollama(args, conn: sqlite3.Connection, question: str):
    hits = retrieve(conn, args.host, args.embed_model, question, args.top_k)
    if not hits:
        print("Database is empty. Run `python scripts/pd2_rag.py index` first.")
        return

    print("\n--- Retrieved Sources ---")
    context_blocks = []
    total_chars = 0
    for score, file_path, heading, content in hits:
        if total_chars + len(content) > args.max_context_chars and context_blocks:
            break
        print(f"  [{score:.3f}] {file_path} -> {heading}")
        context_blocks.append(content)
        total_chars += len(content)

    agents_file = ROOT / "AGENTS.md"
    rules = agents_file.read_text(encoding="utf-8") if agents_file.exists() else ""

    system_prompt = (
        "You are a Project Diablo 2 (PD2) assistant.\n"
        "CRITICAL: Answer ONLY using the provided PD2 context below. "
        "Do NOT use vanilla Diablo 2 memory. If the answer is not in the context, say you don't know.\n\n"
        f"Project rules:\n{rules}"
    )

    user_prompt = (
        "Context from local PD2 files:\n\n"
        + "\n\n---\n\n".join(context_blocks)
        + f"\n\n---\n\nQuestion: {question}"
    )

    payload = {
        "model": args.model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "stream": True,
        "think": args.think,
    }

    print(f"\n--- {args.model} ---")
    with requests.post(
        f"{args.host.rstrip('/')}/api/chat",
        json=payload,
        stream=True,
        timeout=180,
    ) as r:
        r.raise_for_status()
        for line in r.iter_lines():
            if not line:
                continue
            chunk = json.loads(line)
            msg = chunk.get("message", {})
            if msg.get("thinking"):
                print(msg["thinking"], end="", flush=True)
            if msg.get("content"):
                print(msg["content"], end="", flush=True)
    print("\n")


def main():
    load_dotenv()
    ap = argparse.ArgumentParser(description="Local PD2 RAG using Ollama + SQLite")
    ap.add_argument("--host", default=os.environ.get("OLLAMA_HOST", "http://localhost:11434"))
    ap.add_argument("--model", default=os.environ.get("OLLAMA_MODEL", "qwen3:4b"))
    ap.add_argument("--embed-model", default=os.environ.get("OLLAMA_EMBED_MODEL", "nomic-embed-text"))
    ap.add_argument("--db", default=str(DEFAULT_DB))
    ap.add_argument("--top-k", type=int, default=5)
    ap.add_argument(
        "--max-context-chars",
        type=int,
        default=int(os.environ.get("OLLAMA_MAX_CONTEXT_CHARS", "6000")),
        help="Cap retrieved context size for 6GB VRAM speed",
    )
    ap.add_argument("--think", action="store_true", help="Enable Qwen3 thinking mode")

    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("index", help="Index markdown files into SQLite")
    ask_p = sub.add_parser("ask", help="Ask a single question")
    ask_p.add_argument("question", nargs="+")
    sub.add_parser("chat", help="Interactive chat loop")

    args = ap.parse_args()
    if args.cmd == "index":
        cmd_index(args)
    else:
        db_path = Path(args.db)
        if not db_path.exists():
            sys.exit(f"DB not found at {db_path}. Run `python scripts/pd2_rag.py index` first.")
        conn = init_db(db_path)
        if args.cmd == "ask":
            ask_ollama(args, conn, " ".join(args.question))
        elif args.cmd == "chat":
            print(f"PD2 RAG chat (model={args.model}, host={args.host}). Type 'exit' to quit.")
            while True:
                try:
                    q = input("\nYou> ").strip()
                except (EOFError, KeyboardInterrupt):
                    break
                if not q or q.lower() in ("exit", "quit"):
                    break
                ask_ollama(args, conn, q)


if __name__ == "__main__":
    main()
