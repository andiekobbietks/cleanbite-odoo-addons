#!/usr/bin/env bash
set -euo pipefail

# Runs inside Codespace (Linux), not on local Windows PC.
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WORK_DIR="${ROOT_DIR}/.codespace"
mkdir -p "${WORK_DIR}"

echo "[1/5] System deps for Odoo"
sudo apt-get update
sudo apt-get install -y git python3-venv python3-dev build-essential libpq-dev libxml2-dev libxslt1-dev libldap2-dev libsasl2-dev libjpeg-dev libffi-dev

echo "[2/5] Clone Odoo 19 (shallow, sparse) if missing"
if [ ! -d "${WORK_DIR}/odoo/.git" ]; then
  git clone --depth 1 --branch 19.0 --filter=blob:none --sparse https://github.com/odoo/odoo.git "${WORK_DIR}/odoo"
  git -C "${WORK_DIR}/odoo" sparse-checkout set odoo addons/mail addons/calendar addons/contacts addons/crm addons/sms addons/web addons/base_setup addons/website addons/im_livechat
else
  echo "Odoo repo already present"
fi

echo "[3/5] Clone OCA calendar (resource_booking) if missing"
if [ ! -d "${WORK_DIR}/oca-calendar/.git" ]; then
  git clone --depth 1 --branch 16.0 https://github.com/OCA/calendar.git "${WORK_DIR}/oca-calendar"
else
  echo "OCA calendar repo already present"
fi

echo "[4/5] Python venv + Odoo requirements"
python3 -m venv "${WORK_DIR}/venv"
. "${WORK_DIR}/venv/bin/activate"
pip install --upgrade pip wheel
pip install -r "${WORK_DIR}/odoo/requirements.txt"

echo "[5/5] Done"
echo "Next:"
echo "  docker compose up -d db"
echo "  . .codespace/venv/bin/activate"
echo "  python .codespace/odoo/odoo-bin -c odoo.conf"
