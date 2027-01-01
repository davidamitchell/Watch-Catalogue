# 0001: Keep the catalogue as CSV files checked by Python

- Status: proposed
- Date: 2027-01-02

## Context

The catalogue is a Google workbook. Changes to it are not reviewed, and its checks run only when someone runs them by hand.

## Decision

Store one CSV file per table in `data/`, with columns and allowed words in YAML under `config/`. Check them with Python on every pull request. PyYAML is the one runtime dependency. Anything derived, such as the movements table, is built and not committed.

## Alternatives

- Keep the workbook: easy to browse, but no review and no automatic checks.
- SQLite in git: enforces keys, but changes cannot be read in a pull request.

## Consequences

Every change shows as changed rows. Editing needs a text editor or a script, not a spreadsheet.
