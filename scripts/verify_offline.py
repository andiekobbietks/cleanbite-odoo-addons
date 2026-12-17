from pathlib import Path
from playwright.sync_api import sync_playwright

ARCH = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons\docs\sources\external-links")
pages = [
    "15-moodle-com-news-moodle-certified-integration-bigbluebutton-now-require-ec7e610c.html",
    "02-doc-openeducat-org-18-0-applications-Bigbluebutton-bbb-configure-html-50492d80.html",
]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe", headless=True)
    ctx = b.new_context(viewport={"width": 1400, "height": 900})
    page = ctx.new_page()
    for name in pages:
        url = (ARCH / name).as_uri()
        page.goto(url, wait_until="load", timeout=60000)
        page.wait_for_timeout(2500)
        out = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode") / ("offline-" + name[:2] + ".png")
        page.screenshot(path=str(out))
        print("ok", name[:2], page.title(), flush=True)
    b.close()
print("done verify", flush=True)
