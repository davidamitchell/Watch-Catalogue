# Backlog

> Managed with the `backlog-manager` skill; executed with `backlog-worker`.
> Items appear in creation order. IDs are sequential and never reused. Items are never deleted.
> "Was B-n" gives the item's number in the Google workbook this repository replaced. Finished items stay there.

## Guiding Policy

**Problem**: what fits what is scattered across scanned factory sheets, databases, shops and forums. They disagree, and they seldom say where a figure came from. Buying a part on a wrong figure wastes money.

**Policy**: keep every claim with its source, show disagreement plainly, and let what someone needs to find out decide what gets researched next.

**Outcome**: this repository holds everything the Google workbook held, and is the only place the catalogue is edited.

**Done when**:

1. Every row in every data tab of the frozen workbook is in `data/` with the same values, and `python -m src.main build` matches its Movements tab, with each difference listed with its reason.
2. Every open item in the workbook's backlog is here with its old number, or dropped with a reason.
3. Anyone who opens the old folder, workbook, request sheet or project sees first that it has moved, and cannot edit it by accident.
4. One new batch of research has gone in through a pull request here.
5. A new session with only this repository has finished one backlog item.

**Objective**: after this, in later phases: a "will it fit?" page that works on a phone; then the same question starting from a case, crystal, dial or set of hands, with where to buy it in New Zealand; then the missing measurements and new movements as something needs them.

**Order**:

- W-0018
- W-0019
- W-0020
- W-0021
- W-0022
- W-0002
- W-0003
- W-0004
- W-0007
- W-0006
- W-0005
- W-0013
- W-0008
- W-0009

---

## W-0001

status: done
created: 2027-01-02
updated: 2027-01-02

### Outcome

The catalogue and its backlog have moved here: the workbook is locked, a copy taken after locking matches `data/` and the built movements, every open item is in this file or dropped with a reason, and the change is merged.

### Notes

Was B-39. Workbook locked and compared on 2027-01-02: 24,463 cells match apart from three links to private chats, and the 5,290 built cells match. Five more cells were reworded afterwards, listed in `CHANGELOG.md`. Merged on 2027-01-02, and the workbook's Backlog tab marked as moved.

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

Anyone who opens the old Drive folder ("Seiko Compatibility DB"), the "Watch Movement Database" workbook, the RUNBOOK, the DISCOVERY_LOG, a research sheet, the sheet used to send work requests or the earlier chat project sees first that the catalogue has moved here, and when. Nothing there can be edited by accident, the instructions of the Watch Catalogue project no longer point to the workbook, and findings in the discovery log that still matter are claims, notes or backlog items here.

### Context

Nothing is deleted from Drive, and scanned evidence stays there. The two Lookup input cells stay usable, marked with the date the workbook was frozen. The sheet used to send work requests stays, with a line saying the catalogue is here.

### Notes

Was B-40, which now includes B-20. Starts once W-0001 is done. Manual steps: remove the workbook paragraph from the project instructions, give the Drive folder a name starting MOVED, turn off the scheduled check on that sheet.

---

## W-0004

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

A new session that has only this repository has finished one backlog item without needing anything from the earlier project, and so has the session that plans the project's work.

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

One piece of research from an outside researcher has arrived as a pull request here, or the reason it cannot is written here and the researcher keeps using the shared sheet.

### Context

Submitting research as a pull request is not tested. Sending it through the shared sheet is.

### Notes

Was B-42.

---

## W-0010

status: archived
created: 2027-01-02
updated: 2027-01-02

### Outcome

The cause of two earlier items being marked done before their checks is recorded.

### Notes

Was B-18. Dropped at the move: it concerns how earlier work was run, not the catalogue.

---

## W-0011

status: archived
created: 2027-01-02
updated: 2027-01-02

### Outcome

The Drive folder is no longer named after one maker.

### Notes

Was B-20. Dropped at the move: folded into W-0003, which renames the folder.

---

## W-0012

status: archived
created: 2027-01-02
updated: 2027-01-02

### Outcome

