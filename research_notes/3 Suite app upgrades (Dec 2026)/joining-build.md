# Joining: build notes (hub only)

File edited: SP/up/hub/index.html (182,020 to 209,214 bytes: +27 KB raw, +7.8 KB gzipped). Nothing published.
Size is over the 15 KB target. Roughly: import, table and undo 11 KB; dates, next step and strip 11 KB; guide text,
styles and wiring 5 KB. If it must shrink, the cheapest cuts are the hash-guarded undo (about 1 KB), the extra dates
on Coming up rows (0.4 KB) and the guide rows (1.2 KB). I did not cut tested features to hit the number.

## Test 0: is there already a way home for edited answers?
No dedicated route. Read one document only (hub `library/run-instructions`, version 16), then deleted the copy.
- No command copies Draft3r `answers` or the Valu3 pack back into hub `drafts`. Commands found: score, go, push,
  review, revise, polish, unpolish, harvest. `review` and `harvest` read hub drafts only.
- Side effect only: `revise` and `polish` read the Draft3r answers (polish also the Valu3 pack) and write the answers
  they change to both places. So a Magic touch or Revise run may carry Draft3r edits across, but only as a by-product,
  for the answers it rewrites, and it changes the text. Part A is needed. The UI does not call it "the manual route".

## What changed (functions)
Part A, new: `planImport(D, pack, r)` (pure: checks, per-answer rows), `pickImport`, `saveImport`, `undoImport`,
`impPanel`, `loadDrafts`, `impLocked`, helpers `tbcN`, `wordsOf`, `tidy`, `hashOf`, `staleOn`, `staleOff`, `dkey`.
Part B, new: `bidFrom(p)`, `bidOf(r)`, `nextStep(r)`, `nextDate`, `nextDays`, `keyDatesOf(ds)`, `openClar(ds)`,
`dAt`, `ahead`, `daysTo`, `dWhen`, `inDays`, `wtText`, `bidLines`, `next14`, `renderNext14`.
Touched: `countdown` (names the next date when it is not the submission deadline), `boardRows` and the board summary
(use `nextDays`), `rowButton` (Next line), `renderBoard`, `loadDetail`, `detailTop`, `detailMid`, `renderComing`,
Start bid handler, `runBid`, `deleteRun`, `cardFor` (two buttons, lock list, panel), guide text, one `<details>` strip.
Clarification fix: `openClar` reads `response_summary` and `response`; the Word draft (line near 1545) reads both too.

## Data fields
Read from `prospects` (must match the Fish3r and sync builder): `clarificationDeadline`, `decisionDeadline`,
`weighting` (object {quality, price, socialValue} or a string), `value`; plus the existing `reference`, `lot`,
`tenderId`. Dates accepted as YYYY-MM-DD, DD/MM/YYYY or ISO date-time. All optional. I do not read `lots`,
`totalValue` or `link` from prospects.
Written by the hub:
- `tenders/<id>.bid` {reference, lot, tenderId, clarificationDeadline, decisionDeadline, value, weighting}: only the
  keys the prospect has; no `bid` key at all when it has none.
- `runs/<id>`: `keyDates` [{label, at, day}] (up to 8, from the matrix dataset), `clarOpen` (number), `editedAt`,
  `editedFrom`, `editUndo`, `outstanding`, and `reviewed: false` after an import (so Review drafts is offered again).
  None of these writes touch `updatedAt`, `job`, `state`, `polishedAt` or the reviewing/revising/polishing/harvesting
  flags, which is what `jobDone` reads.
- `drafts/<id>`: `questions[].draft`, `questions[].review.stale`, `sv.answer`, `sv.review.stale`, `editedAt`,
  `editedFrom`. Every other field is written back as read.
- New collection `draftsprev/<runId>` {runId, at, from, q[{q_ref, draft, stale, to}], sv, editedAt, editedFrom,
  reviewed}: the one-step undo, its own document, holding only the answers that were replaced.

