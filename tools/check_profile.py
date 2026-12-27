"""Check the public profile locally with only the Python standard library."""
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

from orbit_examples import check_examples

root = Path(__file__).resolve().parents[1]
data = json.loads((root / "docs/identity-data.json").read_text(encoding="utf8"))
assert len(data["trajectory_xy"]) == 129
ET.parse(root / "assets/begovic.svg")
for suffix in ["", ".tr"]:
    home = root / f"README{suffix}.md"
    demo = root / f"docs/orbit{suffix}.md"
    assert home.read_text(encoding="utf8").startswith("![Begovic")
    content = demo.read_text(encoding="utf8")
    check_examples(content, turkish=bool(suffix))
for page in [*root.glob("README*.md"), *root.glob("docs/*.md")]:
    for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf8")):
        if not link.startswith(("http:", "https:", "#", "mailto:")):
            assert (page.parent / link.split("#")[0]).exists(), (page, link)
directory = (root / "docs/projects.md").read_text(encoding="utf8")
badges = set()
for row in directory.splitlines():
    if "/badge.svg?" not in row:
        continue
    repo = row.split("](", 1)[1].split(")", 1)[0]
    workflow = f"{repo}/actions/workflows/tests.yml"
    assert f"]({workflow}/badge.svg?branch=main)]({workflow}?query=branch%3Amain)" in row, repo
    assert repo not in badges, repo
    badges.add(repo)
for page in root.glob("README*.md"):
    assert f"[{len(badges)} test " in page.read_text(encoding="utf8") or (
        f"[Live status of {len(badges)} test " in page.read_text(encoding="utf8")
    ), page
print(f"Verified {len(badges)} workflow badge destinations against project rows.")
print("Profile banner, both languages, six examples and local links passed.")
