#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "Starting PostgreSQL (ignored if already running)..."
docker compose up -d db || echo "docker compose skipped/failed; assuming PostgreSQL already on 127.0.0.1:5432"

echo "Starting fake BBB API on :8765..."
if ! pgrep -f "demo/cleanbite-bbb-demo/fake_bbb_api.py" >/dev/null 2>&1; then
  nohup python3 demo/cleanbite-bbb-demo/fake_bbb_api.py > /tmp/cleanbite_fake_bbb.log 2>&1 &
  echo "Fake BBB started."
else
  echo "Fake BBB already running."
fi

echo "Starting Odoo 19 on :8069..."
. .codespace/venv/bin/activate
python .codespace/odoo/odoo-bin -c odoo.conf -d cleanbite_demo -i cleanbite_bbb --stop-after-init
exec python .codespace/odoo/odoo-bin -c odoo.conf -d cleanbite_demo
