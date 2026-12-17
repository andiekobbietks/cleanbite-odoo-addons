import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

PREFIX = sys.argv[1] if len(sys.argv) > 1 else "before"
BASE = "https://cleanbite-odoo19-demo-7rxgqq694442rvxp-8069.app.github.dev"
OUT = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons\docs\images\odoo-enterprise-upgrade")
OUT.mkdir(parents=True, exist_ok=True)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe", headless=True)
    ctx = b.new_context(viewport={"width": 1400, "height": 900})
    page = ctx.new_page()
    page.goto(BASE + "/web/login", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(3000)
    # GitHub public-port warning interstitial: click Continue if shown.
    try:
        page.get_by_role("button", name="Continue", exact=True).click(timeout=4000)
        page.wait_for_timeout(3000)
        page.goto(BASE + "/web/login", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(2000)
        print("interstitial clicked")
    except Exception:
        print("no interstitial")
    page.fill("#login", "admin")
    page.fill("#password", "admin")
    page.click("button[type=submit]")
    page.wait_for_timeout(5000)
    print("after login:", page.url, page.title())
    # Open Apps via app switcher, fall back to direct URL.
    try:
        page.click(".o_navbar_apps_menu button", timeout=5000)
        page.wait_for_timeout(1500)
        page.get_by_role("link", name="Apps").first.click(timeout=5000)
    except Exception:
        print("apps click fallback")
        page.goto(BASE + "/odoo/apps", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(4000)
    print("apps page:", page.url, page.title())
    page.screenshot(path=str(OUT / (PREFIX + "-full.png")), full_page=True)
    print("ok full")
    for i in range(1, 5):
        page.screenshot(path=str(OUT / (PREFIX + "-%02d.png" % i)))
        print("ok", i)
        page.mouse.wheel(0, 850)
        page.wait_for_timeout(900)
    b.close()
print("done", PREFIX)
