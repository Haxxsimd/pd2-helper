#!/usr/bin/env python3
"""
Export the Project Diablo 2 wiki to Markdown, for a Claude Project or a local RAG setup.

Install:  pip install requests markdownify beautifulsoup4
Run:      python pd2_wiki_export.py              # full export into ./pd2wiki
          python pd2_wiki_export.py --limit 20   # quick test run
          python pd2_wiki_export.py --combine    # also build a few large files for upload

It is safe to stop and restart: pages that already exist on disk are skipped.
"""
import argparse
import re
import sys
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md

BASE = "https://wiki.projectdiablo2.com"
API_CANDIDATES = ["/w/api.php", "/api.php"]
HEADERS = {"User-Agent": "PD2WikiOfflineExport/1.0 (personal offline copy; slow rate)"}


def find_api(session):
    for path in API_CANDIDATES:
        url = BASE + path
        try:
            r = session.get(url, params={"action": "query", "meta": "siteinfo", "format": "json"}, timeout=20)
            if r.ok and "query" in r.json():
                print(f"API found: {url}")
                return url
        except (requests.RequestException, ValueError):
            pass
    sys.exit("Could not reach the wiki API. If you see 403s, the site may block scripts; "
             "try again later or use Special:Export in a browser.")


def api_get(session, api, params, delay):
    params = {**params, "format": "json", "formatversion": "2"}
    for attempt in range(6):
        try:
            r = session.get(api, params=params, timeout=30)
            if r.status_code in (429, 500, 502, 503, 504):
                wait = delay * (2 ** attempt) + 5
                print(f"  HTTP {r.status_code}, waiting {wait:.0f}s")
                time.sleep(wait)
                continue
            r.raise_for_status()
            return r.json()
        except requests.RequestException as e:
            wait = delay * (2 ** attempt) + 5
            print(f"  {e}, retrying in {wait:.0f}s")
            time.sleep(wait)
    raise RuntimeError("Too many failed requests, stopping.")


def list_pages(session, api, namespace, delay):
    titles, cont = [], {}
    while True:
        data = api_get(session, api, {
            "action": "query", "list": "allpages", "apnamespace": namespace,
            "apfilterredir": "nonredirects", "aplimit": "500", **cont}, delay)
        titles += [p["title"] for p in data["query"]["allpages"]]
        if "continue" not in data:
            return titles
        cont = data["continue"]
        time.sleep(delay)


def html_to_markdown(html):
    soup = BeautifulSoup(html, "html.parser")
    # Remove edit links, table of contents, navboxes and other wiki clutter
    for sel in [".mw-editsection", "#toc", ".toc", ".navbox", ".noprint", "script", "style"]:
        for tag in soup.select(sel):
            tag.decompose()
    for img in soup.find_all("img"):
        img.replace_with(img.get("alt", ""))
    text = md(str(soup), heading_style="ATX", strip=["a"])
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def safe_name(title):
    return re.sub(r'[\\/:*?"<>|]+', "_", title).strip()[:150] + ".md"


def combine(out_dir, max_bytes=2_000_000):
    parts, buf, size = [], [], 0
    for f in sorted(out_dir.glob("pages/*.md")):
        text = f.read_text(encoding="utf-8")
        if size + len(text) > max_bytes and buf:
            parts.append(buf)
            buf, size = [], 0
        buf.append(text)
        size += len(text)
    if buf:
        parts.append(buf)
    for i, chunk in enumerate(parts, 1):
        (out_dir / f"pd2wiki_part{i:02d}.md").write_text("\n\n---\n\n".join(chunk), encoding="utf-8")
    print(f"Combined into {len(parts)} files in {out_dir}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="pd2wiki")
    ap.add_argument("--delay", type=float, default=1.5, help="seconds between requests")
    ap.add_argument("--namespace", default="0", help="0 = articles; e.g. 0|3000 for extra namespaces")
    ap.add_argument("--limit", type=int, default=0, help="only export N pages (test run)")
    ap.add_argument("--combine", action="store_true", help="also merge pages into ~2 MB files")
    args = ap.parse_args()

    out_dir = Path(args.out)
    pages_dir = out_dir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)

    session = requests.Session()
    session.headers.update(HEADERS)
    api = find_api(session)

    titles = []
    for ns in args.namespace.split("|"):
        titles += list_pages(session, api, ns, args.delay)
    if args.limit:
        titles = titles[:args.limit]
    print(f"{len(titles)} pages to export")

    failed = []
    for i, title in enumerate(titles, 1):
        path = pages_dir / safe_name(title)
        if path.exists():
            continue
        try:
            data = api_get(session, api, {
                "action": "parse", "page": title, "prop": "text",
                "disableeditsection": "1", "disabletoc": "1"}, args.delay)
            if "error" in data:
                raise RuntimeError(data["error"].get("info", "parse error"))
            body = html_to_markdown(data["parse"]["text"])
            url = f"{BASE}/wiki/{title.replace(' ', '_')}"
            path.write_text(f"# {title}\n\nSource: {url}\n\n{body}\n", encoding="utf-8")
            print(f"[{i}/{len(titles)}] {title}")
        except Exception as e:
            print(f"[{i}/{len(titles)}] FAILED {title}: {e}")
            failed.append(title)
        time.sleep(args.delay)

    if failed:
        (out_dir / "failed.txt").write_text("\n".join(failed), encoding="utf-8")
        print(f"{len(failed)} pages failed, listed in failed.txt (rerun to retry)")
    if args.combine:
        combine(out_dir)
    print("Done.")


if __name__ == "__main__":
    main()
