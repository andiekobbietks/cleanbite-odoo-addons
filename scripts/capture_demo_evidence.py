import argparse
import json
import os
from pathlib import Path

from playwright.sync_api import sync_playwright


def main():
    parser = argparse.ArgumentParser(description="Capture CleanBite demo evidence (before/after screenshots).")
    parser.add_argument("--base-url", required=True, help="Base URL of Odoo demo, e.g. https://...-8069.app.github.dev")
    parser.add_argument("--prefix", default="before", choices=["before", "after"], help="Screenshot prefix")
    parser.add_argument("--out", default="artifacts/capture", help="Output directory")
    parser.add_argument("--login", default=os.environ.get("ODOO_LOGIN", "admin"))
    parser.add_argument("--password", default=os.environ.get("ODOO_PASSWORD", "admin"))
    parser.add_argument("--synthetic-dataset-id", default="synthetic-demo-v1")
    args = parser.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    base = args.base_url.rstrip("/")

    meta = {
        "prefix": args.prefix,
        "base_url": base,
        "synthetic_dataset_id": args.synthetic_dataset_id,
        "notes": "Synthetic demo data only. No real patient data.",
    }

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()
        page.goto(base + "/web/login", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(3000)
        try:
            page.get_by_role("button", name="Continue", exact=True).click(timeout=4000)
            page.wait_for_timeout(2000)
            page.goto(base + "/web/login", wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(2000)
        except Exception:
            pass

        page.fill("#login", args.login)
        page.fill("#password", args.password)
        page.click("button[type=submit]")
        page.wait_for_timeout(5000)
        page.screenshot(path=str(out / f"{args.prefix}-01-home.png"), full_page=False)

        # Apps page (generic evidence view)
        page.goto(base + "/odoo/apps", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(4000)
        page.screenshot(path=str(out / f"{args.prefix}-02-apps.png"), full_page=True)

        # Scroll captures
        for i in range(3, 6):
            page.screenshot(path=str(out / f"{args.prefix}-{i:02d}.png"))
            page.mouse.wheel(0, 850)
            page.wait_for_timeout(800)

        meta["final_url"] = page.url
        meta["title"] = page.title()
        browser.close()

    (out / f"{args.prefix}-meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(json.dumps(meta, indent=2))


if __name__ == "__main__":
    main()
