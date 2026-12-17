#!/usr/bin/env python3
"""Make archived external-source pages work offline.

Reads docs/sources/external-links/manifest.json, downloads CSS/JS/images/fonts/media
referenced by each archived HTML page into docs/sources/external-links/assets/,
rewrites references to local paths, and records results in manifest.json.
Static rendering works offline after this. Dynamic features (search, live APIs,
app routing that calls a server) do not. Run from repo root:
    python scripts/archive_offline.py
"""
import hashlib
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ARCH = REPO / "docs" / "sources" / "external-links"
ASSETS = ARCH / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)

MAX_FILE = 5 * 1024 * 1024
MAX_TOTAL = 80 * 1024 * 1024

ASSET_EXTS = {
    ".css", ".js", ".mjs", ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp",
    ".ico", ".woff", ".woff2", ".ttf", ".otf", ".eot", ".mp4", ".webm",
    ".mp3", ".wav", ".ogg",
}
TAG_ASSET = {"link", "script", "img", "source", "video", "audio", "input", "embed", "track"}

cache = {}
failures = []
stats = {"downloaded": 0, "bytes": 0, "rewritten_refs": 0}


def sanitize_name(name):
    name = re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-._")
    return name[:60] or "asset"


def ext_from(url, ctype):
    path = urllib.parse.urlparse(url).path.lower()
    for ext in ASSET_EXTS:
        if path.endswith(ext):
            return ext
    if "css" in ctype:
        return ".css"
    if "javascript" in ctype:
        return ".js"
    if "font" in ctype:
        return ".woff2"
    if "image/png" in ctype:
        return ".png"
    if "image/jpeg" in ctype:
        return ".jpg"
    if "image/svg" in ctype:
        return ".svg"
    if "image/webp" in ctype:
        return ".webp"
    if "image/gif" in ctype:
        return ".gif"
    return ".bin"


def process_css(data_bytes, base_url):
    text = data_bytes.decode("utf-8", errors="ignore")

    def repl(m):
        ref = (m.group(1) or m.group(2) or m.group(3) or "").strip()
        if not ref or ref.startswith(("data:", "#")):
            return m.group(0)
        absurl = urllib.parse.urljoin(base_url, ref)
        fname = fetch_asset(absurl, bare=True)
        if fname:
            stats["rewritten_refs"] += 1
            return "url(" + fname + ")"
        return m.group(0)

    return re.sub(r"url\(\s*(?:\"([^\"]*)\"|'([^']*)'|([^)]*))\)", repl, text).encode("utf-8", errors="ignore")


