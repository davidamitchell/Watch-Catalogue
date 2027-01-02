"""Format, check, build and look up the catalogue tables.

python -m src.main format|check|build [--data DIR] [--out DIR]
python -m src.main lookup MOVEMENT_ID | --part PART_NUMBER [--data DIR]
"""

import argparse
import csv
import io
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import yaml

CONFIG = Path(__file__).resolve().parent.parent / "config"
Row = dict[str, str]
Tables = dict[str, list[Row]]
NUMBER = re.compile(r"[+-]?\d+(\.\d+)?")
NO_CLAIM = {"", "unknown", "n/a", "na", "none", "tbc", "?"}
INITIAL_SOURCES = {"GEM-CAL", "GEM-LOG", "GEM-PARTS", "SET-A", "SET-C", "CHAT-NZ", "CHAT-ST"}
VOCABULARY_COLUMNS = (
    "confidence",
    "status",
    "fit_status",
    "source_type",
    "part_type",
    "record_level",
    "relation",
    "alias_type",
    "price_basis",
    "link_status",
    "state",
    "topic",
    "stock",
)


def load_yaml(name: str) -> dict[str, Any]:
    with open(CONFIG / name, encoding="utf-8") as fh:
        loaded: dict[str, Any] = yaml.safe_load(fh)
    return loaded


SCHEMA = load_yaml("schema.yaml")
VOCABULARY = load_yaml("vocabulary.yaml")
WORDS: dict[str, list[str]] = VOCABULARY["words"]
FIELDS: dict[str, str] = VOCABULARY["fields"]
WATCH_FIELDS: dict[str, str] = VOCABULARY["watch_fields"]
CLAIMS = {"facts": ("movement_id", FIELDS), "watch_facts": ("watch_id", WATCH_FIELDS)}


def read(path: Path) -> tuple[list[str], list[list[str]]]:
    with open(path, encoding="utf-8", newline="") as fh:
        rows = list(csv.reader(fh, strict=True))
    return (rows[0], rows[1:]) if rows else ([], [])


def formatted(table: str, header: list[str], rows: list[list[str]]) -> str:
    """One fixed row order (key, then the other columns) and one quoting style."""
    first = [header.index(c) for c in SCHEMA[table]["key"]]
    order = first + [i for i in range(len(header)) if i not in first]
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(sorted(rows, key=lambda r: [r[i] for i in order]))
    return out.getvalue()


def load(data: Path) -> tuple[Tables, list[str]]:
    tables: Tables = {}
    errors: list[str] = []
    for name, spec in SCHEMA.items():
        tables[name] = []
        path = data / f"{name}.csv"
        if not path.is_file():
            errors.append(f"{name}.csv: missing")
            continue
        try:
            header, rows = read(path)
        except (UnicodeDecodeError, csv.Error) as problem:
            errors.append(f"{name}.csv: cannot be read ({problem})")
            continue
        if header != spec["columns"]:
            errors.append(f"{name}.csv: columns are wrong or out of order")
            continue
        if any(len(r) != len(header) for r in rows):
            errors.append(f"{name}.csv: a row has the wrong number of cells")
            continue
        with open(path, encoding="utf-8", newline="") as fh:
            if fh.read() != formatted(name, header, rows):
                errors.append(f"{name}.csv: not in format order (run format)")
        tables[name] = [dict(zip(header, r, strict=True)) for r in rows]
    return tables, errors


def is_live(table: str, row: Row) -> bool:
    if table == "conflicts":
        return row["state"] == "open"
    return row.get("status", "active") == "active"


def check_keys(tables: Tables) -> list[str]:
    errors = []
    for name, spec in SCHEMA.items():
        seen: set[tuple[str, ...]] = set()
        for row in tables[name]:
            key = tuple(row[c] for c in spec["key"])
            if not all(key):
                errors.append(f"{name}: empty key column in {key}")
            if spec.get("one_row_per_key") or is_live(name, row):
                if key in seen:
                    errors.append(f"{name}: two rows with key {key}")
                seen.add(key)
    return errors


