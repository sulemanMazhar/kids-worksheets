# Handoff log

## 2026-12-18 · Sapphire Set Y

- Added a 50-question Year 3 arithmetic worksheet by reusing the Set X template; linked it from the worksheet home page. Existing sets and marking behaviour are unchanged.
- Verified every answer and per-position grading offset, question counts, grid alignment, homepage link, phone-width fit, and saving answers across reloads. `git diff --check` passed.
- Built by Hermes CEO. Independent Codex CLI review: **APPROVE**.

## 2026-12-20 · Printable Sapphire Z, AA and Football & Cricket P

- Added three one-page A4 printable PDFs in `printable/`: Sapphire Z and AA (7-year-old, 44 questions each, column-method + and − for carrying/borrowing practice) and Football & Cricket P (5-year-old).
- Added `TRACKING.md` (every set, results, printable answer keys) and the generator scripts in `scripts/`. Linked the PDFs from the home page under "Printable".
- Named Z/AA because online Set Y already existed. Built by Claude.

## 2026-12-20 · Printable Little Garden A

- Added a one-page printable sheet for the 2-year-old: `printable/Little_Garden_Set_A.pdf` (dotted paths, colour a sun and heart, count 1–3, sticker circles), its generator `scripts/garden_print.py`, a TRACKING.md row and a home-page link. Built by Claude.

## 2026-12-20 · Printable Football & Cricket Q

- Added `printable/Football_Cricket_Set_Q.pdf` for the 5-year-old (words boot, cup, stump, throw; counting; "I won a cup."; drawing). `scripts/football_print.py` now holds each set's content in a SETS table and puts the count boxes under the pictures. TRACKING.md and home page updated. Built by Claude.

## 2026-12-22 · Online Sapphire Set AB and home page by child

- Added `set-ab/`: 3-digit column + and − with a box per digit and a carry/borrow row that earns its own mark, plus ÷, ×, missing number and a 3×3 grid (51 marks). Built from `scripts/online_column_template.html` by `scripts/online_column_gen.py`; the PIN comes from an environment variable.
- Home page now groups every sheet by child; Set AB links back to it. Existing sets are unchanged.
- Tested at 360px with a dummy-PIN copy: full marks, missing carries, wrong PIN, retry, reload, every home link. GPT-6 Astra review found a stale finish time after reload; fixed in Set AB. Built by Hermes CEO.

## 2026-12-22 · Online Sapphire Set AC (Year 4)

- Added `set-ac/`, 52 marks, easy to medium Year 4, and a Year 4 group on the home page. The column template now handles 3- or 4-digit sums, and `scripts/online_column_gen.py` takes the set letter. `set-ab/` is unchanged.
- Tested marking at 360px with dummy-PIN copies of AB and AC. Independent GPT-6 Astra review. Built by Hermes CEO.

## 2026-12-25 · Online Sapphire Sets AD (Year 3) and AE (Year 4)

- Added `set-ad/` (51 marks) and `set-ae/` (58 marks). Column sums are 2-digit only because 3-digit columns were too difficult. Template and existing sets unchanged.
- Tested marking at 360px with dummy-PIN copies. GPT-6 Astra approved the first draft; the harder addition was added afterwards and checked by script only. Built by Hermes CEO.

## 2026-12-25 · Online Sapphire Set AF

- Added `set-af/` (46 marks): carrying practice after slips on 47 + 36 and 76 + 19, with harder × and ÷. Template and existing sets unchanged.
- Tested marking at 360px with a dummy-PIN copy. Built by Hermes CEO.

## 2026-12-29 · Online Sapphire Sets AG (Year 3) and AH (Year 4)

- Added `set-ag/` (44 marks) and `set-ah/` (48 marks) with no column layout, as requested. The template heading line is now set per sheet; existing sets are unchanged.
- Tested marking at 360px with dummy-PIN copies. Built by Hermes CEO.

## 2026-12-29 · Results capture

- `results.js` saves every marked online sheet in this browser's localStorage (`dd-results`): score, time, topic totals and wrong answers. `results/` shows weak spots from first tries and shares results as text. No server, and no results are stored in this repo.
- All ten online sets and both templates call `DD.save` when marked. Questions, marking and saved answers are unchanged. Built by Hermes CEO.
- Each result is also posted to a private Google Form (write-only, no key, no name). Unsent results retry on the next visit. Local copies of the site do not post.
