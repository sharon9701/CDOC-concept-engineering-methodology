#!/usr/bin/env python3
"""Validate a CDOC skill package without changing any files."""
import csv
import re
import sys
from pathlib import Path


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    skill = root / "SKILL.md"
    errors = []
    if not skill.is_file():
        errors.append("missing SKILL.md")
    else:
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append("SKILL.md frontmatter must start with ---")
        else:
            front = text.split("---\n", 2)[1]
            keys = [line.split(":", 1)[0].strip() for line in front.splitlines() if ":" in line]
            if set(keys) != {"name", "description"}:
                errors.append(f"frontmatter keys must be name and description, got {keys}")
            m = re.search(r"^name:\s*([^\n]+)$", front, re.M)
            if not m or not re.fullmatch(r"[a-z0-9-]+", m.group(1).strip()):
                errors.append("name must use lowercase letters, digits, and hyphens")
            if not re.search(r"^description:\s*.+$", front, re.M):
                errors.append("description is missing")

        for ref in re.findall(r"\[[^]]+\]\((references/[^)]+|assets/[^)]+)\)", text):
            if not (root / ref).is_file():
                errors.append(f"missing linked resource: {ref}")

    for path in sorted((root / "assets").rglob("*.csv")):
        with path.open(newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.reader(fh))
        if not rows:
            errors.append(f"empty CSV: {path.relative_to(root)}")
            continue
        width = len(rows[0])
        if any(len(row) != width for row in rows[1:]):
            errors.append(f"inconsistent CSV columns: {path.relative_to(root)}")

    if errors:
        print("FAIL")
        print("\n".join(f"- {e}" for e in errors))
        return 1
    print(f"PASS: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
