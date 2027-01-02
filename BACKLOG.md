# Backlog

> Managed with the `backlog-manager` skill; executed with `backlog-worker`.
> Items appear in creation order. IDs are sequential and never reused. Items are never deleted.
> "Was B-n" gives an item's earlier number.

## Guiding Policy

**Problem**: what fits what is scattered across scanned factory sheets, databases, shops and forums. They disagree, and they seldom say where a figure came from. Buying a part on a wrong figure wastes money.

**Policy**: keep every claim with its source, show disagreement plainly, and let what someone needs to find out decide what gets researched next.

**Outcome**: this repository holds the whole catalogue and is the only place it is edited.

**Done when**:

1. One new batch of research has gone in through a pull request.
2. Someone with only this repository has finished one backlog item.
3. Every older copy of the catalogue says it has moved here.

**Objective**: after this, in later phases: a "will it fit?" page that works on a phone; then the same question starting from a case, crystal, dial or set of hands, with where to buy it in New Zealand; then the missing measurements and new movements as something needs them.

**Order**:

- W-0023
- W-0024
- W-0025
- W-0027
- W-0002
- W-0003
- W-0004
- W-0007
- W-0006
- W-0005
- W-0013
- W-0008
- W-0009
- W-0026

---

## W-0001

status: done
created: 2027-01-02
updated: 2027-01-02

### Outcome

The catalogue and its backlog are in this repository, and the imported data matches the spreadsheet it came from.

### Notes

Was B-39. Differences from the original are listed in `tools/compare.py`.

---

## W-0002

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

Each of the 37 movements with no claims has the manufacturer column filled, and winding, diameter_mm, height_mm, jewels and beat_vph each as a claim with a registered source, or the research file records that it was searched and not found. It goes in through a pull request that follows `docs/loading.md`.

### Context

The research is in `research/W-0002/`, not yet checked or loaded. Six of the original 44 movements are loaded (batch L-003). Some research rows give several values, such as `17/21/25` jewels, which a number field does not take; how to load these is settled here. This is the first load through the repository, so it is also the test that a new session can load a batch from the repository alone.

### Notes

Was B-27.

---

## W-0003

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

Anyone who opens an older copy of the catalogue or its working documents sees first that it has moved here, and when. Nothing there can be edited by accident, and findings that still matter are claims, notes or backlog items here.

### Context

Nothing is deleted, and saved evidence stays where it is.

### Notes

Was B-40.

---

## W-0004

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

Someone with only this repository has finished one backlog item, and has planned further work from it.

### Notes

Was B-41.

---

## W-0005

status: needing_refinement
created: 2027-01-02
updated: 2027-01-02

### Outcome

An agreed, written method takes each CONFLICT in the built movements and each open row in `data/conflicts.csv` to a settled value with its reason, or to "can't be settled" with what is missing. Every claim is kept, and the two DG-3804 conflicts have been through it.

### Context

Measuring the movements is not an option. The built table shows the claim with the strongest confidence, and CONFLICT when the strongest claims disagree; nothing says how a conflict gets resolved. Six cells show CONFLICT: ETA-2824-2 year_to, ETA-2783 year_from, DG-3804B height, DG-2813 dial feet, DG-3804 height and diameter. In five of them one side is the SET-A data set, which W-0008 may replace.

### Notes

Was B-45. A change to how the table picks a value changes `src/main.py`.

---

## W-0006

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

Each movement with no SET-A claim has height_mm, diameter_mm, stem_type, dial_feet and hand_hole_sizes each as a claim from a registered source other than SET-A, or the research file records that it was searched and not found. The three values the first 20 movements still take from SET-A alone (MIY-9015 height and diameter, SG-ST2130 height) have another source or are recorded as not found.

### Context

The 20 movements with SET-A claims have been researched. Searched and not found, so not to be searched again without a new source:

- SG-ST2130 and PT5000: stem type, dial feet, stem height. PT5000 also hand sizes.
- DG-3804B: dial feet, stem height.
- DG-3804 and SG-ST2500: stem type, dial feet, hand sizes, stem height. DG-3804 hand sizes come from SET-A only.
- SEAGULL A10-2: stem type, hand sizes, stem height.

No factory sheet was obtainable for the parts of 6306A, or for 6138A. Height and diameter for the movements in W-0002 are done there.

### Notes

Was B-25. Waits on W-0002.

---

## W-0007

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

Each row in `data/listings.csv` has been opened and marked live, gone or search page with a date, and each of the 20 modern movements with a SET-A claim has at least one live listing from a New Zealand seller or one that ships here, or the research file says none was found.

### Context

All 29 rows are 'not checked' and 15 are search pages.

### Notes

Was B-32.

---

## W-0008

status: needing_refinement
created: 2027-01-02
updated: 2027-01-02

### Outcome

