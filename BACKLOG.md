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
3. Anyone who opens the old folder, workbook, message sheet or project sees first that it has moved, and cannot edit it by accident.
4. One new batch of research has gone in through a pull request here.
5. A new session with only this repository has finished one backlog item.

**Objective**: after this, in later phases: a "will it fit?" page that works on a phone; then the same question starting from a case, crystal, dial or set of hands, with where to buy it in New Zealand; then the missing measurements and new movements as something needs them.

**Order**:

- W-0002
- W-0001
- W-0003
- W-0004
- W-0006
- W-0007
- W-0005
- W-0013
- W-0008
- W-0009
- Waiting
- W-0010

---

## W-0001

status: active
created: 2027-01-02
updated: 2027-01-02

### Outcome

The catalogue and its backlog have moved here: the workbook is locked, a copy taken after locking matches `data/` and the built movements, every open item is in this file or dropped with a reason, and the change is merged.

### Notes

Was B-39. Workbook locked and compared on 2027-01-02: 24,463 cells match apart from three links to private chats, and the 5,290 built cells match. Marked done once the pull request is merged and the workbook's Backlog tab is closed. If the change is not merged, the workbook is unlocked and stays the live copy.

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

Anyone who opens the old Drive folder ("Seiko Compatibility DB"), the "Watch Movement Database" workbook, the RUNBOOK, the DISCOVERY_LOG, a research sheet, the message sheet or the old Claude project sees first that the catalogue has moved here, and when. Nothing there can be edited by accident, the instructions of the Watch Catalogue project no longer point to the workbook, and findings in the discovery log that still matter are claims, notes or backlog items here.

### Context

Nothing is deleted from Drive, and scanned evidence stays there. The two Lookup input cells stay usable, marked with the date the workbook was frozen. The catalogue-research message sheet stays as the place Grok is given work, with a line saying the catalogue is here.

### Notes

Was B-40, which now includes B-20. Starts once W-0001 is done. Manual steps: remove the workbook paragraph from the project instructions, give the Drive folder a name starting MOVED, turn off Gemini's scheduled check.

---

## W-0004

status: ready
created: 2027-01-02
updated: 2027-01-02

### Outcome

A new session that has only this repository has finished one backlog item without needing anything from the old project, and the project coordinator has finished one backlog item.

### Context

The older chats stay where they are, because some sources link to them and moving a chat deletes the original.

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

450 active claims cite one of the three data sets. Replacing them through new research may be cheaper than tracing them.

### Notes

Was B-29.

---

## W-0009

status: needing_refinement
created: 2027-01-02
updated: 2027-01-02

### Outcome

Grok has sent one piece of research through this repository, or the reason it cannot is written here and it keeps using the message sheet.

### Context

Grok has said it would hand in research as a pull request; this is not tested. Watching the message sheet for work is tested.

### Notes

Was B-42.

---

## W-0010

status: needing_refinement
created: 2027-01-02
updated: 2027-01-02

### Outcome

The cause of two earlier items being marked done before their checks were made is written down here.

### Context

The two items were the audit of the project's documents and the column definitions. Both were later checked and completed.

### Notes

Was B-18. Waits on an explanation from the coordinator of the previous project, which cannot be reached from this one.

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

Gemini picks up message sheet rows without being opened.

### Notes

Was B-34. Dropped at the move: Gemini has no part in the repository's process, and no work depends on it.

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
