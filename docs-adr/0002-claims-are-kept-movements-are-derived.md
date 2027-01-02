# 0002: Keep every claim, and derive the movements table

- Status: accepted
- Date: 2026-12-31

## Context

Sources disagree, and a single cell per measurement loses the disagreement and where each figure came from.

## Decision

Each value is a claim row with its source and confidence. Claims are never overwritten: a correction marks the old row `superseded` and adds a new one. Claims that disagree both stay `active`. The movements table shows the strongest active claim, `CONFLICT` when the strongest disagree, and `unknown` when there is none. A range printed by one source is one claim, written `low to high`. Every loaded row outside `movements.csv` and `sources.csv` carries a batch number. `disputed` is for fits only, because the movements table reads active claims. `conflicts.csv` records the disagreements that the table would hide.

## Alternatives

- One row per movement with a value per column: loses disagreements and sources.
- A separate load log instead of a batch column: row positions move when rows are added.

## Consequences

A bad batch can be found and withdrawn. Reading a movement needs a build step.