def fetch_asset(absurl, bare=False, depth=0):
    if absurl in cache:
        return cache[absurl]
    if stats["bytes"] > MAX_TOTAL:
        failures.append({"url": absurl, "error": "total_cap"})
        cache[absurl] = None
        return None
    try:
        req = urllib.request.Request(absurl, headers={"User-Agent": "Mozilla/5.0 CleanBite-source-archive"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
            ctype = resp.headers.get("Content-Type", "")
        if len(data) > MAX_FILE:
            failures.append({"url": absurl, "error": "too_large_%d" % len(data)})
            cache[absurl] = None
            return None
        ext = ext_from(absurl, ctype)
        if ext == ".css" and depth == 0:
            data = process_css(data, absurl)
        base = sanitize_name(Path(urllib.parse.urlparse(absurl).path).name or "asset")
        if "." not in base:
            base = base + ext
        fname = hashlib.sha256(absurl.encode()).hexdigest()[:10] + "-" + base
        (ASSETS / fname).write_bytes(data)
        cache[absurl] = fname
        stats["downloaded"] += 1
        stats["bytes"] += len(data)
        return fname
    except Exception as e:
        failures.append({"url": absurl, "error": type(e).__name__})
        cache[absurl] = None
        return None


def is_asset(absurl, tag):
    if tag.lower() in TAG_ASSET:
        return True
    path = urllib.parse.urlparse(absurl).path.lower()
    return any(path.endswith(e) for e in ASSET_EXTS)


def rewrite_page(html_text, page_url, page_map):
    def tag_repl(m):
        whole = m.group(0)
        tag = m.group(1).lower()

        def attr_repl(am):
            attr = am.group(1).lower()
            ref = am.group(3) if am.group(3) is not None else am.group(4)
            quote = '"' if am.group(3) is not None else "'"
            if not ref or ref.startswith(("data:", "javascript:", "mailto:", "tel:", "#", "assets/")):
                return am.group(0)
            if attr == "srcset":
                parts = []
                for cand in ref.split(","):
                    bits = cand.strip().split()
                    if not bits:
                        continue
                    absurl = urllib.parse.urljoin(page_url, bits[0])
                    fname = fetch_asset(absurl) if is_asset(absurl, tag) else None
                    if fname:
                        stats["rewritten_refs"] += 1
                        bits[0] = "assets/" + fname
                    parts.append(" ".join(bits))
                return attr + "=" + quote + ", ".join(parts) + quote
            absurl = urllib.parse.urljoin(page_url, ref)
            fragment = ""
            if tag == "a":
                nofrag, _, frag = absurl.partition("#")
                if nofrag in page_map:
                    stats["rewritten_refs"] += 1
                    fragment = ("#" + frag) if frag else ""
                    return attr + "=" + quote + page_map[nofrag] + fragment + quote
                return am.group(0)
            if is_asset(absurl, tag):
                fname = fetch_asset(absurl)
                if fname:
                    stats["rewritten_refs"] += 1
                    return attr + "=" + quote + "assets/" + fname + quote
            return am.group(0)

        return re.sub(r"\b(src|href|poster|data-src|srcset)\s*=\s*(\"([^\"]*)\"|'([^']*)')", attr_repl, whole, flags=re.I)

    text = re.sub(r"<(link|script|img|source|video|audio|a|input|embed|track)\b[^>]*>", tag_repl, html_text, flags=re.I | re.S)

    # Inline style url(...) references.
    def style_repl(m):
        ref = (m.group(1) or m.group(2) or m.group(3) or "").strip()
        if not ref or ref.startswith(("data:", "#", "assets/")):
            return m.group(0)
        absurl = urllib.parse.urljoin(page_url, ref)
        fname = fetch_asset(absurl) if is_asset(absurl, "style") else None
        if fname:
            stats["rewritten_refs"] += 1
            return "url(assets/" + fname + ")"
        return m.group(0)

    text = re.sub(r"url\(\s*(?:\"([^\"]*)\"|'([^']*)'|([^)]*))\)", style_repl, text)
    return text


def main():
    manifest = json.loads((ARCH / "manifest.json").read_text(encoding="utf-8"))
    pages = [e for e in manifest["sources"] if e.get("status") == "ARCHIVED" and (e.get("file") or "").endswith(".html")]
    page_map = {}
    for e in pages:
        page_map[e["url"]] = e["file"]
        page_map[e["url"].rstrip("/")] = e["file"]
    print("PAGES", len(pages), flush=True)
    for e in pages:
        path = ARCH / e["file"]
        if not path.exists():
            print("MISSING_PAGE", e["file"], flush=True)
            continue
        raw = path.read_bytes()
        text = raw.decode("utf-8", errors="surrogateescape")
        try:
            new_text = rewrite_page(text, e["url"], page_map)
        except Exception as exc:
            print("PAGE_FAIL", e["file"], type(exc).__name__, flush=True)
            failures.append({"url": e["url"], "error": "page_" + type(exc).__name__})
            continue
        path.write_bytes(new_text.encode("utf-8", errors="surrogateescape"))
        e["offline_rewritten"] = True
        print("REWRITTEN", e["file"], flush=True)
    manifest["offline_assets"] = {
        "downloaded": stats["downloaded"],
        "bytes": stats["bytes"],
        "rewritten_refs": stats["rewritten_refs"],
        "failures": failures[:50],
    }
    (ARCH / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    index_path = ARCH / "INDEX.md"
    index_text = index_path.read_text(encoding="utf-8", errors="ignore") if index_path.exists() else ""
    note = "Offline viewing: HTML in this folder is rewritten to load CSS/JS/images/fonts from ./assets/. Static content renders offline. Dynamic features (search, live data, server-driven routing) do not. Failures are listed in manifest.json under offline_assets.\n\n"
    if "Offline viewing:" not in index_text[:600]:
        lines = index_text.splitlines()
        if lines and lines[0].startswith("#"):
            lines.insert(2, note.rstrip())
            index_text = "\n".join(lines) + "\n"
        else:
            index_text = note + index_text
        index_path.write_text(index_text, encoding="utf-8")
    print("ASSETS_DOWNLOADED", stats["downloaded"], flush=True)
    print("ASSETS_BYTES", stats["bytes"], flush=True)
    print("REWRITTEN_REFS", stats["rewritten_refs"], flush=True)
    print("FAILURES", len(failures), flush=True)
    for f in failures[:20]:
        print("FAIL", f["error"], f["url"][:110], flush=True)


if __name__ == "__main__":
    main()
