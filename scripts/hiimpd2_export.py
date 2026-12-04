#!/usr/bin/env python3
"""
Export tier lists and guides from hiimpd2.com to Markdown in docs/.

Usage:
  python scripts/hiimpd2_export.py
  python scripts/hiimpd2_export.py --force
"""
import argparse
import re
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md

BASE = "https://hiimpd2.com"
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "docs"
HEADERS = {"User-Agent": "PD2HelperOfflineExport/1.0 (personal offline copy; polite rate)"}

PAGES = [
    "/solo",
    "/group",
    "/boss",
    "/starter",
    "/season-14",
    "/boss-guide",
    "/reset-guide",
    "/map-pathing",
    "/pathfinding",
    "/advanced-stats",
]


def html_to_markdown(html: str, url: str) -> str:
    """Extract the <main> content from a hiimpd2.com page and convert it to clean Markdown."""
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else url

    content = soup.find("main") or soup.find("article") or soup.body or soup
    for tag in content.find_all(["script", "style", "noscript", "svg", "nav", "footer"]):
        tag.decompose()

    body_md = md(str(content), heading_style="ATX", bullets="-")
    body_md = re.sub(r"\n{3,}", "\n\n", body_md).strip()
    return f"# {title}\n\nSource: {url}\n\n{body_md}\n"


def export_pages(delay: float = 0.5, force: bool = False) -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update(HEADERS)

    exported = 0
    for idx, path in enumerate(PAGES, start=1):
        slug = path.strip("/").replace("/", "-")
        out_path = OUT_DIR / f"hiimpd2-{slug}.md"
        if out_path.exists() and not force:
            print(f"[{idx}/{len(PAGES)}] Skip existing {out_path.name}")
            continue

        url = BASE + path
        r = session.get(url, timeout=20)
        r.raise_for_status()
        markdown = html_to_markdown(r.text, url)
        out_path.write_text(markdown, encoding="utf-8")
        exported += 1
        print(f"[{idx}/{len(PAGES)}] Saved {out_path.name} ({len(markdown)} chars)")
        time.sleep(delay)

    return exported


def main() -> None:
    parser = argparse.ArgumentParser(description="Export hiimpd2.com guides and tier lists to docs/")
    parser.add_argument("--delay", type=float, default=0.5, help="Delay between requests in seconds")
    parser.add_argument("--force", action="store_true", help="Overwrite existing exported files")
    args = parser.parse_args()

    count = export_pages(delay=args.delay, force=args.force)
    print(f"Done. Exported {count} page(s) to {OUT_DIR}.")


if __name__ == "__main__":
    main()
