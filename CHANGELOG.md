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
