# Changelog

Follows [Keep a Changelog 1.0.0](https://keepachangelog.com/en/1.0.0/).
New entries go under `## [Unreleased]` at the top. On release, move them to a dated section.

---

## [Unreleased]

Batches L-000 to L-010 are described in [`docs/load-history.md`](docs/load-history.md), with the reasons for rows marked `superseded`.

### Added
- The catalogue data in `data/`.
- `python -m src.main` to check the data, sort it and build the movements table.
- `python -m src.main lookup` for the parts of a movement and the movements of a part.
- `docs/loading.md`, decision records, the backlog, and research files in `research/`.

### Changed
- Reworded the names and locations of first-load sources, one conflict's second value and one base calibre note.
- `check` rejects `disputed` on anything but a fit.
- Watches (`watches.csv`, `watch_facts.csv`) and part offers (`part_offers.csv`), and `build` writes a watches table.
- Batch L-011: 61 watches, claims for those with an opened page, part offers for six movements, and movements ZOD-70-72 and ZOD-72B. Not loaded: movements seen only in search results or with no page, listed in `research/watch-leads.csv`.
- Batch L-012: one offer for a Zodiac 70-72 balance staff.
- Batch L-013: 12 watches, 47 watch claims and the movements they name, and a `dated` field for the date a page gives a watch. Not loaded: entries with no page, two dates whose page words were not read, and the movement of the Chateau day date, whose page gives a signature and jewel count but no calibre.
- Batch L-014: the Aqua-Lung and Orator Sportsman 1573-666, and a `number_called` field. One page calls 1573-666 a serial and others call it a reference.
- Batch L-015: 19 watches, 56 watch claims, 18 part offers and the movements they name. Not loaded: the hand-wound Benrus listing, which gives nothing to claim, and movements named without a calibre.