def check_words(tables: Tables) -> list[str]:
    errors = []
    for name, rows in tables.items():
        for row in rows:
            for column in VOCABULARY_COLUMNS:
                if column in row and row[column] not in WORDS[column]:
                    errors.append(f"{name}: {column} {row[column]!r} is not an allowed word")
            if row.get("status") == "disputed" and name not in ("compatibility", "case_parts"):
                errors.append(f"{name}: status 'disputed' is for fits only")
            if name in CLAIMS and row["field"] not in CLAIMS[name][1]:
                errors.append(f"{name}: field {row['field']!r} is not an allowed word")
    return errors


def check_references(tables: Tables) -> list[str]:
    errors = []
    sources = {r["source_id"] for r in tables["sources"]}
    movements = {r["movement_id"] for r in tables["movements"]}
    parts = {r["part_number"] for r in tables["parts"]}
    families = {r["family"] for r in tables["movements"] if r["family"]}
    watches = {r["watch_id"] for r in tables["watches"]}
    known = {"movement_id": movements, "part_number": parts}
    for name, rows in tables.items():
        for row in rows:
            if "source_id" in row and name != "sources":
                cited = row["source_id"].split(";") if name == "conflicts" else [row["source_id"]]
                errors += [
                    f"{name}: source_id {s!r} does not exist"
                    for s in (c.strip() for c in cited)
                    if s not in sources
                ]
            for column, ids in known.items():
                # A seller's part number is recorded as printed, and may have no row in parts.
                if name in ("movements", "parts") or (name, column) == (
                    "part_offers",
                    "part_number",
                ):
                    continue
                if column in row and row[column] not in ids:
                    errors.append(f"{name}: {column} {row[column]!r} does not exist")
            if name == "watch_facts":
                if row["watch_id"] not in watches:
                    errors.append(f"watch_facts: watch_id {row['watch_id']!r} does not exist")
                if row["field"] == "movement" and row["value"] not in movements:
                    errors.append(f"watch_facts: movement {row['value']!r} does not exist")
            if name == "history" and row["movement_id_or_family"] not in movements | families:
                errors.append(f"history: {row['movement_id_or_family']!r} is no movement or family")
            if name == "conflicts" and row["record_id"] not in movements | parts:
                errors.append(f"conflicts: record_id {row['record_id']!r} is no movement or part")
    return errors


def check_shapes(tables: Tables) -> list[str]:
    errors = []
    for name, rows in tables.items():
        for row in rows:
            if name == "movements" and not re.fullmatch(r"[A-Z]+-\S+", row["movement_id"]):
                errors.append(f"movements: movement_id {row['movement_id']!r} is malformed")
            if name == "watches" and not re.fullmatch(r"WT-\d{4}", row["watch_id"]):
                errors.append(f"watches: watch_id {row['watch_id']!r} is malformed")
            if name == "part_offers" and row["price"] and not NUMBER.fullmatch(row["price"]):
                errors.append(f"part_offers: price {row['price']!r} is not a number")
            if name == "parts" and re.search(r"[.\s]", row["part_number"]):
                errors.append(f"parts: part_number {row['part_number']!r} has a dot or a space")
            if name == "sources":
                if not (
                    re.fullmatch(r"SRC-\d{3,}", row["source_id"])
                    or row["source_id"] in INITIAL_SOURCES
                ):
                    errors.append(f"sources: source_id {row['source_id']!r} is malformed")
                if not row["url_or_location"].strip():
                    errors.append(f"sources: {row['source_id']} has no url_or_location")
            if "batch" in row and not re.fullmatch(r"L-\d{3,}", row["batch"]):
                errors.append(f"{name}: batch {row['batch']!r} is malformed")
    return errors


