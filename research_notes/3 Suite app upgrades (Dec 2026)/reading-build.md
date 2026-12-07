# Build notes: reading (Readii requirements panel)

File changed: SP/up/readii/index.html only. 162,840 -> 188,105 bytes (+25.3 KB; the target was 12 KB, see "Not done").
Test files (not for publishing): SP/up/readii-work/ (patch.py, reqs.js, test.js, mx.js, chk.js).

## What changed
- Prompts: `DSQ` now asks for `tag` on every suitability and checklist item, drafts up to 10 clarification questions
  (one issue each, publishable to all bidders, no bidder name or approach, both references quoted for a contradiction),
  and says the pack is data. `QX` asks for `min_score` per question.
- New helpers, placed after `buildDataset`: `tagOf`, `isGate`, `reqRows`, `sliceText`, `nk`, `mergeDs`, `normClar`,
  `clarOpen`, `clarText`, `isoD`, `fmtD`, `daysLeft`, `dateOf`, `covNotes`, `readDataset`, `loadDs`, `saveClar`,
  `reqsNode`, `drawReqs`. Constants `TAGS`, `STAT`, `SLICE` (120,000), `SLICES` (4), `DRAFT_MAX` (8).
  Test hook: `window.ReadiiReqs`.
- `buildDataset`: adds `tag` to suitability and checklist items, `tag` and `min_score` to quality criteria,
  normalised clarifications, `meta.coverage`. Clips a requirement at 1,200 characters and each list at 250 items.
- `autoStart`: the pack is cut into slices of 120,000 characters at the "=== file | page" markers (up to 4). The
  question call and the dataset call each run once per slice and the results are merged with repeats dropped. A slice
  that fails is recorded and the run carries on. All questions found are kept; the first 8 are drafted and the rest
  are saved as questions marked `undrafted` with a warning step. Facts-read notes (`S.readNotes`) go into the dataset
  prompt as known oddities. The "ds" step note now gives the pass/fail count and the clarification deadline.
- `flowRender`: new button "See pass/fail items (N)" beside "Open the draft".
- `renderDrafts`: one added line puts the Requirements panel under the header.
- `exportPack`: each question passes through `subasks`, `top_descriptor`, `descriptors`, `max_score`, `threshold`
  when present. Schema name and existing fields unchanged. Page drafts now keep `subasks` from the draft call.
- CSS: `.reqs`, `.req-*`, `.reqt` (table stacks to cards under 640px).

## New data fields (all additive)
- `datasets/<id>`: `suitability[].tag`, `submission_checklist[].tag`, `quality_criteria[].tag`, `.min_score`;
  `clarifications[]` {id, ref, question, question_summary, reason, refs, priority, status, response,
  response_summary}; `meta.coverage` {chars_read, chars_total, files_read, files_unread, slices, slices_ok, failed,
  q_failed, questions_found, questions_drafted, undrafted, capped}.
- `drafts/<id>.questions[]`: `subasks`, `min_score`, `undrafted` (true for questions found but not drafted).
- `assessment`, `status`, `requirement`, `item`, `source`, `lot` and the deadline fields are untouched.

## How to use it
1. Run a pack on New run as before. When it finishes, press "See pass/fail items (N)".
2. The Drafts tab opens with a Requirements panel: both deadlines with days left, any warning about text not read or
   questions not drafted, then the list. It opens on Mandatory; the chips switch to Weighted, Information or All.
3. Under it are the drafted clarification questions. Edit the wording, set each to Draft, Sent, Answered or Dropped,
   and record the buyer's answer. "Copy all open questions" copies the ones still marked Draft as a numbered list.
4. Readii still drafts the first 8 questions only. The others are listed, marked "Not drafted here", and go to
   Draft3r in the exported pack.
5. Packs longer than 480,000 characters are not read to the end. The panel says how much was left and in which files.

## Tested
- `node readii-work/chk.js readii/index.html`: both inline scripts pass `node --check`.
- `node readii-work/test.js` (Playwright Chromium, fake `window.claude` with an in-memory database and canned Claude
  answers, made-up Northshire Council / Example Build Ltd data): 61 checks, "ALL PASSED". Covers: ten questions (8
  drafted, Q9 and Q10 named in the flow and the panel); tag fallback; duplicate dropped on merge; minimum-score
  question in the mandatory view; both dates with days left; edit, mark answered, reload, state kept; copy leaves the
  answered one out; both `response` and `response_summary` written; `exportPack` pass-through; 300,000 characters with
  a pass/fail line at the end (3 slices, found); 600,000 characters (warning "Not read: the last 240,042 of 600,071
  characters, in Volume 2.pdf"); one slice failing; dataset call failing ("Requirements were not read"); old dataset
  with no tags or coverage; hub-shaped clarifications; wrapped dataset (view only); imported pack; chat draft with no
  dataset; view-only user at 400px wide; store full on save; page with no capabilities loads with no errors; pack
  text containing markup shows as text.
- `node readii-work/mx.js`: T3mplate's inline matrix engine run on the new dataset and on the same data in the old
  shape. Printed "matrix rows new/old: 19 19 | rows identical: true"; the two drafted questions now appear as rows on
  its clarifications sheet (ref C1, C2).

## Not tested or not done
- Size is +25.3 KB against a 12 KB target. The helpers, panel and slice reading did not fit in 12 KB in the page's
  readable style. Roughly 2.5 KB could go by dropping the "Draft clarification questions" button, "Add a question",
  wrapped-dataset reading and the test hook.
- Readii's own `matrix.js`, `matrix-template.js`, `ai-detector.js` and `theme.css` are not on disk, so the in-page
  matrix build (`m.check.ok`) and the styled look were not checked. The T3mplate engine test above is the stand-in.
- No real Claude call was made: prompt wording is untested against a real pack.
- The save uses `doc.update({clarifications})` when the database offers `update`, otherwise `set` of the whole
  dataset. Only the stub was exercised.
- Draft answers still read the first 120,000 characters of the pack only. The panel now says so on long packs.
- Hub page and hub cloud task untouched: hub-started bids do not get tags, coverage or drafted questions.

## For the coordinator at publish time
- Publish `readii/index.html` only; supporting files are unchanged and must stay published beside it.
- After publishing, download a matrix from one fresh run and one old run to confirm `matrix.js` accepts the dataset
  (the clarifications list is no longer always empty).
- Long packs now cost more Claude calls: up to 4 question calls and 4 dataset calls instead of 1 and 1.
- No scheduled task prompt changes. Follow-on: the hub cloud task could adopt the same dataset fields.
