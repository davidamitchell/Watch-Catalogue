"""Compare data/*.csv with the text the workbook displays, read from its .ods export.

Shares no code or library with convert.py: it parses the ODS XML itself.

  python3 tools/compare.py export.ods data
"""

import csv
import pathlib
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

NS = {
    "table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
    "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
}


def q(ns, name):
    return f"{{{NS[ns]}}}{name}"


TABS = [
    "Movements",
    "Parts",
    "Compatibility",
    "Case_Parts",
    "Sources",
    "Facts",
    "Makers",
    "History",
    "Used_In",
    "Prices",
    "Listings",
    "Reputation",
    "Vintage_Signals",
    "Conflicts",
    "Relations",
    "Aliases",
]
MOVEMENT_IDENTITY = [
    "movement_id",
    "family",
    "record_level",
    "manufacturer",
    "calibre",
    "notes",
    "calibre_group",
    "legacy_id",
]
# Everything left out, and why. A tab or Movements column not named here or above is reported as a difference.
LEFT_OUT_TABS = {
    "README": "documentation",
    ".rules": "rules",
    "Sharing": "rules",
    "Backlog": "moves at cutover",
    "Lookup": "formulas for looking things up, stays in the workbook",
    "CHANGELOG": "stays in the workbook",
    "ADR": "rewritten as decision records",
}
DERIVED = [
    "factory",
    "diameter_mm",
    "height_mm",
    "jewels",
    "beat_vph",
    "winding",
    "hand_wind",
    "hacking",
    "date",
    "power_reserve_h",
    "lift_angle_deg",
    "genuine_status",
    "clone_of_or_base",
    "year_from",
    "year_to",
    "country",
    "construction",
    "barrels",
    "escapement",
    "balance",
    "hairspring",
    "shock_protection",
    "skeleton",
    "rate_accuracy",
    "day",
    "date_position",
    "gmt",
    "chronograph",
    "diameter_basis",
    "crown_position",
    "stem_type",
    "stem_height_mm",
    "dial_feet",
    "hand_hole_sizes",
    "subdial_positions",
    "case_compatibility",
    "maker_marking",
    "authentication_notes",
]
LEFT_OUT_COLUMNS = {
    ("Facts", "rank"): "formula worked out from confidence",
    **{
        ("Movements", c): "formula worked out from Facts, rebuilt by python -m src.main build"
        for c in DERIVED
    },
    ("Movements", "held_by_owner"): "not moved, and empty",
}
PRIVATE_LINK = re.compile(
    r"claude\.ai|drive\.google|docs\.google|chatgpt\.com|gemini\.google|grok\.com", re.I
)
# The chosen differences: (tab, value of the first column, column) -> what the CSV must hold instead.
CHOSEN = {
    ("Sources", s, "url_or_location"): "private, first load"
    for s in ("SET-C", "CHAT-NZ", "CHAT-ST", "GEM-LOG", "SET-A")
}
CHOSEN |= {
    ("Sources", "GEM-LOG", "source_name"): (
        "Seiko DB notes and DISCOVERY_LOG (lift angle, 6139A base)"
    ),
    ("Conflicts", "SEI-6119A", "value_b"): "PDFs for several calibres not inspected",
    ("Relations", "SEI-6139A", "note"): "6139A service manual, reported second-hand",
}
CHOSEN |= {
    ("Sources", "GEM-CAL", "source_name"): "Calibre list from the first load",
    ("Sources", "GEM-CAL", "url_or_location"): "private, first load",
    ("Sources", "GEM-PARTS", "source_name"): "Parts list from the first load",
    ("Sources", "GEM-PARTS", "url_or_location"): "private, first load",
    (
        "Sources",
        "SRC-001",
        "notes",
    ): "Covers several documents. New rows cite SRC-038 to SRC-044 instead. Kept because the 49 initial fits cite it. Saved copies exist for the 6106A and part of the 1978 casing list, not for the 6119A.",
}


def inline(node):
    """The displayed text inside one paragraph, including repeated spaces, tabs and breaks."""
    out = node.text or ""
    for child in node:
        if child.tag == q("text", "s"):
            out += " " * int(child.get(q("text", "c"), "1"))
        elif child.tag == q("text", "tab"):
            out += "\t"
        elif child.tag == q("text", "line-break"):
            out += "\n"
        else:
            out += inline(child)
        out += child.tail or ""
    return out


