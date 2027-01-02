# 0006: Record where a part is offered apart from the part

- Status: accepted
- Date: 2027-01-02

## Context

The Watch Catalogue records which parts fit a watch movement. Someone repairing a watch also needs to know where a part is sold, at what price and whether it was in stock. Sellers and calibre pages often give no maker's part number, or give a short number that is reused across many calibres, so these offers cannot be rows in the parts list, which has one row per part number.

## Decision

`data/part_offers.csv` holds one row per movement, kind of part and source page: the part number as printed (which may be empty), price, currency, stock state, a note and the date the page was read. The link is the source's. A page that names a part without selling it is recorded with no price.

## Alternatives

- Price and seller columns on the parts list: it needs one unique part number per row.
- The existing `prices.csv` and `listings.csv`: they describe whole movements.

## Consequences

Price and stock are true only on the date read. An offer is not a recorded fit: the parts lookup does not show it.
