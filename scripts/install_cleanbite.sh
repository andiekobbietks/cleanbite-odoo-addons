#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"
pkill -f odoo-bin || true
sleep 2
. .codespace/venv/bin/activate
python .codespace/odoo/odoo-bin -c odoo.conf -d cleanbite_demo -i cleanbite_bbb --stop-after-init > /tmp/odoo_install.log 2>&1
echo INSTALL_OK
nohup python .codespace/odoo/odoo-bin -c odoo.conf -d cleanbite_demo > /tmp/odoo.log 2>&1 &
sleep 6
curl -s -o /dev/null -w 'HTTP:%{http_code}\n' http://127.0.0.1:8069/web/login || true
echo RESTART_DONE