def sheets(path):
    root = ET.fromstring(zipfile.ZipFile(path).read("content.xml"))
    result = {}
    for table in root.iter(q("table", "table")):
        rows = []
        for row in table.iter(q("table", "table-row")):
            cells = []
            for cell in row:
                if cell.tag not in (q("table", "table-cell"), q("table", "covered-table-cell")):
                    continue
                value = "\n".join(inline(p) for p in cell.findall("text:p", NS))
                repeat = int(cell.get(q("table", "number-columns-repeated"), "1"))
                cells += [value] * (repeat if value else min(repeat, 200))
            repeat = int(row.get(q("table", "number-rows-repeated"), "1"))
            if any(cells):
                rows += [cells] * repeat
        result[table.get(q("table", "name"))] = rows
    return result


def main(source, data):
    book = sheets(source)
    differences, chosen, cells_checked = [], [], 0
    extra = sorted(
        {p.name for p in pathlib.Path(data).glob("*")}
        - {".gitkeep"}
        - {f"{t.lower()}.csv" for t in TABS}
    )
    differences += [f"unexpected file in data/: {n}" for n in extra]
    differences += [
        f"tab {t!r} is neither converted nor named as left out"
        for t in book
        if t not in TABS and t not in LEFT_OUT_TABS
    ]
    for path in sorted(pathlib.Path(data).glob("*.csv")):
        for n, line in enumerate(path.read_text(encoding="utf-8").split("\n"), start=1):
            if PRIVATE_LINK.search(line):
                differences.append(f"private link in {path.name} line {n}")
    for tab in TABS:
        header, *rows = book[tab]
        unnamed = sum(
            1 for r in rows for i, v in enumerate(r) if v and not (i < len(header) and header[i])
        )
        if unnamed:
            differences.append(f"{tab}: {unnamed} values under no column name")
        if tab == "Movements":
            columns = MOVEMENT_IDENTITY
            differences += [
                f"Movements column {h!r} is neither converted nor named as left out"
                for h in header
                if h and h not in columns and (tab, h) not in LEFT_OUT_COLUMNS
            ]
            if any(
                r[header.index("held_by_owner")] not in ("", "unknown")
                for r in rows
                if len(r) > header.index("held_by_owner")
            ):
                differences.append("Movements held_by_owner holds values")
        else:
            columns = [h for h in header if h and not (tab == "Facts" and h == "rank")]
        where = [header.index(c) for c in columns]
        want = [[r[i] if i < len(r) else "" for i in where] for r in rows]
        want = [r for r in want if any(r)]
        with open(pathlib.Path(data) / f"{tab.lower()}.csv", encoding="utf-8", newline="") as fh:
            got_header, *got = list(csv.reader(fh))
        if got_header != columns:
            differences.append(f"{tab}: columns {got_header} != {columns}")
            continue
        if len(got) != len(want):
            differences.append(f"{tab}: {len(want)} rows in the workbook, {len(got)} in the CSV")
        # format sorts the CSV, so rows are paired by content, not position.
        want.sort(
            key=lambda r: [CHOSEN.get((tab, r[0], c), v) for c, v in zip(columns, r, strict=False)]
        )
        got.sort()
        for n, (w, g) in enumerate(zip(want, got, strict=False), start=2):
            if len(g) != len(columns):
                differences.append(f"{tab} sorted row {n}: {len(g)} cells")
                continue
            for column, a, b in zip(columns, w, g, strict=False):
                cells_checked += 1
                expected = CHOSEN.get((tab, w[0], column), a)
                if b != expected:
                    differences.append(f"{tab} sorted row {n} {column}: workbook {a!r}, CSV {b!r}")
                elif a != b:
                    chosen.append(f"{tab} {w[0]} {column}: {b!r}")
        print(f"{tab}: {len(want)} rows, {len(columns)} columns")
    print(f"\n{cells_checked} cells compared")
    print("Tabs left out:", *[f"{t}: {why}" for t, why in LEFT_OUT_TABS.items()], sep="\n  ")
    print("Columns left out:")
    for why in dict.fromkeys(LEFT_OUT_COLUMNS.values()):
        print(
            f"  {why}: "
            + ", ".join(f"{t}.{c}" for (t, c), w in LEFT_OUT_COLUMNS.items() if w == why)
        )
    print(
        f"Chosen differences ({len(chosen)}), to keep private places and working notes out:",
        *chosen,
        sep="\n  ",
    )
    print(f"Other differences ({len(differences)}):", *differences[:50], sep="\n  ")
    return 1 if differences or len(chosen) != len(CHOSEN) else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
