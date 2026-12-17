#!/usr/bin/env python3
"""One-shot Codespace repair: full Odoo 19 clone, fresh DB, install
cleanbite_bbb, start fake BBB + Odoo. Prints only STEP/RESULT markers.
Never prints environment values or tokens.
Run (in Codespace): python3 scripts/codespace_fix.py
"""
import shutil
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".codespace"
ODOO = WORK / "odoo"
OCA = WORK / "oca-calendar"
VENV_PY = WORK / "venv" / "bin" / "python"


def step(name):
    print("STEP " + name, flush=True)


def run(cmd, log_path, cwd=None):
    with open(log_path, "ab") as log:
        return subprocess.run(cmd, cwd=cwd, stdout=log, stderr=subprocess.STDOUT).returncode


def clone(url, branch, dest):
    if dest.exists():
        shutil.rmtree(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    return subprocess.run(
        ["git", "clone", "--depth", "1", "--branch", branch, url, str(dest)],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    ).returncode


def port_open(port):
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=2):
            return True
    except OSError:
        return False


def tail(path, lines=40):
    try:
        data = Path(path).read_text(errors="ignore").splitlines()
    except OSError:
        print("LOG_UNAVAILABLE " + str(path))
        return
    for line in data[-lines:]:
        print(line, flush=True)


def main():
    step("clone_odoo")
    if not (ODOO / "addons" / "hr_timesheet" / "__manifest__.py").exists():
        if clone("https://github.com/odoo/odoo.git", "19.0", ODOO) != 0:
            print("RESULT ODOO_CLONE_FAIL")
            return 2
    print("ODOO_OK", flush=True)

    step("clone_oca")
    if not (OCA / "resource_booking" / "__manifest__.py").exists():
        rc = clone("https://github.com/OCA/calendar.git", "19.0", OCA)
        print("OCA_OK" if rc == 0 else "OCA_SKIPPED", flush=True)

    step("venv")
    if not VENV_PY.exists():
        if subprocess.run([sys.executable, "-m", "venv", str(WORK / "venv")]).returncode != 0:
            print("RESULT VENV_FAIL")
            return 2
    marker = WORK / ".pip_done"
    if not marker.exists():
        pip = str(WORK / "venv" / "bin" / "pip")
        subprocess.run([pip, "install", "--upgrade", "pip", "wheel"],
                       stdout=open("/tmp/fix_pip.log", "ab"), stderr=subprocess.STDOUT)
        rc = run([pip, "install", "-r", str(ODOO / "requirements.txt")], "/tmp/fix_pip.log")
        if rc != 0:
            print("RESULT PIP_FAIL")
            tail("/tmp/fix_pip.log")
            return 2
        marker.touch()
    print("VENV_OK", flush=True)

    step("postgres")
    subprocess.run(["docker", "compose", "up", "-d", "db"], cwd=str(ROOT),
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(30):
        if port_open(5432):
            break
        time.sleep(2)
    if not port_open(5432):
        print("RESULT PG_FAIL")
        return 2
    print("PG_OK", flush=True)

    step("drop_db")
    rc = subprocess.run([str(VENV_PY), str(ROOT / "scripts" / "fix_drop_db.py")]).returncode
    if rc != 0:
        print("RESULT DROP_DB_FAIL")
        return 2

    step("odoo_init")
    init_log = "/tmp/odoo_init.log"
    rc = run([str(VENV_PY), str(ODOO / "odoo-bin"), "-c", str(ROOT / "odoo.conf"),
              "-d", "cleanbite_demo", "-i", "cleanbite_bbb", "--stop-after-init"], init_log)
    if rc != 0:
        print("RESULT INIT_FAIL")
        tail(init_log)
        return 3
    print("INIT_OK", flush=True)

    step("fake_bbb")
    if not port_open(8765):
        demo = ROOT / "demo" / "cleanbite-bbb-demo"
        log = open("/tmp/cleanbite_fake_bbb.log", "ab")
        subprocess.Popen([sys.executable, str(demo / "fake_bbb_api.py")], cwd=str(demo),
                         stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
        time.sleep(2)
    print("FAKE_BBB_OK" if port_open(8765) else "FAKE_BBB_DOWN", flush=True)

    step("odoo_start")
    if not port_open(8069):
        log = open("/tmp/odoo.log", "ab")
        subprocess.Popen([str(VENV_PY), str(ODOO / "odoo-bin"), "-c", str(ROOT / "odoo.conf"),
                          "-d", "cleanbite_demo"], cwd=str(ROOT),
                         stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    for _ in range(60):
        try:
            with urllib.request.urlopen("http://127.0.0.1:8069/web/login", timeout=3) as resp:
                if resp.status in (200, 302, 303):
                    print("RESULT ODOO_UP http://127.0.0.1:8069/web/login admin/admin", flush=True)
                    return 0
        except Exception:
            pass
        time.sleep(2)
    print("RESULT ODOO_DOWN")
    tail("/tmp/odoo.log")
    return 4


if __name__ == "__main__":
    sys.exit(main())
