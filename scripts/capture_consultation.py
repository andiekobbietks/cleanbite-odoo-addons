from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "https://cleanbite-odoo19-demo-7rxgqq694442rvxp-8069.app.github.dev"
OUT = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons\docs\images\cleanbite-consultation-flow")
OUT.mkdir(parents=True, exist_ok=True)

def shot(page, name):
    page.screenshot(path=str(OUT / name))
    print("ok", name, flush=True)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe", headless=True)
    ctx = b.new_context(viewport={"width": 1400, "height": 900})
    page = ctx.new_page()
    page.goto(BASE + "/web/login", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(3000)
    try:
        page.get_by_role("button", name="Continue", exact=True).click(timeout=4000)
        page.wait_for_timeout(3000)
        page.goto(BASE + "/web/login", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(2000)
        print("interstitial clicked", flush=True)
    except Exception:
        print("no interstitial", flush=True)
    page.fill("#login", "admin")
    page.fill("#password", "admin")
    page.click("button[type=submit]")
    page.wait_for_timeout(5000)
    print("after login:", page.url, page.title(), flush=True)
    shot(page, "01-home.png")

    # Try direct form URL for demo appointment id 1.
    page.goto(BASE + "/web#id=1&model=calendar.event&view_type=form", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(5000)
    print("hash form:", page.url, page.title(), flush=True)
    shot(page, "02-form-hash.png")

    has_event = page.get_by_text("Initial dietitian consultation").count() > 0
    print("has_event_on_form:", has_event, flush=True)
    if not has_event:
        # UI path: apps menu -> Calendar, search, open event.
        try:
            page.click(".o_navbar_apps_menu button", timeout=5000)
            page.wait_for_timeout(1500)
            page.get_by_role("link", name="Calendar").first.click(timeout=5000)
            page.wait_for_timeout(4000)
        except Exception:
            print("calendar click fallback", flush=True)
            page.goto(BASE + "/odoo/calendar", wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(4000)
        print("calendar:", page.url, page.title(), flush=True)
        shot(page, "03-calendar.png")
        try:
            page.locator(".o_searchview_input").first.fill("Initial dietitian consultation", timeout=6000)
            page.keyboard.press("Enter")
            page.wait_for_timeout(3000)
        except Exception:
            print("search failed", flush=True)
        shot(page, "04-search.png")
        try:
            page.get_by_text("Initial dietitian consultation (synthetic)").first.click(timeout=6000)
            page.wait_for_timeout(4000)
        except Exception:
            print("event click failed", flush=True)
        shot(page, "05-form-ui.png")

    # Scroll form to CleanBite group.
    page.mouse.wheel(0, 700)
    page.wait_for_timeout(1000)
    shot(page, "06-form-scrolled.png")
    page.mouse.wheel(0, -700)
    page.wait_for_timeout(800)

    # Open wizard.
    try:
        page.get_by_role("button", name="Create BBB Meeting").first.click(timeout=8000)
        page.wait_for_timeout(2500)
        print("wizard opened", flush=True)
    except Exception:
        print("wizard open failed", flush=True)
    shot(page, "07-wizard.png")

    # Create meeting.
    try:
        page.get_by_role("button", name="Create Meeting", exact=True).click(timeout=8000)
        page.wait_for_timeout(5000)
        print("meeting create clicked", flush=True)
    except Exception:
        print("meeting create failed", flush=True)
    shot(page, "08-after-create.png")
    page.mouse.wheel(0, 700)
    page.wait_for_timeout(1000)
    shot(page, "09-after-create-scrolled.png")
    page.mouse.wheel(0, -700)
    page.wait_for_timeout(800)

    # Follow-up note + Mark Completed.
    try:
        loc = page.locator("xpath=//*[contains(text(), 'Follow-up note')]//following::textarea[1]")
        loc.fill("Synthetic demo follow-up: discussed goals, agreed simple meal routine and follow-up plan.", timeout=6000)
        print("followup filled", flush=True)
    except Exception:
        print("followup fill failed", flush=True)
    try:
        page.get_by_role("button", name="Mark Completed").first.click(timeout=8000)
        page.wait_for_timeout(3000)
        print("mark completed clicked", flush=True)
    except Exception:
        print("mark completed failed", flush=True)
    shot(page, "10-completed.png")
    b.close()
print("done consultation", flush=True)
