# 0005: Give each watch a permanent number and keep its details as claims

- Status: accepted
- Date: 2027-01-02

## Context

The Watch Catalogue records watch movements and the parts that fit them. It also records watches, to say which movement and case each one has. Sources often disagree about a watch, or describe different versions sold under one name, and other data needs to refer to a watch in a way that does not change as more is learned about it.

## Decision

`data/watches.csv` holds one row per watch: a number such as `WT-0001`, the brand, the model and the maker's reference. The number is never changed or reused. A different reference is a different watch. A model or reference that is not known is left empty and shown as unknown. Where the name itself is uncertain, both readings go in the field, joined by "or". Where pages disagree about whether a number is a reference or a serial, it is kept as the reference and each page's wording is recorded as a claim.

Everything else about a watch is a claim in `data/watch_facts.csv`, with its source: its movement, case maker, production years, the date a page gives for it, case diameter, water resistance and what a page calls its number. The claim rules are those for movements: nothing is overwritten, claims that disagree both stay, and a table built from the claims shows the strongest one, `CONFLICT` when the strongest disagree, or `unknown` when there is none. A movement claim names a movement listed in `data/movements.csv`.

## Alternatives

- One column per detail in `watches.csv`: it keeps one figure and no source.
- An identifier made from the brand, model and reference: readable, but it would have to change when a name is corrected or a reference is found.
- Watch rows in the movement claims file: a watch and a movement are different things, and their fields differ.

## Consequences

A changed row shows a number, so a reader has to look up which watch it is. Two versions sold under one name show as `CONFLICT` until a source separates them. `data/used_in.csv` also names watches against movements, by name only, until those rows are moved into these files.
