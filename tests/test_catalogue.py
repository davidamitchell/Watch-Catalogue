"""Each test names the rule it guards. The data here is made up."""

import csv
from collections.abc import Callable
from pathlib import Path

import pytest

from src.main import SCHEMA, build, check, formatted, load, lookup, main

Data = dict[str, list[dict[str, str]]]


def row(table: str, **values: str) -> dict[str, str]:
    return {c: values.get(c, "") for c in SCHEMA[table]["columns"]}


def valid() -> Data:
    data: Data = {name: [] for name in SCHEMA}
    data["sources"] = [
        row(
            "sources",
            source_id="SRC-001",
            source_type="factory_pdf",
            url_or_location="https://example.test/a",
        ),
        row(
            "sources",
            source_id="SRC-002",
            source_type="web_database",
            url_or_location="https://example.test/b",
        ),
    ]
    data["movements"] = [row("movements", movement_id="ABC-1", family="1x", record_level="calibre")]
    data["parts"] = [
        row(
            "parts",
            part_number="011503",
            part_type="stem",
            source_id="SRC-001",
            status="active",
            batch="L-001",
        )
    ]
    data["facts"] = [claim("diameter_mm", "27.40")]
    data["prices"] = [
        row(
            "prices",
            movement_id="ABC-1",
            price_basis="listing price (NZD)",
            nzd_low="1",
            nzd_high="2",
            as_of="2027-01-01",
            source_id="SRC-001",
            status="active",
            batch="L-001",
        )
    ]
    data["listings"] = [
        row(
            "listings",
            movement_id="ABC-1",
            url="https://example.test/c",
            link_status="live",
            source_id="SRC-001",
            status="active",
            batch="L-001",
        )
    ]
    return data


def watch_claim(value: str, source: str = "SRC-001", watch: str = "WT-0001") -> dict[str, str]:
    return row(
        "watch_facts",
        watch_id=watch,
        field="movement",
        value=value,
        source_id=source,
        confidence="web_research",
        status="active",
        batch="L-001",
    )


def test_watch_claim_must_name_a_known_watch_and_movement(tmp_path: Path) -> None:
    data = valid()
    data["watches"] = [row("watches", watch_id="WT-0001", brand="Made Up")]
    data["watch_facts"] = [watch_claim("XYZ-9", watch="WT-0002")]
    errors = check(write(tmp_path, data))[0]
    assert any("WT-0002" in e for e in errors)
    assert any("XYZ-9" in e for e in errors)


def test_built_watches_show_conflict_and_unknown(tmp_path: Path) -> None:
    data = valid()
    data["movements"].append(row("movements", movement_id="ABC-2"))
    data["watches"] = [row("watches", watch_id="WT-0001", brand="Made Up")]
    data["watch_facts"] = [watch_claim("ABC-1"), watch_claim("ABC-2", "SRC-002")]
    tables, _ = load(write(tmp_path, data))
    header, rows = build(tables, "watches")
    built = dict(zip(header, rows[0], strict=True))
    assert (built["movement"], built["model"], built["case_maker"]) == (
        "CONFLICT",
        "unknown",
        "unknown",
    )


def claim(
    field: str,
    value: str,
    source: str = "SRC-001",
    confidence: str = "web_research",
    status: str = "active",
) -> dict[str, str]:
    return row(
        "facts",
        movement_id="ABC-1",
        field=field,
        value=value,
        source_id=source,
        confidence=confidence,
        status=status,
        batch="L-001",
    )


def write(folder: Path, data: Data) -> Path:
    for name, spec in SCHEMA.items():
        rows = [[r[c] for c in spec["columns"]] for r in data[name]]
        (folder / f"{name}.csv").write_text(
            formatted(name, spec["columns"], rows), encoding="utf-8", newline=""
        )
    return folder


def errors_after(folder: Path, change: Callable[[Data], object]) -> str:
    data = valid()
    change(data)
    return "\n".join(check(write(folder, data))[0])


def test_valid_data_has_no_errors(tmp_path: Path) -> None:
    assert errors_after(tmp_path, lambda d: None) == ""


