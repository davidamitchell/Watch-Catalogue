# Loading data

How a researched value gets into `data/` with its source and batch number. The rules on what may be stored are in [`.github/copilot-instructions.md`](../.github/copilot-instructions.md). Columns are in `config/schema.yaml` and allowed words in `config/vocabulary.yaml`.

A load has worked when `python -m src.main check` reports no errors, every passing research row is in `data/`, and someone else can trace any row back to its page. Do not change columns or vocabularies while a load is under way.

## Steps

1. **Request.** It names the backlog item, what it is for, the movements, the fields, the sources that count, what done looks like and where the result goes.
2. **Research.** Results arrive as CSV files in `research/<item>/`, such as `research/W-0002/`, one file per table. Each has that table's columns plus `source_url`, `page_or_section`, `exact_words` (a short phrase from the page), `date_accessed` and `result` (`found`, `not found` or `conflict`). `source_id`, `status` and `batch` may be empty. "Not found" is a good answer. Whoever researches does not edit `data/`.
3. **Source check.** Someone who did not do the research opens the pages and adds `check` and `reason` to each row:
   - `pass`: the page names this exact movement or part and says this. A page about a company passes only for facts about the company.
   - `partly`: say which part the page supports. Only that part is loaded.
   - `fail`: it does not say it, or it is about a sibling variant.
   - `could not open`: the page does not load.

   Every page is opened for measurements, fits and anything else that could lead to a wrong purchase. For history, use and reputation, one page in five is opened, spread across the movements, and the rest are marked `not opened, sample passed`. If any fails, open them all. Opinions and reviews are weighed, not checked.
4. **Register sources.** Look for the page in `data/sources.csv` first. If it is not there, add it with the next free `SRC-` number. Evidence files (PDFs, saved listings) are other people's documents and stay outside the repository, in a private `Sources` folder, named `SRC-XXX_short-name` and never altered once they have a `source_id`. If a page cannot be saved, the exact words in the research file are the record.
5. **Convert.** Write statements in your own words. Use at most two sources for one claim. Sizes are in mm and beat rate in vph. Set confidence from the meanings below. If a value was converted, keep the printed one in the note.
   - Split grouped case references: `6119-6020/6023` is two rows.
   - Check `aliases.csv` and `parts.known_aliases` before adding a movement or part.
   - Keep `part_number` and `known_aliases` as text, so leading zeros stay.
   - Check scanned PDFs against the page image.
   - If a parts list points to a base calibre, note it. Do not copy its parts across.
6. **Add the rows.** Only what passed. Each gets status `active` and the next batch number, such as `L-011` (`movements.csv`, `watches.csv` and `sources.csv` have neither column). The batch number is given at loading and is not the research folder's name.
7. **Check.** Run `python -m src.main format`, then `python -m src.main check`. Fix every error and read every note.
8. **Record and open a pull request.** One line in `CHANGELOG.md`: batch number, rows loaded, rows refused and why.
9. **Compare.** Someone compares the added rows with the research file before the merge.

For five rows or fewer no research file is needed: register any new page, have someone else open it, then do steps 5 to 9.

Read a CSV file as text. A spreadsheet program can turn `011503` into `11503` or `2824-2` into a date.

## When sources disagree

- Load both claims, both active. The built table shows `CONFLICT` if they have the same confidence, and the better evidenced one if they do not.
- Add a row to `conflicts.csv` when the built table would hide the disagreement: the confidence levels differ, or it is not a movement claim (a price, a part size, a fit).
- Do not mark claims `disputed`. That takes them out of the built table. `disputed` is for fits only.

## When a batch is wrong

Find every row with the batch number, set its status to `superseded` and give the reason in `CHANGELOG.md`. Load the corrected rows as a new batch. A movement, source, part or maker row that cannot be superseded is listed in the changelog entry. An unused source does no harm and can stay.

## Reporting and bigger changes

- "Ran it", "opened it" and "checked it" mean exactly that. Say what was not done.
- After a research job, note in the backlog item how many checked rows held up. If more than one in ten fail in two jobs running, give that kind of work to someone else.
- A change to layout or process, or to more than 50 rows, is challenged by a second reviewer before it is made.

## Where things go

| What was found | File in `data/` |
|---|---|
| A movement not yet listed | `movements.csv`, identity columns only |
| A measurement or feature of a movement | `facts.csv` |
| A part and its size. Other measurements of the part go in its notes, with the source | `parts.csv` |
| A part fits, or does not fit, a movement | `compatibility.csv` |
| A part fits a watch case | `case_parts.csv` |
| A company: name, country, city, founding | `makers.csv` |
| What ties a movement to its maker or place, why it was made, dates and events | `history.csv` |
| The first or last year of production | `facts.csv` (`year_from`, `year_to`) and `history.csv` |
| A watch | `watches.csv`, identity columns only |
| A watch's movement, case maker, production years, dating, diameter, water resistance or what its number is called | `watch_facts.csv` |
| Where a part is offered, its price and stock | `part_offers.csv` |
| Another name for it | `aliases.csv` |
| A clone, base or licence link | `relations.csv` |
| A price | `prices.csv` |
| A page selling it | `listings.csv` |
| What owners say | `reputation.csv` |
| A lead on old stock or donor watches | `vintage_signals.csv` |

## What the words mean

Confidence, strongest first:

- `verified_oem`: the maker's own document says it, and that document was opened.
- `measured`: someone measured it, and the measurement is on record.
- `cross_ref`: a parts supplier's cross-reference table.
- `web_research`: any other page that was opened and says it.
- `chat_research`: from an earlier AI chat, page not opened.
- `unverified`: no page behind it.

Identity:

- `movement_id` is the maker prefix plus calibre, with no spaces. `maker_id` is that prefix.
- `family`: the wider group that shares a layout, such as `61xx`. `calibre_group`: the calibre without its revision letter, such as `6119`. `record_level`: family, calibre or revision. `legacy_id`: the number in the first data set. No facts go in `notes`.
- `part_number`: dots and spaces removed, leading zeros kept. Other written forms go in `known_aliases`.
- `source_id`: `SRC-nnn` for sources. `GEM-CAL`, `GEM-LOG`, `GEM-PARTS`, `SET-A`, `SET-C`, `CHAT-NZ` and `CHAT-ST` are data sets from the first load.
- `batch`: `L-000` is the first load, made before these rules, so its rows may have no opened page behind them. Each later load takes the next number.
- `relations.related_to` is a `movement_id`, or plain text for a movement not listed here. `conflicts.source_id` may list several sources separated by `;`.

Values:

- A range is one value, written `low to high`.
- Years are `1982`, or `1950s` for a decade. `year_to` may also be `present`. `date_position` and `crown_position` are a clock number, 1 to 12.
- Yes or no fields take `yes` or `no`, `winding` takes `automatic` or `manual`, and exceptions go in the note.
- `diameter_mm`: casing diameter as the maker prints it, with the overall or bare diameter in the note (an NH35 is measured with its dial holding spacer on). `height_mm`: total height. `stem_height_mm`: from the dial seat down to the centre of the stem.
- `hand_hole_sizes`: hour/minute/second in mm.
- `dial_feet`: how many, foot diameter, then each foot's position in mm from the dial centre, left or right and up or down, with the dial seen from the front and 12 at the top.
