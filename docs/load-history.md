# Load history before the move

Batches L-000 to L-010 were loaded before the catalogue came to this repository. This records what each added, corrected and refused. `B-n` is an item number from that time. Later loads are recorded in [`CHANGELOG.md`](../CHANGELOG.md).

## L-000: the first load, 2026-12-31 and 2027-01-01

- 113 movements, prefixed by maker, with 453 claims from the data sets SET-A, SET-C and GEM-CAL.
- Parts, fits, prices, listings, reputation, vintage signals, conflicts, relations and aliases.
- No per-value source was kept for many of these rows, and listings were not checked.
- `verified_oem` fits in this load had not been checked against documents; L-004 and L-007 replaced them.

## L-001, 2027-01-01: makers, history and use

- 58 history rows, 16 used-in rows, 5 makers, 8 conflicts and 33 sources (SRC-005 to SRC-037), for six movements.
- 54 of 127 research rows not loaded: 23 failed, 12 could not be opened, 6 held no claim, and 13 were repeats or covered a sibling calibre only.

Between batches, SRC-038 to SRC-050 were added as sources and the notes on SRC-001 and SRC-004 corrected.

## L-002, 2027-01-01: names and disputes

- 20 claims and 1 alias added. 6 first-load claims superseded.
- ETA-2824-2 names that a spreadsheet had turned into a date were fixed, and maker names made consistent.
- The empty `size_class` column was removed.

## L-003, 2027-01-01: first facts for seven movements

- 55 claims for AS-1700, ETA-2472, ETA-2788, ETA-2879, ETA-2892, POL-3133 and AS-1687, each page opened.
- `stem_height_mm` added as a claim field.

## L-004, 2027-01-01: Seiko casing list and parts

- 25 claims, 24 parts, 20 fits and 61 case parts, read from page images (SRC-038 to SRC-040). New record SEI-6119 for sources that give no revision letter.
- Correction: 83339119 had been loaded as the ring for 6119-6023. The casing list prints 83339219 there and 83339119 for 6119-6053.
- 11 first-load fits superseded by rows citing the page.

## L-005, 2027-01-01: fit measurements

- 20 claims for SEI-NH35, MIY-9015, ETA-2824-2, SEL-SW200-1 and SG-ST2130, each source opened. 1 history row for DG-3804B. Sources SRC-057 to SRC-066.

## L-006, 2027-01-01: Seiko 6119 cases

- 988 case parts and 234 parts: the 1978 casing list for calibre 6119, 93 cases on printed pages 119 to 128, plus 6105-8000 and 6105-8119. Every value read twice from zoomed page images, with no differences. New record SEI-6105.
- 15 claims from maker's drawings (NH35, 9015, SW200-1, 2824-2) and a 6105 lift angle.
- Correction: NH35 `diameter_mm` is 29.36, printed as the case fitting diameter; 27.40 is without the spacer. Two L-005 rows superseded (NH35 diameter, 2824-2 dial feet).

## L-007, 2027-01-01: Seiko factory sheets

- 174 claims, 163 fits and 21 parts from 22 factory sheets read from page images (SRC-068 to SRC-089).
- All 38 remaining first-load fits replaced: 32 confirmed, 6 marked `unverified` because the sheet only implies them.
- 6139A/B barrel 205613 changed from partial to `direct_drop_in`; the mainspring is 401616. 7S26A/C diameter is 27.0, with 27.4 overall. Part 201024 corrected. Two conflicts resolved.

## L-008, 2027-01-01: fit measurements

- 32 claims for SG-ST3600, MIY-8215, MIY-82S0, DG-3804B and DG-2813, every source opened. Sources SRC-090 to SRC-099.
- ST3600 stem, stem height and dial feet added from Sea-Gull's drawing. Conflicts on ST3600 diameter and 82S0 jewels resolved.
- DG-3804B height and DG-2813 dial feet show `CONFLICT` because the suppliers disagree.

## L-009, 2027-01-01: fit measurements

- 35 claims for ETA-2892-2, 6497-1, 6498-1, 7750 and HKPT-PT5000, every source opened. Sources SRC-100 to SRC-108. Dial feet, stem heights and lift angles from ETA's manufacturing information sheets.
- Corrected from the research: the 2892-2 stem is 51.010.21, not 51.080.06.
- Left and right were added to seven `dial_feet` values from L-006 and L-008, edited in place from the same drawings.

## L-010, 2027-01-02: fit measurements

- 20 claims for DG-3804, SEI-NH36, SEL-SW300-1, SOP-A10-2 and SG-ST2500, every source opened. Sources SRC-109 to SRC-116. 1 conflict (SW300-1 hand sizes, Boley against Sellita).
- DG-3804 height and diameter show `CONFLICT`: the new page disagrees with SET-A.
- Not loaded: rows marked not found, repeats, Ranfft's 9335 page (module version), Boley's A10 page (sibling), Soprod's sheet (names M100 only) and Caliber Corner's ST25 family height.
