import hashlib
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from playwright.sync_api import sync_playwright

# Public Blindside test server secret (published in official Greenlight install script).
# Testing only. Never print this value.
import os
SECRET = os.environ["BBB_DEMO_SECRET"]
BASE = "https://test-install.blindsidenetworks.com/bigbluebutton/api"
OUT = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons\docs\images\cleanbite-consultation-flow")
OUT.mkdir(parents=True, exist_ok=True)

meeting_id = "cleanbite-demo-real-" + str(int(time.time()))


def signed_url(call, params):
    qs = urllib.parse.urlencode(params)
    checksum = hashlib.sha1((call + qs + SECRET).encode()).hexdigest()
    return BASE + "/" + call + "?" + qs + "&checksum=" + checksum


def api_create():
    params = [
        ("name", "CleanBite consultation (synthetic demo)"),
        ("meetingID", meeting_id),
        ("attendeePW", "ap"),
        ("moderatorPW", "mp"),
        ("welcome", "CleanBite synthetic demo room"),
    ]
    url = signed_url("create", params)
    with urllib.request.urlopen(url, timeout=30) as resp:
        body = resp.read().decode("utf-8", errors="ignore")
    root = ET.fromstring(body)
    rc = root.findtext("returncode")
    msg = root.findtext("message") or ""
    print("CREATE returncode:", rc, "message:", msg[:120], flush=True)
    return rc == "SUCCESS"


def join_url(full_name, password):
    params = [
        ("meetingID", meeting_id),
        ("fullName", full_name),
        ("password", password),
    ]
    return signed_url("join", params)


def wait_room(page, label):
    # Wait for BBB client chrome (audio modal or main UI), screenshot stages.
    for i in range(12):
        page.wait_for_timeout(5000)
        content = ""
        try:
            content = page.content()
        except Exception:
            pass
        markers = ["Leave audio", "Listen only", "Join with mic", "Chat", "Users", "Shared Notes", "presentation"]
        found = [m for m in markers if m in content]
        print(label, "wait", i, "markers:", found, flush=True)
        if found:
            break
    page.screenshot(path=str(OUT / ("14-real-bbb-" + label + "-stage1.png")))
    print("ok stage1", label, flush=True)
    # Dismiss audio modal: Join audio (fake media devices in headless Chrome).
    try:
        page.get_by_role("button", name="Join audio", exact=True).click(timeout=5000)
        page.wait_for_timeout(6000)
        print(label, "clicked Join audio", flush=True)
    except Exception:
        try:
            page.get_by_role("button", name="Cancel", exact=True).click(timeout=3000)
            page.wait_for_timeout(3000)
            print(label, "clicked Cancel on audio modal", flush=True)
        except Exception:
            print(label, "no audio modal button", flush=True)
    page.screenshot(path=str(OUT / ("15-real-bbb-" + label + "-room.png")))
    print("ok room", label, flush=True)


if not api_create():
    print("RESULT CREATE_FAIL")
    raise SystemExit(1)

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=True,
        args=["--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"],
    )
    ctx_mod = browser.new_context(viewport={"width": 1400, "height": 900})
    page_mod = ctx_mod.new_page()
    page_mod.goto(join_url("Amina Okafor (dietitian)", "mp"), wait_until="domcontentloaded", timeout=90000)
    wait_room(page_mod, "moderator")

    ctx_att = browser.new_context(viewport={"width": 1400, "height": 900})
    page_att = ctx_att.new_page()
    page_att.goto(join_url("Jordan Mensah", "ap"), wait_until="domcontentloaded", timeout=90000)
    wait_room(page_att, "attendee")

    page_mod.screenshot(path=str(OUT / "16-real-bbb-moderator-final.png"))
    print("ok moderator final", flush=True)
    browser.close()
print("RESULT REAL_JOIN_DONE meeting:", meeting_id, flush=True)
