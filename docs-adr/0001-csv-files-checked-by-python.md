# 0001: Keep the catalogue as CSV files checked by Python

- Status: accepted
- Date: 2027-01-02

## Context

The Watch Catalogue records watch movements, their measurements and history, and the cases and parts that fit them. Parts are bought on the strength of these figures, so every change needs to be visible, reviewable and checked.

## Decision

The catalogue is a set of CSV files in `data/`, one per table, kept in git. Their columns and allowed words are defined in YAML under `config/`. A Python program checks them on every pull request, with PyYAML, which reads the YAML, as its one runtime dependency. Anything that can be worked out from the files, such as the table of one row per movement, is built when needed and not committed.

## Alternatives

- A shared online spreadsheet: easy to browse, but edits are not reviewed before they take effect and checks have to be run by hand.
- An SQLite database in git: it enforces keys, but a pull request cannot show what changed inside it.

## Consequences

Every change shows as changed rows in a pull request. Edits are made to the CSV files directly or by script. A spreadsheet program can silently change values on saving, such as turning a calibre number into a date.