def fits_type(kind: str, value: str) -> bool:
    if kind == "number":
        ends = value.split(" to ")
        return (
            len(ends) <= 2
            and all(NUMBER.fullmatch(e) for e in ends)
            and float(ends[0]) <= float(ends[-1])
        )
    if kind == "yes_no":
        return value in ("yes", "no")
    if kind == "winding":
        return value in ("automatic", "manual")
    if kind == "clock":
        return value in {str(n) for n in range(1, 13)}
    if kind in ("year", "year_or_present"):
        return bool(re.fullmatch(r"\d{4}|\d{3}0s", value)) or (
            kind == "year_or_present" and value == "present"
        )
    return True


def check_claims(tables: Tables) -> list[str]:
    errors = []
    for table, (key, fields) in CLAIMS.items():
        for row in tables[table]:
            if row["status"] != "active":
                continue
            where = f"{table}: {row[key]} {row['field']}"
            if row["value"].strip().lower() in NO_CLAIM:
                errors.append(f"{where}: {row['value']!r} is no claim")
            elif row["field"] in fields and not fits_type(fields[row["field"]], row["value"]):
                errors.append(f"{where}: {row['value']!r} is not a {fields[row['field']]}")
    types = {r["source_id"]: r["source_type"] for r in tables["sources"]}
    for name, rows in tables.items():
        for row in rows:
            if (
                row.get("confidence") == "verified_oem"
                and types.get(row["source_id"], "factory_pdf") != "factory_pdf"
            ):
                errors.append(
                    f"{name}: verified_oem on {row['source_id']}, which is not a maker document"
                )
    return errors


def check_prices_and_listings(tables: Tables) -> list[str]:
    errors = []
    for row in tables["prices"]:
        ends = [row["nzd_low"], row["nzd_high"]]
        if any(e and not NUMBER.fullmatch(e) for e in ends):
            errors.append(f"prices: {row['movement_id']} has a price that is not a number")
        elif all(ends) and float(ends[0]) > float(ends[1]):
            errors.append(f"prices: {row['movement_id']} has low above high")
    for row in tables["listings"]:
        if not is_web_address(row["url"]):
            errors.append(f"listings: {row['url']!r} is not a web address")
    return errors


def is_web_address(url: str) -> bool:
    try:
        parts = urlparse(url)
    except ValueError:
        return False
    return parts.scheme in ("http", "https") and bool(parts.netloc)


def check(data: Path) -> tuple[list[str], list[str]]:
    tables, errors = load(data)
    if any("format order" not in e for e in errors):
        return errors, []  # a table could not be read, so the checks that follow would mislead
    for rule in (
        check_keys,
        check_words,
        check_references,
        check_shapes,
        check_claims,
        check_prices_and_listings,
    ):
        errors += rule(tables)
    return errors, notes(tables)


def notes(tables: Tables) -> list[str]:
    found = []
    for table, (key, _) in CLAIMS.items():
        claims: dict[tuple[str, str, str], set[str]] = defaultdict(set)
        for row in tables[table]:
            if row["status"] == "active":
                claims[row[key], row["field"], row["confidence"]].add(comparable(row["value"]))
        found += [
            f"claims disagree: {i} {f} ({c})" for (i, f, c), v in claims.items() if len(v) > 1
        ]
    fits: dict[tuple[str, ...], set[str]] = defaultdict(set)
    for name in ("compatibility", "case_parts"):
        for row in tables[name]:
            if row["status"] == "active":
                fits[
                    name, row.get("case_reference", ""), row["movement_id"], row["part_number"]
                ].add(row["fit_status"])
    found += [f"fits disagree: {' '.join(k)}" for k, values in fits.items() if len(values) > 1]
    places: dict[str, list[str]] = defaultdict(list)
    for row in tables["sources"]:
        places[row["url_or_location"]].append(row["source_id"])
    found += [
        f"sources share a location: {', '.join(ids)}" for ids in places.values() if len(ids) > 1
    ]
    return found


