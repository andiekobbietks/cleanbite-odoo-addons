import pathlib, re

base = pathlib.Path(r"C:\Users\Admin\AppData\Local\Temp\opencode\cleanbite-odoo-addons")
readme = (base / "README.md").read_text(encoding="utf-8")
refs = re.findall(r"!\[[^\]]*\]\((docs/[^)]+)\)", readme)
missing = [r for r in refs if not (base / r).exists()]
print("README_IMAGE_REFS", len(refs))
print("MISSING", missing if missing else "none")
