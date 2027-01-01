"""Compare every claim cell of the built table with what the workbook displays.

python3 tools/compare_movements.py export.ods build/movements.csv
"""

import csv
import sys

from compare import sheets

header, *rows = sheets(sys.argv[1])["Movements"]
workbook = {r[0]: dict(zip(header, r + [""] * len(header), strict=False)) for r in rows}
with open(sys.argv[2], encoding="utf-8", newline="") as fh:
    built = {r["movement_id"]: r for r in csv.DictReader(fh)}
differences = [f"only on one side: {m}" for m in sorted(set(workbook) ^ set(built))]
columns = next(iter(built.values())).keys()
differences += [
    f"column not built: {c}" for c in header if c and c not in columns and c != "held_by_owner"
]
cells = 0
for movement in sorted(set(workbook) & set(built)):
    for column in columns:
        cells += 1
        if built[movement][column] != workbook[movement].get(column):
            differences.append(
                f"{movement} {column}: workbook {workbook[movement].get(column)!r}, built {built[movement][column]!r}"
            )
conflicts = sum(v == "CONFLICT" for r in built.values() for v in r.values())
print(
    f"{len(built)} movements, {len(columns)} columns, {cells} cells compared, {conflicts} CONFLICT"
)
print("held_by_owner is not built: not moved")
print(f"Differences ({len(differences)}):", *differences[:60], sep="\n  ")
sys.exit(1 if differences else 0)