def comparable(value: str) -> str:
    """So that 27 and 27.0 count as the same value."""
    return str(float(value)) if NUMBER.fullmatch(value) else value


def build(tables: Tables, table: str = "movements") -> tuple[list[str], list[list[str]]]:
    """One row per movement or watch: each field's strongest active claim, CONFLICT or unknown."""
    source = {"movements": "facts", "watches": "watch_facts"}[table]
    key, fields = CLAIMS[source]
    claims: dict[tuple[str, str], list[Row]] = defaultdict(list)
    for row in tables[source]:
        if row["status"] == "active":
            claims[row[key], row["field"]].append(row)
    rank = {word: i for i, word in enumerate(WORDS["confidence"])}
    identity = SCHEMA[table]["columns"]
    out = []
    for item in tables[table]:
        cells = [item[c] or "unknown" if table == "watches" else item[c] for c in identity]
        for field in fields:
            found = claims.get((item[key], field), [])
            if not found:
                cells.append("unknown")
                continue
            best = min(rank[c["confidence"]] for c in found)
            values = [c["value"] for c in found if rank[c["confidence"]] == best]
            cells.append(values[0] if len({comparable(v) for v in values}) == 1 else "CONFLICT")
        out.append(cells)
    return identity + list(fields), out


def lookup(tables: Tables, key: str, by_part: bool = False) -> tuple[list[str], list[list[str]]]:
    """Parts recorded for a movement, or movements for a part. Withdrawn fits are left out."""
    fit = ["fit_status", "confidence", "notes", "status"]
    if by_part:
        match, shown, about = "part_number", "movement_id", ["family"]
        other = {r["movement_id"]: r for r in tables["movements"]}
    else:
        match, shown, about = "movement_id", "part_number", ["part_type", "description"]
        other = {r["part_number"]: r for r in tables["parts"]}
    rows = [
        [r[shown]] + [other.get(r[shown], {}).get(c, "") for c in about] + [r[c] for c in fit]
        for r in tables["compatibility"]
        if r[match].casefold() == key.casefold() and r["status"] != "superseded"
    ]
    return [shown, *about, *fit], rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["format", "check", "build", "lookup"])
    parser.add_argument("key", nargs="?", help="movement_id, or part number with --part")
    parser.add_argument("--part", action="store_true", help="look up the movements for a part")
    parser.add_argument("--data", type=Path, default=Path("data"))
    parser.add_argument("--out", type=Path, default=Path("build"))
    args = parser.parse_args(argv)
    if (args.command == "lookup") != bool(args.key) or (args.part and args.command != "lookup"):
        parser.error("lookup takes a movement_id or --part with a part number")
    csv.field_size_limit(10_000_000)
    if args.command != "check":
        tables, errors = load(args.data)
        # format may fix row order; anything else that stops a table being read stops both commands.
        blocking = [e for e in errors if "format order" not in e]
        if args.command == "build":
            blocking = blocking or check_words(tables)
        if blocking:
            for line in blocking:
                print("ERROR", line)
            return 1
    if args.command == "format":
        for name in SCHEMA:
            path = args.data / f"{name}.csv"
            header, rows = read(path)
            path.write_text(formatted(name, header, rows), encoding="utf-8", newline="")
        return 0
    if args.command == "lookup":
        header, rows = lookup(tables, args.key, args.part)
        if not rows:
            print("No matches")
            return 0
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)
        return 0
    if args.command == "build":
        args.out.mkdir(parents=True, exist_ok=True)
        for table in ("movements", "watches"):
            header, rows = build(tables, table)
            with open(args.out / f"{table}.csv", "w", encoding="utf-8", newline="") as fh:
                writer = csv.writer(fh, lineterminator="\n")
                writer.writerow(header)
                writer.writerows(rows)
        return 0
    errors, noted = check(args.data)
    for line in errors:
        print("ERROR", line)
    for line in noted:
        print("NOTE", line)
    print(f"RESULT: {len(errors)} errors, {len(noted)} notes")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
