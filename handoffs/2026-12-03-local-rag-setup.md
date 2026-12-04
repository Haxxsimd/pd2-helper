# Handoff: Local PD2 RAG Setup (2026-12-03)

## Environment
- **Local AI Server:** Headless Proxmox VE on X79 (Xeon E5-2680 v2, 16GB DDR3, GTX 1060 6GB) running an LXC with Ollama (`qwen3:4b`, `qwen3:8b`, `nomic-embed-text`).
- **Main Desktop:** Windows 10 (`C:\Users\Administratör\Downloads\pd2helper`, Python 3.12.10 with `requests`, `beautifulsoup4`, `markdownify`).

## What Was Done This Session
- Created `scripts/pd2_rag.py` — a zero-extra-dependency local RAG tool using SQLite (`rag_db.sqlite`) + Ollama `/api/embed` (`nomic-embed-text`) + `/api/chat` (`qwen3:4b` default, `--max-context-chars 6000` to keep 6GB VRAM fast).
- Updated `.gitignore` to ignore `rag_db.sqlite`.
- Verified `pd2_wiki_export.py` has 20 test pages in `pd2wiki/pages/` and `data/` has 31 curated PD2 markdown files.

## Next Steps for Fresh Session
1. **Expose Ollama on X79 LXC** (if not already listening on LAN):
   - `systemctl edit ollama` -> add `Environment="OLLAMA_HOST=0.0.0.0"` -> `systemctl restart ollama`.
2. **Connect & Test `pd2_rag.py` from Windows 10:**
   - Set `OLLAMA_HOST=http://<X79_LXC_IP>:11434` in `C:\Users\Administratör\Downloads\pd2helper\.env`.
   - Run `python scripts/pd2_rag.py index`.
   - Test `python scripts/pd2_rag.py ask "What are the Barbarian FHR breakpoints?"`.
3. **Expand & Refresh PD2 Data:**
   - Run full `python pd2_wiki_export.py` (skips the 20 existing pages) and re-run `python scripts/pd2_rag.py index`.
   - Refresh `character.md`, `goals.md`, and `stash.md` (`pwsh scripts/import-stash.ps1`) for current characters.
   - Optionally copy any unique personal notes/guides from the Claude Desktop `pd-2` project into `guides/` or `docs/` so `pd2_rag.py` indexes them.
