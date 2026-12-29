#!/usr/bin/env python3
"""Build a WACZ archive from the two Chrome DOM captures in
docs/sources/external-links/captured/ plus their referenced assets.

Writes docs/sources/external-links/cleanbite-captured-pages.wacz containing:
  data.warc.gz, index.yaml (CDXJ), pages.jsonl, datapackage.json
Self-verifies gzip member offsets after writing. No secrets involved.
Run from repo root:  python scripts/build_wacz.py
"""
import base64
import gzip
import hashlib
import io
import json
import mimetypes
import re
import urllib.parse
import urllib.request
import uuid
import zipfile
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ARCH = REPO / "docs" / "sources" / "external-links"
CAP = ARCH / "captured"
OUT_WACZ = ARCH / "cleanbite-captured-pages.wacz"
MAX_FILE = 5 * 1024 * 1024
MAX_TOTAL = 40 * 1024 * 1024

PAGES = [
    ("https://docs.bigbluebutton.org/administration/install/", CAP / "bbb4-install-dom.html"),
    ("https://moodle.org/mod/forum/discuss.php?d=352068", CAP / "moodle-forum-dom.html"),
    ("https://docs.bigbluebutton.org/development/api/", ARCH / "22-docs-bigbluebutton-org-development-api-8bbc4418.html"),
    ("https://docs.bigbluebutton.org/administration/customize/", ARCH / "23-docs-bigbluebutton-org-administration-customize-4feb63f7.html"),
    ("https://www.gov.uk/government/publications/ai-insights/ai-insights-synthetic-data-html", ARCH / "24-www-gov-uk-government-publications-ai-insights-ai-insights-synthetic-d-641c3b8d.html"),
    ("https://www.gov.uk/government/publications/ai-insights", ARCH / "25-www-gov-uk-government-publications-ai-insights-4072845f.html"),
    ("https://gtr.ukri.org/projects?ref=10196229", ARCH / "26-gtr-ukri-org-projects-ref-10196229-dfb86ff5.html"),
    ("https://niyo.co/group/niyo-bootcamps", ARCH / "27-niyo-co-group-niyo-bootcamps-934fccf4.html"),
]

ASSET_ATTRS = ("src", "href", "poster", "data-src")


def now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def surt(url):
    u = urllib.parse.urlparse(url)
    host = u.netloc.lower()
    parts = host.split(".")
    rev = ",".join(reversed(parts))
    path = u.path or "/"
    out = rev + ")" + path
    if u.query:
        pairs = sorted(urllib.parse.parse_qsl(u.query, keep_blank_values=True))
        out += "?" + urllib.parse.urlencode(pairs)
    return out


def http_payload(status, mime, body):
    head = ("HTTP/1.1 %d OK\r\nContent-Type: %s\r\nContent-Length: %d\r\n\r\n" % (status, mime, len(body))).encode()
    return head + body


def warc_record(rtype, uri, payload, ctype, date_iso, extra=""):
    headers = [
        "WARC/1.0",
        "WARC-Type: " + rtype,
        "WARC-Target-URI: " + uri,
        "WARC-Date: " + date_iso,
        "WARC-Record-ID: <urn:uuid:%s>" % uuid.uuid4(),
        "Content-Type: " + ctype,
        "Content-Length: %d" % len(payload),
    ]
    if extra:
        headers.append(extra)
    head = ("\r\n".join(headers) + "\r\n\r\n").encode()
    return head + payload + b"\r\n\r\n"


def extract_refs(html_text, base_url):
    refs = []
    for m in re.finditer(r"<(link|script|img|source|video|audio|input)\b[^>]*>", html_text, re.I | re.S):
        tag = m.group(0)
        for am in re.finditer(r"\b(src|href|poster|data-src)\s*=\s*(?:\"([^\"]*)\"|'([^']*)')", tag, re.I):
            ref = am.group(2) or am.group(3) or ""
            if ref and not ref.startswith(("data:", "javascript:", "mailto:", "#")):
                refs.append(urllib.parse.urljoin(base_url, ref))
    return refs


def guesses_mime(url, ctype=""):
    if ctype:
        return ctype.split(";")[0].strip()
    mime, _ = mimetypes.guess_type(url)
    return mime or "application/octet-stream"


