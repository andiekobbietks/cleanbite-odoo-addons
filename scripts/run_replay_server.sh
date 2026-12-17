#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

if [ -f .codespace/venv/bin/activate ]; then
  . .codespace/venv/bin/activate
fi
export PATH="$HOME/.local/bin:$PATH"

if ! command -v wayback >/dev/null 2>&1; then
  echo "Installing pywb (replay server)..."
  pip install --no-cache-dir pywb
fi

REPLAY_DIR="$ROOT_DIR/.codespace/pywb"
mkdir -p "$REPLAY_DIR/collections/archive/archives"
cp -f docs/sources/external-links/cleanbite-captured-pages.wacz "$REPLAY_DIR/collections/archive/archives/"
# pywb indexes .warc.gz directly; extract it from the WACZ package.
python3 - <<'PYEOF'
import zipfile
src = ".codespace/pywb/collections/archive/archives/cleanbite-captured-pages.wacz"
with zipfile.ZipFile(src) as z:
    z.extract("data.warc.gz", ".codespace/pywb/collections/archive/archives")
print("extracted data.warc.gz")
PYEOF

# First run: initialise a proper pywb collection and index the WARC.
# Manual collection dirs (no config.yaml) are moved aside first, because
# wb-manager init refuses to reuse an existing directory.
if [ ! -f "$REPLAY_DIR/collections/archive/config.yaml" ]; then
  if [ -d "$REPLAY_DIR/collections/archive" ]; then
    rm -rf "$REPLAY_DIR/collections/archive-manual"
    mv "$REPLAY_DIR/collections/archive" "$REPLAY_DIR/collections/archive-manual"
  fi
  (cd "$REPLAY_DIR" && wb-manager init archive)
  (cd "$REPLAY_DIR" && wb-manager add archive collections/archive-manual/archives/data.warc.gz)
  echo "pywb collection initialised and indexed"
fi

cd "$REPLAY_DIR"
if ! curl -s -o /dev/null http://127.0.0.1:8080/ 2>/dev/null; then
  nohup wayback --port 8080 > /tmp/pywb.log 2>&1 &
  echo "pywb started, log at /tmp/pywb.log"
else
  echo "pywb already responding on 8080"
fi
sleep 5
curl -s -o /dev/null -w 'HTTP:%{http_code}\n' http://127.0.0.1:8080/ || true
echo "Replay URLs:"
echo "  http://127.0.0.1:8080/archive/20261217000000/https://docs.bigbluebutton.org/administration/install/"
echo "  http://127.0.0.1:8080/archive/20261217000000/https://moodle.org/mod/forum/discuss.php?d=352068"
echo "Stop with: pkill -f wayback"
