#!/usr/bin/env python3
"""Check that every quote in fable/<fund>.md appears word for word in profiles/<fund>.md.

Usage: check_quotes.py <repo> <fund-slug>
A quote is any blockquote line and any text inside straight double quotes.
"""
import re, sys
from pathlib import Path

repo, slug = Path(sys.argv[1]), sys.argv[2]
norm = lambda s: re.sub(r"\s+", " ", s).strip()

profile = (repo / "profiles" / f"{slug}.md").read_text()
checked = [norm(l[1:]) for l in profile.splitlines() if l.startswith(">")]
pool = " \n ".join(checked)

text = (repo / "fable" / f"{slug}.md").read_text()
quotes, bad = [], []
for line in text.splitlines():
    if line.startswith(">"):
        quotes.append(norm(line[1:]))
    else:
        quotes += [norm(q) for q in re.findall(r'"([^"]+)"', line)]
for q in quotes:
    if q not in pool:
        bad.append(q)

used = sum(1 for c in checked if any(q in c or c in q for q in quotes))
print(f"{slug}: {len(quotes)} quotes in file, {len(bad)} not found word for word")
print(f"checked quotes in profile: {len(checked)}, drawn on: {used}")
for b in bad:
    print("  NOT FOUND:", b[:160])
unused = [c for c in checked if not any(q in c or c in q for q in quotes)]
for u in unused:
    print("  unused:", u[:110])
# every [n] reference must have a link definition
refs = set(re.findall(r"\]\[(s\d+)\]", text))
defs = set(re.findall(r"^\[(s\d+)\]:", text, re.M))
print("refs without a link:", sorted(refs - defs) or "none")
sys.exit(1 if bad or refs - defs else 0)