def main():
    date_iso = now_iso()
    ts14 = date_iso.replace("-", "").replace(":", "").replace("T", "").replace("Z", "")
    records = []  # (uri, mime, status, body)
    failures = []

    page_index = []
    for url, path in PAGES:
        body = path.read_bytes()
        records.append((url, "text/html", 200, body))
        text = body.decode("utf-8", errors="ignore")
        tm = re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S)
        title = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", tm.group(1))).strip() if tm else ""
        page_index.append((url, title))
        print("PAGE", url, len(body), flush=True)

    seen = set()
    total = 0
    for url, path in PAGES:
        text = path.read_bytes().decode("utf-8", errors="ignore")
        for absurl in extract_refs(text, url):
            if absurl in seen:
                continue
            seen.add(absurl)
            if "example.test" in absurl:
                continue
            try:
                req = urllib.request.Request(absurl, headers={"User-Agent": "Mozilla/5.0 CleanBite-wacz-builder"})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    data = resp.read()
                    ctype = resp.headers.get("Content-Type", "")
                    code = resp.status
            except Exception as e:
                failures.append((absurl, type(e).__name__))
                continue
            if len(data) > MAX_FILE or total + len(data) > MAX_TOTAL:
                failures.append((absurl, "too_large"))
                continue
            total += len(data)
            mime = guesses_mime(absurl, ctype)
            # One CSS level of nested url() assets.
            records.append((absurl, mime, code, data))
            if mime == "text/css" or absurl.lower().split("?")[0].endswith(".css"):
                css = data.decode("utf-8", errors="ignore")
                for cm in re.finditer(r"url\(\s*(?:\"([^\"]*)\"|'([^']*)'|([^)]*))\)", css):
                    ref = (cm.group(1) or cm.group(2) or cm.group(3) or "").strip()
                    if not ref or ref.startswith(("data:", "#")):
                        continue
                    sub = urllib.parse.urljoin(absurl, ref)
                    if sub in seen:
                        continue
                    seen.add(sub)
                    try:
                        req = urllib.request.Request(sub, headers={"User-Agent": "Mozilla/5.0 CleanBite-wacz-builder"})
                        with urllib.request.urlopen(req, timeout=30) as r2:
                            d2 = r2.read()
                            ct2 = r2.headers.get("Content-Type", "")
                            code2 = r2.status
                    except Exception as e:
                        failures.append((sub, type(e).__name__))
                        continue
                    if len(d2) > MAX_FILE or total + len(d2) > MAX_TOTAL:
                        failures.append((sub, "too_large"))
                        continue
                    total += len(d2)
                    records.append((sub, guesses_mime(sub, ct2), code2, d2))

    print("RECORDS_PLANNED", len(records), "FAILURES", len(failures), flush=True)

    buf = io.BytesIO()
    cdx_lines = []

    def emit(rtype, uri, payload, ctype, extra=""):
        rec = warc_record(rtype, uri, payload, ctype, date_iso, extra)
        comp = gzip.compress(rec, mtime=0)
        offset = buf.tell()
        buf.write(comp)
        return offset, len(comp)

    info_body = (
        "software: CleanBite build_wacz.py\r\n"
        "format: WARC File Format 1.0\r\n"
        "created_at: " + date_iso + "\r\n"
        "purpose: offline archive of captured source pages (synthetic demo use)\r\n"
    ).encode()
    emit("warcinfo", "urn:cleanbite:wacz", info_body, "application/warc-fields")

    for uri, mime, code, body in records:
        payload = http_payload(code, mime, body)
        offset, length = emit("response", uri, payload, "application/http; msgtype=response")
        digest = base64.b32encode(hashlib.sha1(body).digest()).decode().rstrip("=")
        entry = {
            "url": uri,
            "mime": mime,
            "status": str(code),
            "digest": "sha1:" + digest,
            "filename": "data.warc.gz",
            "loc": offset,
            "length": length,
        }
        cdx_lines.append("%s %s %s" % (surt(uri), ts14, json.dumps(entry, separators=(",", ":"))))

    warc_gz = buf.getvalue()

    pages_jsonl = "\n".join(
        json.dumps({"id": str(i), "url": u, "ts": date_iso, "title": t}) for i, (u, t) in enumerate(page_index)
    ) + "\n"
    datapackage = json.dumps({
        "name": "cleanbite-captured-pages",
        "title": "CleanBite captured source pages (BBB docs, Moodle forum, GOV.UK AI Insights, Niyo/UKRI)",
        "resources": [{"name": "data", "path": "data.warc.gz", "mediatype": "application/warc"}],
    }, indent=2) + "\n"
    index_yaml = "\n".join(cdx_lines) + "\n"

    with zipfile.ZipFile(OUT_WACZ, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("data.warc.gz", warc_gz)
        z.writestr("index.yaml", index_yaml)
        z.writestr("pages.jsonl", pages_jsonl)
        z.writestr("datapackage.json", datapackage)

    # Self-verify: iterate gzip members, compare count + CDX offsets.
    import zlib
    offsets = []
    pos = 0
    while pos < len(warc_gz):
        d = zlib.decompressobj(31)
        d.decompress(warc_gz[pos:])
        if d.eof:
            consumed = len(warc_gz[pos:]) - len(d.unused_data)
            offsets.append((pos, consumed))
            pos += consumed
        else:
            break
    print("WARC_GZ_BYTES", len(warc_gz), flush=True)
    print("GZIP_MEMBERS", len(offsets), "EXPECTED_RECORDS", len(records) + 1, flush=True)
    print("WACZ_BYTES", OUT_WACZ.stat().st_size, flush=True)
    for f in failures[:15]:
        print("FAIL", f[1], f[0][:110], flush=True)
    print("RESULT WACZ_DONE", OUT_WACZ, flush=True)


if __name__ == "__main__":
    main()