@pytest.mark.parametrize(
    ("rule", "change", "message"),
    [
        ("empty key", lambda d: d["movements"][0].update(movement_id=""), "empty key column"),
        (
            "one row per movement",
            lambda d: d["movements"].append(dict(d["movements"][0])),
            "two rows with key",
        ),
        (
            "one active row per claim",
            lambda d: d["facts"].append(dict(d["facts"][0])),
            "two rows with key",
        ),
        ("vocabulary", lambda d: d["facts"][0].update(confidence="sure"), "not an allowed word"),
        ("empty vocabulary", lambda d: d["parts"][0].update(status=""), "not an allowed word"),
        (
            "disputed is for fits",
            lambda d: d["facts"][0].update(status="disputed"),
            "for fits only",
        ),
        ("claim field", lambda d: d["facts"][0].update(field="colour"), "not an allowed word"),
        ("source exists", lambda d: d["facts"][0].update(source_id="SRC-999"), "does not exist"),
        (
            "movement exists",
            lambda d: d["facts"][0].update(movement_id="ABC-9"),
            "movement_id 'ABC-9' does not exist",
        ),
        (
            "part exists",
            lambda d: d["compatibility"].append(
                row("compatibility", movement_id="ABC-1", part_number="1")
            ),
            "part_number '1' does not exist",
        ),
        (
            "history subject",
            lambda d: d["history"].append(row("history", movement_id_or_family="9x")),
            "no movement or family",
        ),
        (
            "conflict subject",
            lambda d: d["conflicts"].append(row("conflicts", record_id="9")),
            "no movement or part",
        ),
        ("movement id", lambda d: d["movements"][0].update(movement_id="abc 1"), "is malformed"),
        ("part number", lambda d: d["parts"][0].update(part_number="01.1503"), "dot or a space"),
        ("source id", lambda d: d["sources"][0].update(source_id="S1"), "is malformed"),
        ("batch", lambda d: d["facts"][0].update(batch="1"), "batch '1' is malformed"),
        ("number type", lambda d: d["facts"][0].update(value="wide"), "is not a number"),
        ("range order", lambda d: d["facts"][0].update(value="6 to 5"), "is not a number"),
        ("yes or no", lambda d: d["facts"].append(claim("date", "maybe")), "is not a yes_no"),
        ("unknown is no claim", lambda d: d["facts"][0].update(value="Unknown"), "is no claim"),
        (
            "verified needs maker document",
            lambda d: d["facts"][0].update(confidence="verified_oem", source_id="SRC-002"),
            "not a maker document",
        ),
        (
            "source location",
            lambda d: d["sources"][0].update(url_or_location=""),
            "no url_or_location",
        ),
        ("price is a number", lambda d: d["prices"][0].update(nzd_low="cheap"), "not a number"),
        ("price order", lambda d: d["prices"][0].update(nzd_low="3"), "low above high"),
        ("listing address", lambda d: d["listings"][0].update(url="shop"), "not a web address"),
    ],
)
def test_rule_is_reported(
    tmp_path: Path, rule: str, change: Callable[[Data], object], message: str
) -> None:
    assert message in errors_after(tmp_path, change), rule


def test_missing_file_wrong_columns_and_wrong_order_are_reported(tmp_path: Path) -> None:
    data = valid()
    data["facts"].append(claim("height_mm", "5"))
    write(tmp_path, data)
    lines = (tmp_path / "facts.csv").read_text().splitlines()
    (tmp_path / "facts.csv").write_text("\n".join([lines[0], *lines[:0:-1]]) + "\n")
    assert "facts.csv: not in format order" in "\n".join(check(tmp_path)[0])
    (tmp_path / "facts.csv").write_text("movement_id\n")
    assert "facts.csv: columns are wrong" in "\n".join(check(tmp_path)[0])
    (tmp_path / "facts.csv").unlink()
    assert "facts.csv: missing" in "\n".join(check(tmp_path)[0])


def test_withdrawn_row_and_its_correction_may_share_a_key(tmp_path: Path) -> None:
    assert (
        errors_after(
            tmp_path,
            lambda d: d["facts"].append(claim("diameter_mm", "27.40", status="superseded")),
        )
        == ""
    )


