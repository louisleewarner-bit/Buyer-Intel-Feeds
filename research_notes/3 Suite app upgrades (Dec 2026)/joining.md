# Stage: JOINING IT ALL UP (the Hub, and every hand-off between apps)

Read-only audit of page code. SP = the scratchpad folder. Line numbers are for the files named in the brief.
Draft3r and Valu3 are minified React bundles (144 and 128 very long lines), so search strings are given for them.
The hub's run instructions (hub database, `library/run-instructions`) were not read; anything they do is inferred
from what the hub page sends and shows, and is marked "inferred".

## 1. What exists today

### Hub (SP/up/hub/index.html, 182 KB, 1,958 lines)
Screens: tool cards (lines 376 to 397), Coming up list (`renderComing`, 1262), New run panel (client picker, drop zone,
`runBid`, 1353), Runs board in list or column view (`renderBoard`, 671; groups Needs you / Running / Drafted / Closed,
`groupOf`, 629), run detail (`cardFor`, 1692; `detailTop`, 717; `noticePanel`, 734; `detailMid`, 805), guide.

Collections (all in the hub's own database, live listeners at lines 1922 to 1948):
- `clients` {code, name}: filled by the "Refresh clients" cloud task (`CLIENTS_TRIGGER`, line 507).
- `prospects` {title, buyer, client, clientName, deadline, stage, stageLabel, reference, lot, url, tenderId,
  deadlineSet, deadlineSetAt}: written by the scheduled sync from Fish3r's pipeline (prospect_sync.py lines 62 to 68).
- `tenders` {id T-yymmdd-hhmmss, client, clientName, files[], state, prospectId, deadline, noticeUrl, title, buyer,
  noticeOnly} written by `runBid` (1367 to 1369); `tendertext` holds the pack text in 180,000 character parts.
- `runs` {tender, client, clientName, tenderId, state, stages{score, matrix, draft3r, valu3}, verdict, score,
  deadline, packId, notice{ref, status, weighting, history}, intel, outstanding, predicted, job, submittedAt,
  outcome, award, error}: written by the cloud run; patched by the page (`patchRun`, 1231).
- `datasets/<runId>` (matrix dataset: overview, deadlines[], lots, quality_criteria, clarifications[]),
  `drafts/<runId>` {title, questions[{q_ref, title, draft, limit_words, gaps, review}], sv{q_ref, answer, gaps},
  reviewSummary}: written by the cloud run; read by `loadDetail` (707), `downloadMatrix` (1386), `downloadDraft`
  (1642), `downloadSubmission` (1623).
- `clientevidence`, `brands`, `library` (lessons, answer passages, run-instructions), `harvest`, `dismissed`.

How work leaves the hub:
- Cloud task: `callTrigger(TRIGGER, "<command>: <id>")` (558). Commands in `JOB_RE` (534): score, go, push, review,
  revise, polish, unpolish, harvest. This is the only route that writes into other apps' databases.
- Links: stage rows link to Readii (no hash), and to Draft3r and Valu3 with `#<packId>` (1718). Coming up links to
  the notice URL and to Fish3r with no hash (1321). The Ledg3r line links to Ledg3r with no buyer (1709), though
  Ledg3r accepts `#<tab>?q=<text>` (`tabFromHash`, Ledg3r line 4872).
- Files: Download matrix, Download draft, Evidence request, Submission copy (Word and Excel, built in the page).
- Back to Fish3r: a changed Coming up date (`deadlineSet`, 1329) and Mark submitted or Record outcome flow to the
  pipeline through prospect_sync.py (lines 70 to 80 and 88 to 103). Award notices flow back onto the run (`award`).

### Hand-off code in the other apps
- Fish3r (SP/work-fish3r/publish.html). The tender record (`blankTender`, 1416) already holds almost every bid
  fact: title, buyer, reference, link, portal, lot, lots[], deadline, clarificationDeadline, decisionDeadline,
  weighting{quality, price, socialValue}, totalValue, qualityQuestions, clarifications[]. The pipeline entry written
  by `trackBase` (2778) keeps only tenderId, clientId, tenderTitle, clientName, buyer, reference, deadline, lot,
  verdict, score. Hash handling opens a tab only (8463). Cloud check results arrive in `inbox` (7298, 7443).
- Readii (SP/up/readii/index.html). Manual route: pick client, drop pack, 22 fact fields (`FIELDS`, about 1075 to 1094;
  `fillFacts`, 1123; `readFacts`, 1134), typed or read by AI. No field for clarification deadline, weightings or
  lots. Own collections `runs`, `drafts`, `datasets`, `packs`, `clients`, `config`. Hash selects a view only (785,
  1816). Out: `saveDatasetFile` (945, a JSON file for T3mplate), `exportPack` (962, a `readii.pack.v1` file for
  Draft3r), `packPrompt` and Copy prompt (1709, 1741; a chat prompt on the clipboard). In: `packToDraft` (825)
  imports a pack file from Draft3r or Valu3; client cards arrive as Fish3r .md files (722, 1296).
  The page itself says "For a full bid, start it on the T3nder hub instead" (254).
- T3mplate (SP/up/t3mplate/index.html). No database. Takes a dataset .json or .xlsx file (246) and saves a workbook.
- Draft3r (search `function m(e){if(!e||"object"!=typeof e)` for the pack reader, `location.hash.slice(1)` for the
  hash, `Start a blank pack` for the manual form, `Export pack for Readii or Valu3` for export). Collections
  `packs` and `answers` (answer id `<packId>__<q_ref>`). Pack shape `readii.pack.v1`: {id, tender{title, ref,
  buyer, brief, wordsPerPage, deadline}, client{code, name, others}, questions[{q_ref, title, question, weighting,
  limit_words, limit_pages, sv}], evidence, decisions, allowTerms, answers, sv, links}. Unknown `tender` and `links`
  fields survive import and export because the reader spreads them.
- Valu3 (same bundle family; search `__hs`, `Hand over`, `_social-value_pack.json`). Own `packs` collection. Export
  pack and "Hand over to Draft3r" save a pack file and open Draft3r.
- Ledg3r: no bid hand-off code beyond the nav; buyer intel reaches Fish3r leads and hub runs (`intel`) by cloud.
- Scheduled sync (prospect_sync.py, cloud_run.py): Fish3r pipeline to hub prospects; hub run state to pipeline
  stage; award to run. Weekdays 07:23, 12:23, 17:23. The morning digest (digest.py) reads hub runs, prospects and
  tenders and uses the submission deadline only.

### One bid, step by step: carried or re-entered
| Step | Carried automatically | Done or re-entered by hand |
|---|---|---|
| 1. Fish3r lead screened and tracked | Notice fields read by Fish3r; pipeline entry made | Tick the client; fill what the notice lacks |
| 2. Fish3r to hub Coming up | 11 fields by the scheduled sync (up to about five hours' wait) | Nothing. Lost on the way: clarification and decision deadlines, weightings, lots, value, clarification questions |
| 3. Start bid on the hub | Client chosen; title, buyer, deadline, notice URL copied to the tender (1304, 1369) | Download the pack from the buyer's portal and drop it in. `reference`, `lot` and Fish3r's `tenderId` are in the prospect but not copied (1304) |
| 4. Score (Readii stage) | Cloud run reads the pack and the client card; verdict, score, deadline, notice ref and weighting land on the run | Mark the notice live; correct the deadline if wrong |
| 5. Go: matrix, drafts, social value | Cloud run writes the hub dataset and drafts and (inferred) copies into Readii, Draft3r `packs` and Valu3 `packs`; links open the same pack by `#packId` | Press Go. Nothing retyped |
| 6. Clarifications | Questions listed in run detail and in Download draft | Copy them into the buyer's portal by hand. The clarification deadline is shown only as one line inside run detail (`detailMid`, 823) |
| 7. Evidence from the client | Evidence request Word file; Add client evidence and Revise | Email the file; paste or drop the reply |
| 8. Edit answers in Draft3r or Valu3 | Pack already there | Edits stay in Draft3r's and Valu3's own databases. Draft3r to Valu3 and back is a file saved and imported each way |
| 9. Submission copy on the hub | Built from the hub's `drafts/<runId>` | If answers were edited in Draft3r or Valu3, the hub copy is the old text: the user must copy the edits back by hand, or work only in Word |
| 10. Mark submitted, outcome | Flows to Fish3r by sync; award notice flows back | Type the buyer's scores and feedback |
Manual route (Readii New run, then T3mplate, Draft3r, Valu3 by file): every hop is a download and an import, and the
22 Readii facts are typed or re-read by AI even when Fish3r already holds them.

## 2. What the research says matters at this stage
1. Deadlines are absolute. A tender 26 minutes late was properly rejected, and courts rarely let a buyer waive a
   stated deadline. https://cms.law/en/gbr/legal-updates/twenty-six-minutes-late-tender-was-properly-rejected
2. Responsibility for a complete, compliant bid sits with the bidder; a blank mandatory form or a missing answer is
   enough to reject. https://www.localgovernmentlawyer.co.uk/procurement-and-contracts/308-procurement-features/16802-mandatory-really-does-mean-mandatory
3. Usual non-compliance causes are plain ones: not answering every question, going over the word limit, wrong
   format, late. (Wiki-level source.) https://www.designingbuildings.co.uk/wiki/Talk:Non-compliant%20tender
4. Buyers may change a live procurement, including its dates, under section 31 of the Procurement Act 2023, and
   must tell suppliers; the bidder still has to pick the change up and move its own plan.
   https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/modifying-a-competitive-procurement-html
5. Good practice is one source of truth built in the first two days and used to submission, so late reviews do not
   find missing content. (Vendor source, no independent figures.) https://www.forgent.ai/resources/glossary/compliance-matrix
6. Plan backwards from the due date, keep about a fifth of the time for final review and production, and treat
   review dates as fixed. (Training slides.) https://www.slideshare.net/slideshow/proiposal-schedule-development/17376900
No independent figures were found on the cost of re-keying between tools.

## 3. Gaps, ranked
1. No way home for edited answers. The hub guide says "Open Draft3r and Valu3 from the links beside the finished
   stages to edit the answers" (line 415), and Submission copy says "Fill these in Draft3r" (1631), but Submission
   copy, Download draft, the TBC count and the word-limit check all read the hub's own `drafts/<runId>`. No page
   code and no scheduled script moves Draft3r or Valu3 edits back (cloud_run.py only reads Fish3r, hub and Ledg3r).
   Result: the final check can pass or fail on text nobody is working on, and the submitted Word file can be the
   old draft. Not confirmed against the run instructions; a five-minute test settles it (section 5, test 0).
2. Only one date travels. Fish3r holds the clarification deadline, the internal decision date and the weightings
   before any pack arrives, but the sync carries only the submission deadline. The hub's countdown, board filter,
   Coming up list and morning digest all use the submission deadline alone. Dataset milestones show only inside
   one run's detail.
3. Next action is implied, not said. The board groups runs under "Needs you" and picks a primary button (1820),
   but no line says what is needed and by when, and there is no single list across runs and prospects.
4. Small drops on the way: `reference`, `lot` and Fish3r `tenderId` are not copied at Start bid (1304); the Readii
   link has no run in it; the Ledg3r link has no buyer; the Fish3r link has no tender.
5. Draft3r and Valu3 swap files by hand, and each keeps its own copy of the pack.
6. The manual route retypes facts Fish3r already has. Low priority: the hub route is the intended one.

## 4. Verdict on "One bid record"
Partly there. On the hub route the facts are already extracted once (by the cloud run, from the pack) and carried
to Readii, Draft3r and Valu3 without retyping, and the hub already shows each run's stage, countdown and TBC count.
What is missing is the return leg (gap 1), the dates other than submission (gap 2) and a stated next action (gap 3).

How facts can be carried when each page has only its own database:
| Carrier | Good for | Reliability | Cost | What the receiver must add |
|---|---|---|---|---|
| Cloud task (already used) | Bulk content: packs, drafts, datasets; any write into another app | High once written; arrives minutes later; needs the run instructions or sync script changed | A cloud session per use; the scheduled sync is already paid for | Nothing for storage. Draft3r and Valu3 keep unknown `tender` and `links` fields, so header fields can ride in the pack today |
| Link passport (`#...` on the link) | A small header: ids, dates, weightings, question refs with limits. Not answer text | Instant and free, but a snapshot, one way, and lost if the user opens the app from the nav instead | Free | A hash parser and a merge. Draft3r and Valu3 treat the whole hash as a pack id, so they must learn `#<packId>&bid=<data>` before the hub sends it, or pack selection breaks. Both are minified bundles, so each patch is fiddly |
| JSON file (already used: `readii.pack.v1`, Readii dataset) | Full content in either direction, including answers | Deterministic and checkable, but two manual steps and the wrong file can be picked | Free | An import with an id check. Draft3r, Valu3 and Readii already have one; the hub has none |
Most reliable and cheapest, by direction:
- Fish3r to hub: the scheduled sync. Add fields to the pipeline entry and to `KEYS`; no new runs, no new cost.
- Hub to Draft3r and Valu3: keep the cloud-written pack plus `#packId`. Extra header fields should ride inside
  `pack.tender` and `pack.links.hub`, written by the run, not in the link. A link passport is worth adding only
  for Readii and Ledg3r, where a plain hash is free to use (`#runs?run=<id>`, `#buyers?q=<buyer>`).
- Draft3r and Valu3 to hub: a pack file imported on the hub now (free, testable); a `pull: <runId>` cloud command
  later if the two clicks prove tiresome.

Alternatives considered: a deadline timeline and a "what's next" list are both worth having, cost little, and fall
out of the same header (section 5, part B). On their own they do not fix the stale Submission copy.

Recommendation, one upgrade: **the round-trip bid record**. The hub run becomes the one record: (A) edited answers
come home from Draft3r and Valu3 by pack import, so the final checks and the Submission copy run on the real text;
(B) the run carries a bid header with every key date from Fish3r onwards, shown on each row as the next date and
the next action. A is the part worth most; if only one part is built, build A.

## 5. Build outline

### Part A: bring edits home (hub only)
- UI: in run detail, next to "Add client evidence" (button row built from line 1721 onward), add "Import edited
  answers" (file input, .json). Show it when `r.state === "done"`, drafts exist and `!jobActive(r)`.
- New `importPack(r, file)`:
  1. Parse; require `schema === "readii.pack.v1"` and `questions` to be a list (same messages as Readii line 826).
  2. Match the bid: accept when `pack.id === r.packId` or `pack.links.hub === r.id`. Otherwise show both titles and
     ask for a second press, in the page's existing armed-button style (`pushArm`, 1730).
  3. Load `drafts/<runId>`. For each hub question find `pack.answers[q_ref].draft`; for social value use
     `pack.sv.answer` when `pack.sv.q_ref` matches `d.sv.q_ref`.
  4. Show a table before saving: question, hub words, file words against the limit, TBC before and after, a tick
     per row (default ticked where the text differs). List q_refs in the file that the hub lacks, and the reverse.
  5. On Save: copy the current doc to `draftsprev/<runId>` (one-step undo), then update `drafts/<runId>` with the
     new `draft` and `sv.answer`, `editedAt`, `editedFrom` ("Draft3r" or "Valu3"), and `review.stale = true` on each
     changed question. Then `patchRun(r.id, {outstanding: <TBC count>, editedAt})`.
- `detailMid` (805): show "edited in Draft3r, 7 Dec" under the Drafts heading, and "(before edits)" beside a stale
  predicted score. Add "Undo import" while `draftsprev/<runId>` exists.
- Guide: one row in the buttons table (near line 449) and correct line 415 to say edits must be imported.
- Optional run-instruction change (owner only): write `links.hub = <runId>` into each pack, and have revise and
  Magic touch warn when `editedAt` is newer than the pack copy they would overwrite.
- Edge cases: a pack from another bid; a question renumbered; an empty draft in the file (never overwrite text with
  nothing unless ticked by hand); Draft3r markup (`## `, `- `, `TABLE:`, `FIG:`, `[TBC ...]`, `[E3]` tags) must pass
  through `bodyText` (1430) and `stripRefs` unchanged, so test each; a Valu3 pack that holds only `sv`; a job
  starting during import (re-check `jobActive` just before saving).
- Must not break: the job lock. `jobDone` (536) compares `updatedAt` with `job.fromUpdated`, so the import must
  never write `updatedAt`. Leave `clearFinishedJobs`, `downloadSubmission` and the Evidence request alone.

### Part B: bid header, next date and next action (Fish3r one line, sync script, hub)
- Fish3r `trackBase` (2778): add `clarificationDeadline`, `decisionDeadline`, `weighting`, `totalValue`, `link`,
  and `lots` to `base`. The date-change path at line 4880 should patch the same fields when the tender changes.
- prospect_sync.py: add `clarificationDeadline`, `decisionDeadline`, `weighting`, `value` to `want` (65 to 68) and
  to `KEYS` (18). All short strings or small objects.
- Hub `renderComing` (1304): keep `reference`, `lot`, `tenderId` and the new fields in `pendingProspect`; `runBid`
  (1369) writes them to the tender doc under `bid: {...}`.
- New pure `bidOf(r)`: joins the run, its tender (`tenders.find`, as `noticeOf` does at 589) and the cached dataset
  into {ref, lot, buyer, weighting, dates[{label, at, source}]}. Sources in order: hub edit, dataset, Fish3r.
- In `loadDetail` (707), once a dataset is read, save up to eight dated milestones to the run as `keyDates` (one
  small update, skipped while a job is active) so the board can show them without loading every dataset.
- New `nextStep(r)` returning {text, due}: stuck: "Reset"; failed: "Read the error and run again"; awaiting-go:
  "Decide go or no-go"; stopped: "Push past or archive"; notice unchecked: "Check the notice"; clarification
  deadline ahead and open questions: "Send n clarification questions by <date>"; `outstanding > 0`: "Chase n
  evidence items"; drafted and clean: "Download the submission copy"; deadline passed and not submitted: "Mark
  submitted"; award present and no outcome: "Record outcome". Reuse the order already in `PRIMARY` (1820).
- UI: `rowButton` (655) gains a third meta line "Next: <text> · <label> <date>"; `countdown` (618) counts to the
  nearest future key date and names it; `fDue` filtering (643) uses the same date. Above the board, a "Next 14
  days" strip lists every dated item from live runs and Coming up prospects in date order.
- digest.py: use `keyDates` and the prospect clarification deadline as well as `deadline` (lines 76 to 107).
- Later, and only if wanted: Readii opens `#runs?run=<id>` from the hub link (Readii lines 785 and 1816); the
  Ledg3r link becomes `#<buyers tab>?q=<buyer>` (Ledg3r line 4872 already reads it).

### Testing with made-up data
0. First, confirm gap 1: on a made-up finished run, change one answer in Draft3r, wait for the next sync, reload
   the hub. If Words and TBC in run detail do not change, part A is needed.
1. Part A: export the made-up pack from Draft3r after (a) filling a TBC, (b) pushing one answer over its limit,
   (c) blanking one answer. Import on the hub: (a) drops the TBC count, (b) is refused by Submission copy with the
   word count, (c) is unticked by default. Import a pack from a different made-up bid: it must ask twice. Undo
   restores the old text. Start Magic touch, then try to import: refused while the job runs.
2. Part B: run prospect_sync.py on folders of made-up JSON (one pipeline entry with all new fields, one without)
   and check `plan.json`; old entries must still sync. On the hub, a run with a clarification date in two days and
   a submission date in ten shows "Clarifications close, 2 days" in amber and the matching next step.

### Limits seen
- Page size: hub is 182 KB; both parts add perhaps 8 to 10 KB. Fish3r is 798 KB, so keep its change to one line.
- Documents: the hub splits text at 230,000 bytes per document (`CHUNK_BYTES`, 516), which suggests a ceiling near
  256 KB. A `drafts` doc with a dozen long answers plus reviews is well inside that, but the undo copy must be its
  own document, not a field. Keep `keyDates` to eight short entries.
- A link passport should stay under about 1,500 characters: enough for dates, weightings and 20 question refs with
  limits, never for question or answer text.
- Sync writes go in batches of at most 50 with version checks (cloud_run.py); new fields add no extra writes
  except one rewrite of each open prospect on the first run after the change.
