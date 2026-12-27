"""Check the public profile locally with only the Python standard library."""
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
data = json.loads((root / "docs/identity-data.json").read_text(encoding="utf8"))
assert len(data["trajectory_xy"]) == 129
ET.parse(root / "assets/begovic.svg")
for suffix in ["", ".tr"]:
    home = root / f"README{suffix}.md"
    demo = root / f"docs/orbit{suffix}.md"
    assert home.read_text(encoding="utf8").startswith("![Begovic")
    content = demo.read_text(encoding="utf8")
    assert content.count("<details>") == content.count("</details>") == 3
    for distance, speed in [(120, 40), (60, 40), (60, 30)]:
        margin = f"{20 + .2054 * distance - speed:.3f}"
        assert margin in content.replace(",", ".")
for page in [*root.glob("README*.md"), *root.glob("docs/*.md")]:
    for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf8")):
        if not link.startswith(("http:", "https:", "#", "mailto:")):
            assert (page.parent / link.split("#")[0]).exists(), (page, link)
print("Profile banner, both languages, six examples and local links passed.")
