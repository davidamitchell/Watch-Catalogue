# Learnings

---

## 2027-01-01: Repository setup

- The stock Python `.gitignore` ignores any folder named `parts/`. That line is left out here, because this catalogue covers watch parts and such a folder would be silently skipped.

## 2027-01-02: Copying the workbook

- Compare a converted copy with the workbook's `.ods` export, which holds the displayed text. The converter reads the `.xlsx`, so the two do not share a reader.
- A comparison that reuses the converter's table and column lists cannot see what both leave out. `tools/compare.py` names every tab and column it leaves out and fails on any other.

## 2027-01-02: Freezing a workbook

- A Google Sheets protection cannot shut out the file's owner. A warning-only protected range is the way to stop accidental edits.
