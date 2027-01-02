# Watch Catalogue

A curated catalogue of watch movements, with their measurements and history, and the cases and parts that fit them. It is for judging what fits what, and for checking listings, starting with vintage divers from smaller makers that use widely used movements.

**Status:** this repository is the live catalogue. The Google workbook it came from is frozen. How data gets in is in [`docs/loading.md`](docs/loading.md).

## Setup

Clone with the skills submodule, then use the Makefile (Python 3.12):

```bash
git clone --recurse-submodules https://github.com/davidamitchell/Watch-Catalogue.git
cd Watch-Catalogue
make dev-install
make check       # ruff lint and format check
make typecheck   # mypy
make test        # pytest
```

## The data

A claim is one value for one movement, such as its height or the year it first appeared, with its source and how far that source is trusted (its confidence). Claims are in `data/facts.csv`.

```bash
python -m src.main check    # errors and notes, also run on every pull request
python -m src.main build    # writes build/movements.csv, one row per movement
python -m src.main format   # sorts the rows of each file
python -m src.main lookup SEI-6119C        # parts recorded for a movement
python -m src.main lookup --part 401615    # movements recorded for a part
```

In the built table a value comes from the claim with the strongest confidence. `CONFLICT` means the strongest claims disagree, and `unknown` means there is no claim.

## Layout

- `data/`: one CSV file per table
- `docs/`: how data is loaded, and the load history before the move
- `research/`: research as received, before checking, one folder per backlog item
- `config/`: table columns and allowed words
- `src/`: sorts, checks and builds the tables
- `tools/`: one-off scripts that copy the workbook and compare the copy with it
- `tests/`: pytest
- `docs-adr/`: decision records
- `.github/skills/`: agent skills, a git submodule of [davidamitchell/Skills](https://github.com/davidamitchell/Skills)
- `.github/workflows/`: CI, Copilot setup, and the weekly skills update

## Plan

Work is tracked in [`BACKLOG.md`](BACKLOG.md). Agents follow [`.github/copilot-instructions.md`](.github/copilot-instructions.md). Decisions are in [`docs-adr/`](docs-adr/README.md).
