"""The dataset's own check: the CSV header equals schema.json's columns in order, every row has every column, the JSON
holds the same rows, each issue row has its issues/<YYYY-MM>.json under CDLA-Permissive-2.0, and the licence files exist."""
import csv
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
errors = []
schema = [c["name"] for c in json.loads((root / "schema.json").read_text())["columns"]]
with open(root / "agent-security-monthly.csv", newline="") as handle:
    reader = csv.reader(handle)
    header = next(reader)
    rows = list(reader)
if header != schema:
    errors.append("the CSV header differs from schema.json")
for number, row in enumerate(rows, 2):
    if len(row) != len(header):
        errors.append(f"CSV line {number} has {len(row)} fields, not {len(header)}")
table = json.loads((root / "agent-security-monthly.json").read_text())
if [r["issue"] for r in table["rows"]] != [r[0] for r in rows] or table.get("licence") != "CDLA-Permissive-2.0":
    errors.append("the JSON rows or licence differ from the CSV")
for row in rows:
    issue = root / "issues" / f"{row[0]}.json"
    if not issue.is_file() or json.loads(issue.read_text()).get("about", {}).get("licence") != "CDLA-Permissive-2.0":
        errors.append(f"issues/{row[0]}.json is missing or not under CDLA-Permissive-2.0")
for name in ("LICENSE", "CITATION.cff", ".zenodo.json", "README.md"):
    if not (root / name).is_file():
        errors.append(f"{name} is missing")
for error in errors:
    print(error)
print("check:ok" if not errors else f"check:failed:{len(errors)}")
sys.exit(1 if errors else 0)