Rows on the request sheet are picked up without anyone prompting.

### Notes

Was B-34. Dropped at the move: nothing in the repository's process depends on it.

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

Same results as the workbook's Lookup tab for SEI-6119C and part 401615; tests in `tests/`.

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

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

The Aquadive and Zodiac Sea Wolf watches, their movements, cases and parts are in `data/` with a registered source for each claim, through a pull request that follows `docs/loading.md`. Disagreements show both sides and anything unsupported is unknown.

### Context

Seller and collector pages only; no maker's document found. Aquadive: ref 10470/1 has ETA 2783 and ref 10870 has ETA 2873; refs 10839 and 503.305 name no movement. Zodiac Sea Wolf: most references found use the 70-72 or 72B, built on AS 1687/1688, and one cushion-case example is signed ETA 2783. No case maker is named for either. Mainsprings are offered for ETA 2783 and 2873, a balance staff (728 / 723) for both, and a used rotor for the 70-72. No complete balance was found in stock. `data/` has no column for where a part can be bought or its price; settling that is part of this item. Pages, disagreements and pages not to use are in `research/W-0018/checks.md`.

### Notes

---

## W-0019

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

The checked ETA 2452 and 2472 divers, their movements, cases and parts are in `data/` with a registered source for each claim.

The same applies to every diver item (W-0018 to W-0022): each watch records its movement, the parts that can be bought, the asking price where one was seen, the case maker and a source for each; anything unsupported is unknown, disagreements show both sides, and no watch is left off.

### Context

Supported by a page: Andre Pailet Skin Diver, Nivada Grenchen Depthmaster 1000 and Technos Sky Diver (ETA 2472), and Accurist Marin Graf case ref 155 (ETA 2452). One database gives AS 1700/01 for a Technos Sky Diver, so not every one has the 2472. A complete balance (2450-721) is offered for the 2450, 2452 and 2472. Balance staff 724 fits the Incabloc versions and 723 those without. A 2472 barrel spring and winding stem 401 are offered. The Nivada page says Sandoz, Alpha, Le Phare and Vetta used the same case, which is a lead to more watches. Pages are in `research/W-0019/checks.md`.

### Notes

---

## W-0020

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

Each of these divers has a page showing it with its named movement, checked by a second reader, and the parts that can be bought.

### Context

- ETA 2452: Accurist Marinograf Calypsomatic ref 9090 and Ascot Olimpico 20 ATM (search results only so far; the pages did not open)
- ETA 2789: a Technos diver
- AS 1903: Baylor Diver Date
- AS 1700/01: Lucerne
- Movement given as 8800, maker unknown: Baridex
- Landeron 248: Tressa chronograph diver
- Waltham 140-1A: Waltham Rally Racing
- Bettlach EB 8810, RL 1215, Lapanouse, Saxony: Sheffield All Sport Skin Diver
- 1686: Vulcain Nautique (one source lists a 1686 made by AS)

Record a case maker wherever a source names one, and use makers that recur to find more watches. EPSA is reported to have supplied many brands.

### Notes

---

## W-0021

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

Each of these divers has a movement with a source, or a record of what was searched.

### Context

Sentinel 20 Atmosphere and Centenary, Squale, Jawsmere or Josmar, Chateau 5 Atmosphere day date, Yema, Vantage, Sears diver, Scubapro 500, Aqua-Lung, Voit, Orator Sportsman, Webster, Kronatron, Imperial, Caravelle (1061.50, Sea Hunter, Devil Diver), Wittnauer, Elgin, Waltham, Helbros, Stowa, Benrus, Marc Nicolet, Aquastar, Mondaine.

### Notes

---

## W-0022

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

Each of these divers has its movement and parts recorded with sources, or what was searched.

### Context

Checked after the others, as they have pin-lever or pin-pallet movements or come from large makers: Douglas Walbrook, Doxa, Enicar Seapearl, Orient King Diver and Super King Diver, Citizen Challenge Diver, Bulova (Snorkel, Nautilus, Oceanographer), Seiko 5 Sports divers (6106, 6119).

### Notes
