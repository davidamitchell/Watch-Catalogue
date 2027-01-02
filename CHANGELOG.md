# Changelog

Follows [Keep a Changelog 1.0.0](https://keepachangelog.com/en/1.0.0/).
New entries go under `## [Unreleased]` at the top. On release, move them to a dated section.

---

## [Unreleased]

Batches L-000 to L-010 were loaded in the workbook. Its CHANGELOG tab holds the reasons for rows they marked `superseded`.

### Added
- Repository setup: standard files only, no data yet.
- Trial copy of the catalogue data in `data/`.
- `python -m src.main` to check the data, sort it and build the movements table.
- `docs/loading.md`, the data rules, decision records 0002 to 0004, the backlog, and research for 37 movements in `research/W-0002/`.

### Changed
- The catalogue is now edited here. The Google workbook is frozen.
- Rewritten in `data/`, where they differ from the workbook: the locations of sources GEM-LOG and SET-A (now "private, first load"), the name of GEM-LOG, the SEI-6119A compatibility conflict's second value and the SEI-6139A base calibre note.
- `check` rejects `disputed` on anything but a fit.
