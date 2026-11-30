# SPDX-License-Identifier: Apache-2.0
"""Writes adr/README.md from the ADR files in this folder.

Usage: python adr/make-index.py
"""
import pathlib
import re

here = pathlib.Path(__file__).parent
records = []
for path in sorted(here.glob("[0-9][0-9][0-9][0-9]-*.md")):
    text = path.read_text(encoding="utf-8")
    title = re.search(r"^# ADR-\d{4}: (.+)$", text, re.M).group(1)

    def field(name, default=""):
        match = re.search(rf"^- {name}: (.+)$", text, re.M)
        return match.group(1) if match else default

    records.append({
        "number": path.name[:4], "title": title, "file": path.name,
        "status": field("Status"), "applies": field("Applies to"),
    })


def table(status):
    rows = ["| ADR | Title | Applies to |", "|---|---|---|"]
    rows += [f"| {r['number']} | [{r['title']}]({r['file']}) | {r['applies']} |"
             for r in records if r["status"] == status]
    return rows


unknown = [r["file"] for r in records if r["status"] not in ("accepted", "proposed")]
assert not unknown, unknown

lines = [
    "# Decisions",
    "",
    "Every decision about Tidystudy is one record in this folder.",
    "",
    "- **Accepted**: the design follows it.",
    "- **Proposed**: a recommendation that waits for a decision. It lists the options and what is needed first. The design does not rely on it until it is accepted.",
    "",
    "An accepted record has four parts: context, decision, consequences, alternatives. Some accepted records list the options instead of the alternatives. A proposed record has options, a proposed decision, and what must be known before deciding.",
    "",
    "Questions that have no record yet are in [Open points](open-points.md).",
    "",
    "## Accepted",
    "",
    *table("accepted"),
    "",
    "## Proposed",
    "",
    *table("proposed"),
    "",
    "## Add or change a record",
    "",
    "1. Take the next number after the highest one. Name the file `NNNN-short-title.md`. Numbers are not reused, so a missing number is a record that was removed. Records 0024, 0025 and 0027 were removed because they were outside the design.",
    "2. Copy the header lines of an existing record: status, date, what it applies to.",
    "3. Run `python adr/make-index.py`. This file is generated. CI checks that it is up to date.",
]
(here / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print(len(records), "records")
