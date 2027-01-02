# 0002: Keep every claim, and derive the movements table

- Status: accepted
- Date: 2026-12-31

## Context

The Watch Catalogue records measurements and other facts about watch movements. Published sources often disagree, and a table with one cell per measurement keeps only one figure and loses where it came from.

## Decision

Each value is stored as a claim: one row in `data/facts.csv` giving the movement, the field, the value and its source. It also has a confidence, set by whoever adds the row from the kind of evidence behind it. From strongest to weakest these are: the maker's own document, a measurement, a parts supplier's cross-reference, another web page, an earlier AI chat with no page opened, and no page at all.

A claim's status is `active`, `superseded` or `disputed`. A claim is never overwritten: to correct one, mark it `superseded` and add a new row. Claims that disagree both stay `active`.

A second table, one row per movement with one column per field, is built from the claims and is not stored. Each cell shows the value of the strongest active claim, `CONFLICT` when the strongest claims disagree, or `unknown` when there is no active claim.

Because only active claims are shown, marking a claim `disputed` would hide it, so `disputed` is not used on claims. It is used for fits (a statement that a part does or does not fit a movement), which are listed with their status shown. A separate hand-written file, `data/conflicts.csv`, records disagreements that the built table would not reveal, such as a weaker claim that differs from a stronger one.

Data is added in batches, and each added row of claims, fits and other findings carries its batch number. Rows that register a movement or a source do not.

## Alternatives

- One row per movement with one value per column: it cannot hold disagreements or sources.
- A separate log of batches in place of a number on each row: rows move when the files are sorted, so a log cannot point at them reliably.

## Consequences

A bad batch can be found by its number and marked `superseded`. Reading a movement's values takes a build step.