## How to use it
1. Edit answers in Draft3r or Valu3, then export the pack there.
2. On the hub run, press Import edited answers and choose that file.
3. Check the table (words and [TBC] items now and in the file), untick anything you do not want, press Save ticked
   answers. Download draft, the TBC count and Submission copy now use the edited text.
4. Undo import puts the old text back. Predicted scores show "(before edits)" until Review drafts is run again.
5. Each run row shows its next date and a Next line. Next 14 days above the list shows every date coming up.

## Behaviour worth knowing
- A pack is accepted only when `pack.id` equals the run's `packId` or `pack.links.hub` equals the run id. Anything
  else is refused outright (the notes suggested a second press; the task said refuse). A run with no `packId` cannot
  import until packs carry `links.hub`.
- Blank answers in the file are unticked; identical ones cannot be ticked. Over-limit answers import (it is the real
  text) and are flagged; Submission copy then refuses with the count.
- `outstanding` moves by the change in [TBC] count, so anything else the cloud run counted in it is kept.
- Size: the new drafts document is measured before any write and refused over `CHUNK_BYTES` (230,000 bytes).
- Blocked while a job runs: button locked, and re-checked at file choice, before saving and before undo.
- Undo only restores an answer whose text is still what was imported; one changed since is left alone and counted.
- The decision date shows only until the run is drafted. Matrix milestones after the submission deadline are left out.
- Source is taken from the file name: `_social-value_pack.json` means Valu3, otherwise Draft3r.

## Tested (made-up data: Northshire Council, Example Build Ltd)
- `node --check` on both inline scripts: pass.
- Headless Chromium, `node SP/up/jtest/run.js` (fake `window.claude` database, library scripts stubbed empty):
  52 checks pass, 0 fail. Output in SP/up/jtest/out.txt. Covered: page with no database at 1200 and 390 px, no
  console errors; four old runs (drafted, closed, past deadline, stopped) compared with the pristine page on the same
  data: row and detail HTML identical apart from the Next line and the Import button, and no writes to them;
  countdown "2 days / Clarify by 9 Dec" in amber with "Send 2 clarification questions to the buyer by Wed 9 Dec";
  strip of 10 dates across runs and Coming up; unreadable file, non-pack and wrong pack id refused with no writes;
  table rows (TBC 1 to 0, over limit by 3 words, blank unticked, social value, extra Q9 listed); save (text, markup
  `## `, `- `, `TABLE:`, `FIG:`, `[TBC]`, `[E3]`, `[P2]` stored byte for byte, review marked stale, outstanding 3 to
  1, `updatedAt` and `job` untouched); Submission copy refusing on the edited text; undo restoring the document
  exactly; undo skipping a later-changed answer; Valu3 pack with only social value; job starting while the table is
  open; run with a job in progress locked; 294 KB import refused before any write; Start bid with and without the
  new prospect fields. No horizontal scroll at 390 px.
- Not tested: the real database and its access rules; real Draft3r and Valu3 export files (shape taken from their
  bundle code); Download draft and Submission copy file output after an import (the builders are unchanged and the
  libraries were stubbed); Safari.

## Not done
- No editor for the clarification or decision date on the hub; they come from the matrix or Fish3r.
- Download draft does not print "(before edits)" beside a stale evaluator view.
- Readii and Ledg3r link passports; digest.py use of `keyDates` (not my file).

## For the coordinator at publish time
1. Check the hub's database access rules allow the new collection `draftsprev`. If they refuse it, the import stops
   with a plain message and saves nothing (it never saves without the undo copy).
2. No new supporting files. Publish order does not matter: the hub works with or without the new prospect fields.
3. Confirm the other builder writes exactly `clarificationDeadline`, `decisionDeadline`, `weighting`, `value`.
4. Optional run-instruction changes (owner's call): write `links.hub = <runId>` into each pack; have revise and
   polish start from the hub text when `editedAt` is newer than the Draft3r copy, or warn; clear `editUndo` when a
   job rewrites drafts; say whether a cloud run that sets the run document whole should keep `keyDates`.
5. The cloud `outstanding` definition was not confirmed; the hub adjusts it by the change in [TBC] count.