@pytest.mark.parametrize(
    ("claims", "shown"),
    [
        ([claim("diameter_mm", "27"), claim("diameter_mm", "27.0", "SRC-002")], "27"),
        (
            [
                claim("diameter_mm", "27", confidence="verified_oem"),
                claim("diameter_mm", "29", "SRC-002"),
            ],
            "27",
        ),
        ([claim("diameter_mm", "27"), claim("diameter_mm", "29", "SRC-002")], "CONFLICT"),
        ([claim("diameter_mm", "27", status="superseded")], "unknown"),
        ([], "unknown"),
    ],
)
def test_build_shows_the_strongest_claim(
    tmp_path: Path, claims: list[dict[str, str]], shown: str
) -> None:
    data = valid()
    data["facts"] = claims
    header, rows = build(load(write(tmp_path, data))[0])
    assert rows[0][header.index("diameter_mm")] == shown


def test_format_keeps_text_exactly_and_is_stable(tmp_path: Path) -> None:
    data = valid()
    awkward = 'a, "quoted"\nline 2824-2'
    data["parts"][0]["notes"] = awkward
    write(tmp_path, data)
    before = {p.name: p.read_bytes() for p in tmp_path.glob("*.csv")}
    assert main(["format", "--data", str(tmp_path)]) == 0
    assert {p.name: p.read_bytes() for p in tmp_path.glob("*.csv")} == before
    with open(tmp_path / "parts.csv", encoding="utf-8", newline="") as fh:
        saved = list(csv.DictReader(fh))[0]
    assert (saved["part_number"], saved["notes"]) == ("011503", awkward)


def dup(table: str, **values: str) -> Callable[[Data], object]:
    """Add the same row twice."""
    return lambda d: d[table].extend([row(table, **values), row(table, **values)])


@pytest.mark.parametrize(
    ("rule", "change", "message"),
    [
        (
            "one row per key even when withdrawn",
            lambda d: d["parts"].append({**d["parts"][0], "status": "superseded"}),
            "parts: two rows with key",
        ),
        (
            "two open conflicts",
            dup(
                "conflicts",
                record_id="ABC-1",
                attribute="a",
                value_a="1",
                value_b="2",
                state="open",
            ),
            "conflicts: two rows with key",
        ),
        (
            "source exists outside facts",
            lambda d: d["prices"][0].update(source_id="SRC-999"),
            "prices: source_id 'SRC-999'",
        ),
        (
            "part number space",
            lambda d: d["parts"][0].update(part_number="01 1503"),
            "dot or a space",
        ),
        ("winding", lambda d: d["facts"].append(claim("winding", "auto")), "is not a winding"),
        ("clock", lambda d: d["facts"].append(claim("date_position", "13")), "is not a clock"),
        ("year", lambda d: d["facts"].append(claim("year_from", "present")), "is not a year"),
        (
            "blank location",
            lambda d: d["sources"][0].update(url_or_location="  "),
            "no url_or_location",
        ),
        (
            "address without host",
            lambda d: d["listings"][0].update(url="https:"),
            "not a web address",
        ),
        ("broken address", lambda d: d["listings"][0].update(url="http://["), "not a web address"),
        *[
            (
                f"{word!r} is no claim",
                lambda d, w=word: d["facts"].append(claim("factory", w)),
                "is no claim",
            )
            for word in ["", "n/a", "none", "tbc", "?"]
        ],
    ],
)
def test_more_rules_are_reported(
    tmp_path: Path, rule: str, change: Callable[[Data], object], message: str
) -> None:
    assert message in errors_after(tmp_path, change), rule


@pytest.mark.parametrize(
    "change",
    [
        lambda d: d["history"].append(
            row(
                "history",
                movement_id_or_family="1x",
                topic="maker",
                statement="s",
                source_id="SRC-001",
                confidence="web_research",
                status="active",
                batch="L-001",
            )
        ),
        lambda d: d["conflicts"].append(
            row(
                "conflicts",
                record_id="011503",
                attribute="a",
                value_a="1",
                value_b="2",
                source_id="SRC-001; SRC-002",
                state="open",
                batch="L-001",
            )
        ),
        lambda d: d["sources"].append(
            row("sources", source_id="GEM-CAL", source_type="project_doc", url_or_location="a tab")
        ),
    ],
)
def test_allowed_exceptions(tmp_path: Path, change: Callable[[Data], object]) -> None:
    assert errors_after(tmp_path, change) == ""


