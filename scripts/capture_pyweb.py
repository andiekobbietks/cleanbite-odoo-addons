from pathlib import Path
from playwright.sync_api import sync_playwright

HOST = "https://cleanbite-odoo19-demo-7rxgqq694442rvxp-8080.app.github.dev"
REPLAY = HOST + "/archive/20261217000000/https://docs.bigbluebutton.org/administration/install/"
OUT = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons\docs\images\cleanbite-consultation-flow\17-pyweb-replay-bbb4.png")

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe", headless=True)
    ctx = b.new_context(viewport={"width": 1400, "height": 900})
    page = ctx.new_page()
    page.goto(HOST + "/", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(3000)
    try:
        page.get_by_role("button", name="Continue", exact=True).click(timeout=4000)
        page.wait_for_timeout(3000)
        print("interstitial clicked", flush=True)
    except Exception:
        print("no interstitial", flush=True)
    page.goto(REPLAY, wait_until="domcontentloaded", timeout=90000)
    page.wait_for_timeout(6000)
    print("replay url:", page.url, flush=True)
    print("replay title:", page.title(), flush=True)
    print("has install text:", "Install BigBlueButton" in page.content(), flush=True)
    page.screenshot(path=str(OUT))
    print("saved", OUT, flush=True)
    b.close()
print("done pyweb capture", flush=True)
