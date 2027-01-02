"""Convert the 16 data tabs of the workbook (.xlsx export) to data/*.csv. One-off migration tool.

python3 tools/convert.py export.xlsx data
"""

import csv
import datetime
import pathlib
import sys

import openpyxl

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
# Movements keeps identity only: every other column is worked out from Facts. Facts.rank follows from confidence.
MOVEMENTS = [
    "movement_id",
    "family",
    "record_level",
    "manufacturer",
    "calibre",
    "notes",
    "calibre_group",
    "legacy_id",
]
# Their location is a private chat, sheet or project.
PRIVATE_SOURCES = {"SET-A", "SET-C", "CHAT-NZ", "CHAT-ST", "GEM-LOG"}
REDACTED = "private, first load"
# Working notes in the workbook, reworded: (tab, first column, column) -> text.
REWORDED = {
    ("Sources", "GEM-LOG", "source_name"): (
        "Seiko DB notes and DISCOVERY_LOG (lift angle, 6139A base)"
    ),
    ("Conflicts", "SEI-6119A", "value_b"): "PDFs for several calibres not inspected; audit open",
    ("Relations", "SEI-6139A", "note"): "6139A service manual, reported second-hand",
}


def text(cell):
    v = cell.value
    if v is None:
        return ""
    if isinstance(v, str):
        return v
    if (
        isinstance(v, datetime.datetime)
        and cell.number_format == "yyyy-mm-dd"
        and v.time() == datetime.time()
    ):
        return v.strftime("%Y-%m-%d")
    if (
        isinstance(v, (int, float))
        and not isinstance(v, bool)
        and cell.number_format in ("General", "@")
    ):
        return str(int(v)) if float(v).is_integer() else repr(float(v))
    raise ValueError(
        f"{cell.parent.title}!{cell.coordinate}: no rule for {v!r} with format {cell.number_format!r}"
    )


def main(source, out):
    book = openpyxl.load_workbook(source)
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    for tab in TABS:
        rows = list(book[tab].iter_rows())
        header = [c.value or "" for c in rows[0]]
        columns = (
            MOVEMENTS
            if tab == "Movements"
            else [h for h in header if h and not (tab == "Facts" and h == "rank")]
        )
        where = [header.index(c) for c in columns]
        stray = [
            c.coordinate
            for r in rows[1:]
            for c in r
            if c.value not in (None, "") and (c.column > len(header) or not header[c.column - 1])
        ]
        if stray:
            raise ValueError(f"{tab}: values under no column name: {stray[:5]}")
        with open(out / f"{tab.lower()}.csv", "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(columns)
            for r in rows[1:]:
                values = [text(r[i]) for i in where]
                if not any(values):
                    continue
                if tab == "Sources" and values[0] in PRIVATE_SOURCES:
                    values[columns.index("url_or_location")] = REDACTED
                values = [
                    REWORDED.get((tab, values[0], c), v)
                    for c, v in zip(columns, values, strict=True)
                ]
                w.writerow(values)


if __name__ == "__main__":
    main(*sys.argv[1:])
