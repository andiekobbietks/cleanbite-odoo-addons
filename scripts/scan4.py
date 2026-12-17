import pathlib
base = pathlib.Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons")
for p in ["README.md", ".github/workflows/docs-check.yml", "docs/cleanbite-bbb-ui-workflows-branded.md"]:
    t = (base / p).read_text(encoding="utf-8")
    hits = [i+1 for i, l in enumerate(t.splitlines()) if "\u2014" in l or "\u2013" in l]
    print(("HIT" if hits else "OK"), p)
