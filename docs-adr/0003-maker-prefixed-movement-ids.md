# 0003: Identify movements by maker and calibre

- Status: accepted
- Date: 2026-12-31

## Context

The Watch Catalogue holds movements from many makers. A calibre number alone does not identify a movement, because different makers use the same numbers.

## Decision

A movement's identifier is a short prefix for its maker, a hyphen, and the calibre with any spaces removed: `ETA-2824-2` is ETA's calibre 2824-2. Where the maker has a row in `data/makers.csv`, the prefix is its identifier there.

## Alternatives

- The calibre number alone: not unique.
- An arbitrary serial number: unique, but a reader of a changed row cannot tell which movement it is.

## Consequences

Each new maker needs a prefix of its own.
