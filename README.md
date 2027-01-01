# Watch Catalogue

A curated catalogue of watch movements, with their measurements and history, and the cases and parts that fit them.

**Status:** setup only, no data yet.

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

## Layout

- `data/`: the catalogue (empty)
- `docs/`: reference documentation (empty)
- `config/`: configuration (empty)
- `src/`: package code (empty package)
- `tests/`: pytest
- `docs-adr/`: decision records
- `.github/skills/`: agent skills, a git submodule of [davidamitchell/Skills](https://github.com/davidamitchell/Skills)
- `.github/workflows/`: CI, Copilot setup, and the weekly skills update

## Plan

Work is tracked in [`BACKLOG.md`](BACKLOG.md). Agents follow [`.github/copilot-instructions.md`](.github/copilot-instructions.md). Decisions are in [`docs-adr/`](docs-adr/README.md).
