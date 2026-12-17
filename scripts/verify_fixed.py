from pathlib import Path
from playwright.sync_api import sync_playwright

ARCH = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons\docs\sources\external-links")
pages = [
    "04-docs-bigbluebutton-org-4-0-administration-install-9529b9db.html",
    "16-moodle-org-mod-forum-discuss-php-d352068-345f00bf.html",
]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe", headless=True)
    ctx = b.new_context(viewport={"width": 1400, "height": 900})
    page = ctx.new_page()
    for name in pages:
        page.goto((ARCH / name).as_uri(), wait_until="load", timeout=60000)
        page.wait_for_timeout(2500)
        out = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode") / ("offline-fixed-" + name[:2] + ".png")
        page.screenshot(path=str(out))
        print("ok", name[:2], page.title(), flush=True)
    b.close()
print("done verify fixed", flush=True)
