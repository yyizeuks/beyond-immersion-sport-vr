"""Verify the archived files and descriptive counts using only the Python standard library."""
from pathlib import Path
from collections import Counter
import csv
import hashlib

root = Path(__file__).resolve().parent
for line in (root / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
    digest, name = line.split("  ", 1)
    value = hashlib.sha256((root / name).read_bytes()).hexdigest()
    if value != digest:
        raise ValueError(f"File integrity check failed for {name}")
with (root / "analysis_records.csv").open(encoding="utf-8", newline="") as source:
    records = list(csv.DictReader(source))
if len(records) != 2647 or len({r["record_id"] for r in records}) != 2647:
    raise ValueError("Unexpected number of records or identifiers")
if Counter(r["tier"] for r in records) != {"core": 1073, "extended": 1574}:
    raise ValueError("Unexpected tier counts")
if {int(r["topic"]) for r in records} != set(range(1, 13)):
    raise ValueError("Unexpected topic labels")
abstracts = [r for r in records if r["text_basis"].startswith("title_and_abstract")]
if len(abstracts) != 2297:
    raise ValueError("Unexpected abstract denominator")
for field, expected in [("derived_experience", 960), ("derived_task_evaluation", 456),
                        ("derived_both", 199), ("ind_transfer", 111)]:
    count = sum(int(r[field]) for r in abstracts)
    if count != expected:
        raise ValueError(f"Unexpected {field} count")
    print(f"{field}: {count}/{len(abstracts)} ({count/len(abstracts):.1%})")
both = sum(int(r["derived_experience"]) * int(r["ind_transfer"]) for r in abstracts)
if both != 35:
    raise ValueError("Unexpected overlap of experience and transfer")
print(f"Experience and transfer: {both}/{len(abstracts)} ({both/len(abstracts):.1%})")
print("Verified 2,647 records, 12 topics, both tiers and all three SHA-256 digests.")
