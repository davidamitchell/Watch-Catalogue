# 0003: Identify movements by maker and calibre

- Status: accepted
- Date: 2026-12-31

## Context

Calibre numbers repeat across makers.

## Decision

`movement_id` is a maker prefix and the calibre, with no spaces, such as `ETA-2824-2`.

## Alternatives

- Calibre alone: not unique.
- A serial number: unique, but unreadable in a pull request.

## Consequences

A new maker needs a new prefix.
