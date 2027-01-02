# Copilot Instructions: Watch Catalogue

## Purpose

This repository is a curated catalogue of watch movements, with their measurements and history, and the cases and parts that fit them. The catalogue is the CSV files in `data/`, and this repository is the only place it is edited.

Write repository text as plain statements about the work. Leave out personal information, chat history, who asked for or said something, and filler. Reasons for a decision go in an ADR, and each ADR must make sense to someone who opens only that file. Commit messages and pull request text carry no links to AI chats or sessions, and no AI co-author lines.

---

## Data rules

- No guessing. No claim means unknown. Every value comes from a page, document or measurement that was opened, and carries its source. Nothing comes from a model's memory, and there are no placeholder sources.
- Never overwrite or delete a claim or a fit. Add a row. To correct one, set its status to `superseded`, change nothing else in it, and give the reason in `CHANGELOG.md`. Claims that disagree both stay active. `disputed` is for fits only.
- Every `source_id`, `movement_id` and `part_number` used must exist in its own table.
- Record a fact at the level its source names: family, calibre, revision, clone or listing. Do not copy a fit or spec to a sibling calibre unless a source says so.
- Copies of one spec sheet count as one source.
- Link two names only through a confirmed alias (`aliases.csv`, `parts.known_aliases`).
- Check scanned PDF text against the page image. `verified_oem` needs the maker's own document.
- Record verified incompatibilities too.
- Nobody checks their own research. Measurements, fits and anything that could lead to a wrong purchase have every source opened by someone else.
- Data changes only through a pull request, with one batch number and one line in `CHANGELOG.md`. A batch needs no entry in `PROGRESS.md` or `learnings.md`. Never commit `build/`.
- The repository is public. Link to documents; do not commit them. No links to private chats or files, and nothing personal: not what anyone owns, paid or is looking for.

Each fact about the catalogue lives in one place. Other files point to it.

[`docs/loading.md`](../docs/loading.md) is the path researched data takes, with what each word means. Incoming research goes in `research/<backlog item>/`.

---

## Session Start and End

Read `BACKLOG.md` first. At the end of every task except loading a batch, update `BACKLOG.md`, `PROGRESS.md`, and `learnings.md`.

---

## Skills

Skills are sub-agent definitions in `.github/skills/` (git submodule of [davidamitchell/Skills](https://github.com/davidamitchell/Skills)). If the directory is empty, run:

```bash
git submodule update --init .github/skills
```

Load the relevant skill at the start of any task that matches its description. Do not synthesise a substitute.

| Skill | When to use |
|---|---|
| `backlog-manager` | Reading, adding, refining, starting, completing, and archiving items in `BACKLOG.md`. Use when asked to "work the backlog"; it hands items to `backlog-worker`. |
| `backlog-worker` | Executing one ready item handed over by `backlog-manager`. |
| `strategy-author` | Producing strategy (Diagnosis, Guiding Policy, Coherent Actions). Use when the guiding policy or priority stack needs revision. |
| `research` | Investigating unknowns before acting. |
| `swe` | Implementing features and making design decisions. |
| `tdd` | Writing tests before or alongside implementation. |
| `code-review` | Reviewing completed code. Apply at the end of every `backlog-worker` cycle. |
| `data-visualization` | Designing, building, testing or critiquing any chart or exploration view. Produce its design record before code. |
| `remote-client-etiquette` | Any code or review touching outbound HTTP: headers, retries, rate limits, robots.txt, caching. |
| `adversarial-review` | Reviewing plans and results for hidden risks. |
| `peer-reviewer` / `research-reviewer` | Auditing a finished research item before marking it done. |
| `technical-writer` | Writing documentation (`README.md`, `PROGRESS.md`, `learnings.md`, ADRs). |
| `adr` | Recording significant decisions in `docs-adr/`. |
| `feedback` | Evaluating non-code outputs before marking an item done. |

Skills compose: `backlog-worker` orchestrates `swe`, `tdd`, `code-review`, `technical-writer`, and `feedback` as needed. Reviews run in a sub-agent, not in the context that wrote the work.

---

## Skill Chains

Guidance for non-trivial work only; skip for minor config or doc edits.

| Task type | Skill chain |
|---|---|
| Research a topic before acting | `research` → findings → decide |
| Turn research into a plan | `research` → `strategy-author` → `backlog-manager` |
| Work the backlog | `backlog-manager` (refine to `ready`) → `backlog-worker` (execute to `done`) |
| Implement a feature or fix a bug | `swe` → `tdd` → `code-review` (add `remote-client-etiquette` when it makes outbound calls) |
| Review a plan or finished work | `adversarial-review` in a sub-agent → revise the backlog |
| Write or improve documentation | `technical-writer` → `feedback` |
| Write an ADR | `research` (if options are open) → `adr` |

---

## Backlog Mandate

The backlog is `BACKLOG.md` at the repo root. Read it at the start of every session. Items are `W-XXXX` with `status: needing_refinement | ready | active | done | archived`. Use `backlog-manager` to change it and `backlog-worker` to execute it. IDs are sequential and never reused; items are never deleted.

## PROGRESS.md Mandate

Append a dated entry after every meaningful session or PR. Append only. Never edit old entries. Format: `## YYYY-MM-DD: <summary>`, then what changed and why.

## learnings.md Mandate

Records patterns, root causes, and discoveries a future agent should know before touching related work. Read it at the start of each session; append a dated section when something new is learned. `PROGRESS.md` records what was done; `learnings.md` records what was learned.

## CHANGELOG.md Mandate

Record every user-facing change under `## [Unreleased]` ([Keep a Changelog 1.0.0](https://keepachangelog.com/en/1.0.0/)).

## ADR Mandate

Record non-trivial decisions as ADRs in `docs-adr/NNNN-short-title.md` using the `adr` skill, and index them in `docs-adr/README.md`. Required for new dependencies, choosing between viable approaches, new persistent data formats, and changes to build/test/deploy or agent configuration.

---

## Git Workflow

The agent never commits or pushes directly to `main`. Use a feature branch and open a pull request.

Keep one open PR at a time. Continue on its branch and update its description. Do not open a second PR unless the first is merged or the user asks for one.
