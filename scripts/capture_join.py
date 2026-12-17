from pathlib import Path
from playwright.sync_api import sync_playwright

HOST = "https://cleanbite-odoo19-demo-7rxgqq694442rvxp-8765.app.github.dev"
OUT = Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons\docs\images\cleanbite-consultation-flow")
OUT.mkdir(parents=True, exist_ok=True)

MEETING = "cleanbite-1-1797494805"
ATT_PATH = "/bigbluebutton/api/join?meetingID=" + MEETING + "&fullName=Jordan+Mensah&password=cb-attend-4291&role=attendee&checksum=1a69e77003133badf962b7c0d23e067069ef9b58"
MOD_PATH = "/bigbluebutton/api/join?meetingID=" + MEETING + "&fullName=Administrator&password=cb-mod-8830&role=moderator&checksum=1d328f21184f60878da8d128959112e422ed48a3"
CREATE_PATH = "/bigbluebutton/api/create?name=Initial%20dietitian%20consultation%20(synthetic)&meetingID=" + MEETING + "&attendeePW=cb-attend-4291&moderatorPW=cb-mod-8830&checksum=fake-demo-checksum"

def shot(page, name):
    page.screenshot(path=str(OUT / name))
    print("ok", name, page.title(), flush=True)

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

    page.goto(HOST + "/", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(3000)
    shot(page, "11-demo-root.png")

    page.goto(HOST + ATT_PATH, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(2500)
    if "Fake BBB room joined" not in page.content():
        print("attendee join not recognized, recreating meeting", flush=True)
        page.goto(HOST + CREATE_PATH, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(1500)
        page.goto(HOST + ATT_PATH, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(2500)
    print("attendee joined marker:", "Fake BBB room joined" in page.content(), flush=True)
    shot(page, "12-attendee-join.png")

    page.goto(HOST + MOD_PATH, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(2500)
    print("moderator joined marker:", "Fake BBB room joined" in page.content(), flush=True)
    shot(page, "13-moderator-join.png")
    b.close()
print("done join", flush=True)