def test_swapped_columns_and_short_rows_are_reported(tmp_path: Path) -> None:
    write(tmp_path, valid())
    columns = SCHEMA["aliases"]["columns"]
    (tmp_path / "aliases.csv").write_text(",".join([columns[1], columns[0], *columns[2:]]) + "\n")
    assert "aliases.csv: columns are wrong" in "\n".join(check(tmp_path)[0])
    (tmp_path / "aliases.csv").write_text(",".join(columns) + "\nonly-one-cell\n")
    assert "aliases.csv: a row has the wrong number of cells" in "\n".join(check(tmp_path)[0])


def test_unreadable_or_missing_files_are_errors_not_crashes(tmp_path: Path) -> None:
    write(tmp_path, valid())
    (tmp_path / "aliases.csv").write_bytes(b"\xff\n")
    assert "aliases.csv: cannot be read" in "\n".join(check(tmp_path)[0])
    (tmp_path / "aliases.csv").unlink()
    assert main(["format", "--data", str(tmp_path)]) == 1
    assert main(["build", "--data", str(tmp_path), "--out", str(tmp_path / "out")]) == 1
    assert not (tmp_path / "out").exists()


def test_lookup_by_movement_lists_live_fits_with_the_part(tmp_path: Path) -> None:
    data = valid()
    data["parts"] = [row("parts", part_number="011503", part_type="stem", description="Stem")]
    data["compatibility"] = [
        row("compatibility", movement_id="ABC-1", part_number="011503", status="active"),
        row("compatibility", movement_id="ABC-1", part_number="011503", status="superseded"),
    ]
    header, rows = lookup(load(write(tmp_path, data))[0], "ABC-1")
    assert header[:3] == ["part_number", "part_type", "description"]
    assert [r[:3] for r in rows] == [["011503", "stem", "Stem"]]
    assert rows[0][-1] == "active"


def test_lookup_by_part_lists_disputed_fits_with_the_family(tmp_path: Path) -> None:
    data = valid()
    data["movements"][0]["family"] = "1x"
    data["compatibility"] = [
        row("compatibility", movement_id="ABC-1", part_number="011503", status="disputed")
    ]
    header, rows = lookup(load(write(tmp_path, data))[0], "011503", by_part=True)
    assert header[:2] == ["movement_id", "family"]
    assert [r[:2] for r in rows] == [["ABC-1", "1x"]]
    assert rows[0][-1] == "disputed"


def test_lookup_command_says_when_nothing_matches(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    write(tmp_path, valid())
    assert main(["lookup", "ABC-404", "--data", str(tmp_path)]) == 0
    assert capsys.readouterr().out == "No matches\n"


def test_lookup_ignores_case_and_leaves_out_withdrawn_fits_by_part(tmp_path: Path) -> None:
    data = valid()
    data["compatibility"] = [
        row("compatibility", movement_id="ABC-1", part_number="AB1", status="active"),
        row("compatibility", movement_id="ABC-2", part_number="AB1", status="superseded"),
    ]
    tables = load(write(tmp_path, data))[0]
    assert [r[0] for r in lookup(tables, "ab1", by_part=True)[1]] == ["ABC-1"]
    assert [r[0] for r in lookup(tables, "abc-1")[1]] == ["AB1"]


def test_lookup_command_prints_csv(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    data = valid()
    data["compatibility"] = [
        row("compatibility", movement_id="ABC-1", part_number="7", status="active", notes="a, b")
    ]
    write(tmp_path, data)
    assert main(["lookup", "--part", "7", "--data", str(tmp_path)]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "movement_id,family,fit_status,confidence,notes,status",
        'ABC-1,1x,,,"a, b",active',
    ]


@pytest.mark.parametrize("args", [["lookup"], ["check", "--part"], ["check", "ABC-1"]])
def test_lookup_arguments_are_checked(args: list[str]) -> None:
    with pytest.raises(SystemExit):
        main(args)


def test_lookup_stops_on_unreadable_data(tmp_path: Path) -> None:
    assert main(["lookup", "ABC-1", "--data", str(tmp_path)]) == 1
