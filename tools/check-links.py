# SPDX-License-Identifier: Apache-2.0
"""Checks that every relative link in the Markdown files points to a file that exists.

Usage: python tools/check-links.py
"""
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
broken = []
for page in sorted(root.rglob("*.md")):
    text = page.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            continue
        path = (page.parent / target.split("#")[0]).resolve()
        if not path.exists():
            broken.append(f"{page.relative_to(root).as_posix()}: {target}")

for line in broken:
    print("broken link:", line)
print(len(broken), "broken links")
sys.exit(1 if broken else 0)
