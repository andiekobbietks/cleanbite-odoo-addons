#!/usr/bin/env python3
"""Archive external source links from README.md + dossier into repo docs/sources/external-links/.
Saves original bytes (HTML/text), redacts the public demo secret if present,
writes manifest.json + INDEX.md. Ephemeral codespace links and own-repo links are listed as skipped.
This script is a local tool only; it is not committed (it embeds the redaction token).
"""
import hashlib
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons")
OUT = REPO / "docs" / "sources" / "external-links"
OUT.mkdir(parents=True, exist_ok=True)

import os as _os
SECRET_TOKEN = _os.environ.get("BBB_DEMO_SECRET", "").encode()
REDACTED = b"[REDACTED-PUBLIC-DEMO-SECRET]"

def sanitize(text):
    return text.replace("\u2014", "-").replace("\u2013", "-")

def extract_urls(path):
    text = path.read_text(encoding="utf-8", errors="ignore")
    urls = re.findall(r"https://[^\s\)\]\"'<>]+", text)
    cleaned = []
    for u in urls:
        u = u.rstrip(".,;:")
        cleaned.append(u)
    return cleaned

# Clean previous archive outputs (top level files only).
for old in OUT.iterdir():
    if old.is_file():
        old.unlink()

all_urls = []
scan_files = [REPO / "README.md"]
for md in sorted((REPO / "docs").rglob("*.md")):
    if "docs/sources/" in str(md).replace("\\", "/"):
        continue
    scan_files.append(md)
print("SCAN_FILES", len(scan_files), flush=True)
for path in scan_files:
    for u in extract_urls(path):
        if u not in all_urls:
            all_urls.append(u)

print("UNIQUE_URLS", len(all_urls), flush=True)

def slug_for(url):
    m = re.sub(r"^https://", "", url)
    m = re.sub(r"[^A-Za-z0-9]+", "-", m).strip("-")[:70]
    return m or "root"

def ext_for(url, ctype):
    if "json" in ctype:
        return ".json"
    if "text/plain" in ctype or "markdown" in ctype:
        return ".txt"
    if url.endswith(".md"):
        return ".md"
    if url.endswith(".sh"):
        return ".sh"
    if url.endswith(".py"):
        return ".py"
    return ".html"

manifest = []
index_lines = []
index_lines.append("# External source archive (offline copies)")
index_lines.append("")
index_lines.append("Fetched: " + datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"))
index_lines.append("")
index_lines.append("Original bytes as served, except the public demo secret is replaced with [REDACTED-PUBLIC-DEMO-SECRET] where present. Ephemeral Codespace forwarded links and this repo's own GitHub links are listed as skipped, not downloaded.")
index_lines.append("")

for i, url in enumerate(sorted(all_urls), start=1):
    entry = {"url": url, "status": "", "file": "", "bytes": 0, "sha256": "", "note": ""}
    low = url.lower()
    if "github.com/andiekobbietks/" in low:
        entry["status"] = "SKIPPED_OWN_REPO"
        entry["note"] = "Already in this git repository."
        manifest.append(entry)
        index_lines.append("- SKIPPED (own repo): " + url)
        continue
    if ".github.dev" in low:
        entry["status"] = "SKIPPED_EPHEMERAL"
        entry["note"] = "Codespace forwarded port; requires GitHub auth and changes per Codespace."
        manifest.append(entry)
        index_lines.append("- SKIPPED (ephemeral Codespace link): " + url)
        continue
    is_youtube = "youtube.com" in low or "youtu.be" in low
    fetch_url = url
    # GitHub blob pages for text files: fetch raw content instead of the HTML wrapper.
    gm = re.match(r"https://github\.com/([^/]+/[^/]+)/blob/([^/]+)/(.+)$", url)
    if gm and gm.group(3).rsplit(".", 1)[-1] in ("sh", "py", "md", "txt", "yml", "yaml"):
        fetch_url = "https://raw.githubusercontent.com/%s/%s/%s" % (gm.group(1), gm.group(2), gm.group(3))
        entry["note"] = "Fetched raw file content from GitHub."
    if is_youtube:
        fetch_url = "https://www.youtube.com/oembed?url=" + urllib.parse.quote(url, safe="") + "&format=json"
        entry["note"] = "Video page; saved oEmbed metadata JSON instead of the video page."
    try:
        req = urllib.request.Request(fetch_url, headers={"User-Agent": "Mozilla/5.0 CleanBite-source-archive"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
            ctype = resp.headers.get("Content-Type", "")
            code = resp.status
        redacted = SECRET_TOKEN in data
        if redacted:
            data = data.replace(SECRET_TOKEN, REDACTED)
        ext = ext_for(fetch_url, ctype)
        fname = "%02d-%s-%s%s" % (i, slug_for(url), hashlib.sha256(url.encode()).hexdigest()[:8], ext)
        (OUT / fname).write_bytes(data)
        entry["status"] = "ARCHIVED"
        entry["file"] = fname
        entry["bytes"] = len(data)
        entry["sha256"] = hashlib.sha256(data).hexdigest()
        entry["http"] = code
        if redacted:
            entry["note"] = (entry["note"] + " Demo secret redacted on save.").strip()
        title = ""
        if ext == ".html":
            m = re.search(r"<title[^>]*>(.*?)</title>", data.decode("utf-8", errors="ignore"), re.I | re.S)
            if m:
                title = sanitize(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(1))).strip())[:90]
        index_lines.append("- ARCHIVED `%s` (%s bytes) <%s>%s" % (fname, len(data), url, (" - " + title) if title else ""))
        print("ARCHIVED", fname, len(data), flush=True)
    except Exception as e:
        entry["status"] = "FAILED"
        entry["note"] = type(e).__name__
        manifest.append(entry)
        index_lines.append("- FAILED (%s): %s" % (type(e).__name__, url))
        print("FAILED", url, type(e).__name__, flush=True)
        continue
    manifest.append(entry)

(OUT / "manifest.json").write_text(json.dumps({"fetched_utc": datetime.now(timezone.utc).isoformat(), "sources": manifest}, indent=2), encoding="utf-8")
(OUT / "INDEX.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")
archived = sum(1 for m in manifest if m["status"] == "ARCHIVED")
print("ARCHIVED_COUNT", archived, "TOTAL", len(manifest), flush=True)
print("INDEX", OUT / "INDEX.md", flush=True)