Each claim citing SET-A, SET-C or GEM-CAL cites a registered page instead, or is marked as having no traceable page.

### Context

450 active rows in `data/facts.csv` cite one of the three data sets. Rows in other files that cite them are outside this item. Replacing them through new research may be cheaper than tracing them.

### Notes

Was B-29.

---

## W-0009

status: needing_refinement
created: 2027-01-02
updated: 2027-01-02

### Outcome

One piece of research from an outside contributor has arrived as a pull request, or the reason it cannot is written here.

### Context

Submitting research as a pull request is untested.

### Notes

Was B-42.

---

## W-0010

status: archived
created: 2027-01-02
updated: 2027-01-02

### Outcome

An earlier question about two items marked done before their checks.

### Notes

Was B-18. Dropped. Not about the catalogue.

---

## W-0011

status: archived
created: 2027-01-02
updated: 2027-01-02

### Outcome

The old storage folder is no longer named after one maker.

### Notes

Was B-20. Dropped. Covered by W-0003.

---

## W-0012

status: archived
created: 2027-01-02
updated: 2027-01-02

### Outcome

Research requests are picked up without prompting.

### Notes

Was B-34. Dropped. Nothing in this repository depends on it.

---

## W-0013

status: needing_refinement
created: 2027-01-02
updated: 2027-01-02

### Outcome

A wrong row in `parts.csv` or `makers.csv` can be corrected while the old row is kept.

### Context

The check allows one row per key in these files, so a superseded row and its correction cannot both be stored.

### Notes

---

## W-0014

status: done
created: 2027-01-02
updated: 2027-01-02

### Outcome

`python -m src.main lookup` lists the parts recorded for a movement, and the movements recorded for a part, with disputed fits shown and superseded fits left out.

### Notes

Tests are in `tests/`.

---

## W-0015

status: done
created: 2027-01-02
updated: 2027-01-02

### Outcome

What each load before the move added, corrected and refused is written in this repository.

### Notes

`docs/load-history.md`.

---

## W-0016

status: done
created: 2027-01-02
updated: 2027-01-02

### Outcome

The research sheets behind batches L-001, L-005, L-006, L-008, L-009 and L-010 are in `research/B-4/` and `research/B-21/`.

### Notes

No sheet was made for the other batches.

---

## W-0017

status: done
created: 2027-01-02
updated: 2027-01-02

### Outcome

The instructions say each fact lives in one place, and the README's purpose includes checking listings.

### Notes

---

## W-0018

status: archived
created: 2027-01-02
updated: 2027-01-02

### Outcome

Replaced by W-0023 to W-0025.

### Notes

---

## W-0019

status: archived
created: 2027-01-02
updated: 2027-01-02

### Outcome

Replaced by W-0023 to W-0025.

### Notes

---

## W-0020

status: archived
created: 2027-01-02
updated: 2027-01-02

### Outcome

Replaced by W-0023 to W-0025.

### Notes

---

## W-0021

status: archived
created: 2027-01-02
updated: 2027-01-02

### Outcome

Replaced by W-0023 to W-0025.

### Notes

---

## W-0022

status: archived
created: 2027-01-02
updated: 2027-01-02

### Outcome

Replaced by W-0023 to W-0025.

### Notes

---

## W-0023

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

Every watch in `data/watches.csv` has a movement claim from an opened page, or a record of what was searched.

### Context

Most watches have none. `research/watch-leads.csv` holds unchecked statements to start from. No page found names the movement of an Aquadive day-date model. These two pages describe other movements and are not to be used: https://www.emmywatch.com/db/movement/eta--2873/ and https://www.emmywatch.com/db/movement/zodiac--72/.

### Notes

---

## W-0024

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

Every movement named for a watch has an offer or a recorded search for its mainspring, balance and stem.

### Context

Offers are in `data/part_offers.csv`. Searched and not found in stock: a complete balance for the ETA 2873 and the Zodiac 70-72. A complete balance for the ETA 2783 on https://www.ebay.com/itm/124924539777 is unconfirmed.

### Notes

---

## W-0025

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

Every watch has a case maker claim from an opened page, or a record of what was searched.

### Context

No watch has one yet. A design name such as "Monnin style" does not say who made a case. A case maker found for one watch is a way to find other watches that used it. EPSA is reported to have supplied many brands.

### Notes

---

## W-0026

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

The watches named in `data/used_in.csv` are in `watches.csv` and `watch_facts.csv` with the same sources, and `used_in.csv` is removed.

### Context

Both record which movement a watch uses, and each fact belongs in one place.

### Notes

---

## W-0027

status: needing_refinement
created: 2027-01-02
updated: 2027-01-02

### Outcome

An asking price seen for a watch can be recorded with its currency, date and source.

### Context

`data/` has prices for movements and offers for parts, and nothing for watches.

### Notes
