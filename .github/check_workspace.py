"""Validate Claude settings and local links in workspace navigation documents."""
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parents[1]
for name in ("settings.json", "settings.local.json.example"):
    json.loads((root / ".claude" / name).read_text(encoding="utf-8"))

errors = []
for page in [root / "README.md", root / "CONTRIBUTING.md", *root.glob("*/[Rr][Ee][Aa][Dd][Mm][Ee].md")]:
    for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
        url = urlsplit(link)
        if url.scheme or url.netloc or not url.path:
            continue
        if not (page.parent / unquote(url.path)).exists():
            errors.append(f"{page.relative_to(root)} links to missing {link}")
if errors:
    raise SystemExit("\n".join(errors))
print("Settings JSON and local navigation links passed.")
