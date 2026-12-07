# Stage: reading and planning (Readii, plus the hub hand-off)

Files read: SP/up/readii/index.html (1,842 lines, 163 KB), SP/up/hub/index.html (1,958 lines, 182 KB).
Not in SP, so not read: `ai-detector.js`, `jszip.min.js`, `matrix.js` (`window.ReadiiMatrix`),
`matrix-template.js` (`window.READII_TPL`), `theme.css` (script tags at lines 407-410).
Line numbers below are for readii/index.html unless marked "hub".

## 1. What Readii does today

Readii ("Readii Prototype V3") is a go/no-go scorer with a one-press first draft. It is not a requirements reader.
The page itself says so: for a full bid, start on the hub; use Readii "for a quick score on its own" (line 254).
### Screens (tabs, `show(view)` line 779; hash routing 785, 1816)
- New run (`#view-run`, 248): pick client, drop pack, "Score, save and start draft", facts form, result panel.
- Runs (310): table of saved scores (`renderRuns` 1649).
- Drafts (318): saved first drafts per run, word/page meters, AI-writing check, exports (`renderDrafts` 1003).
- Clients (343): Fish3r client cards imported as markdown (`importCards` 1288, `renderClients` 1313).
- Rubric, Brand: score weights and Word styling (`renderRubric` 1672, `applyBrand` 1755).
### How it reads the pack
- Files are parsed locally in the browser: `fileText` (1172) uses pdf.js, mammoth and SheetJS from cdnjs
  (`LIBS` 1160). Every page is marked `=== file | page N ===`. No OCR, so scanned PDFs give empty text.
- Then it calls Claude from the page through the `sample` capability (`window.claude.use("sample")`, 1822).
  Three different prompts, each a single call on a cut of the pack text:
  1. `EXTRACT` (1225), on "Read the pack now" (1243): go/no-go facts only. Keys: ref, title, buyer,
     procedure_type, regions, framework, scope_text, sectors, cpv, value_total, term_years, value_annual,
     deadline (submission only), ai_restriction, ai_source, insurance_min, turnover_min,
     required_accreditations, incumbent, framework_required, contract_start, services_lead/support,
     `evidence` (file and page per key), `notes` (oddities such as conflicting dates). Cut at 180,000
     characters (1251); the cut is reported in a collapsed "Notes from the read".
  2. `QX` (1352), inside `autoStart` (1411): lists scored quality questions {q_ref, title, question,
     weighting, limit_words, limit_pages, sv}. Pack cut at 120,000 characters (1438) and the list is cut to
     the first 8 questions (`.slice(0, 8)`, 1440). Neither cut is shown to the user.
  3. `DSQ` (931), also inside `autoStart` (1444): the "tender dataset" for the compliance matrix. Asks for
     overview, deadlines (milestone names include "Clarification deadline"), suitability items
     {ref, item, requirement (verbatim), assessment: "Pass/Fail|Exclusion|Scored", submission, source},
     submission_checklist {item, notes, submission, status, source}, pricing, clarifications (schema shows an
     empty array and the prompt says nothing about drafting any), issues {area, issue, priority}, lots.
     Same 120,000 character cut.
- Then one draft call per question (`dpPrompt` 1353), an evidence review call, and an optional rewrite call.
  Social value is skipped and left for Valu3 (1460).
### What it stores (page database, wired at 1826-1838)
- `clients/<code>`: Fish3r card markdown `md`, name, flags.
- `runs/<run_id>`: the whole score result (tender facts, gates, parts, verdict, score, confidence, savedAt,
  pack id, override, source "chat" or page). Listener limited to 300.
- `drafts/run-<run_id>`: {run_id, source, status, packId, tender, clientName, client, buyer, createdAt,
  questions[{q_ref, title, question, weighting, limits, draft, gates, gaps, words, pages, ai_score}]}.
  Listener limited to 100.
- `datasets/run-<run_id>`: the dataset from `buildDataset` (932): meta, overview, deadlines, lots,
  quality_criteria, suitability, submission_checklist, pricing, clarifications, issues. Written at 1449. Read
  back only on demand by the two download buttons (1023-1024). There is no listener and no on-screen view.
- `packs/<P-id>`: file list and asset ids when a pack is sent to chat (`#send-pack` handler 1712).
- `config/rubric`, `config/brand`.
- Pack text itself is not stored; it lives in `S.packText` for the session only.
### Hand-offs
- In: Fish3r client cards (markdown import, Clients tab). A chat skill (`/readii`, prompt built by
  `packPrompt` 1709) reads uploaded pack assets and writes runs and drafts back to this page's database.
  `readii.pack.v1` JSON import from Draft3r and Valu3 (`packToDraft` 825).
- Out: `Readii_dataset_<run>.json` download for T3mplate (`saveDatasetFile` 945);
  compliance matrix .xlsx built in the page (`buildMatrix` 951, engine in matrix.js);
  `readii.pack.v1` JSON for Draft3r (`exportPack` 962) which carries questions and drafts only, not the
  dataset, deadlines, suitability items or clarifications; Word exports (`exportWord` 976).
  All hand-offs are file downloads plus plain links (constants at 790). No URL parameters, no shared
  collection: each app has its own database.
- Hub: no data passes from the Readii page to the hub. The hub runs its own bid pipeline through a cloud task
  (`callTrigger`, one call site at hub 1171) which writes hub `runs`, `drafts/<id>` and `datasets/<id>` (wrapped as `dataset`
  or `datasetJson`, `datasetOf` hub 1380). The hub reuses Readii's matrix engine and template
  (`downloadMatrix` hub 1386).
### What the hub already shows (only as far as Readii's stage reaches)
- Board countdown (`countdown` hub 618, `deadlineText` hub 1179) uses `r.deadline` only: the submission date.
- Run detail (`detailMid` hub 805): a section "Matrix dates and clarifications" listing up to 8
  `ds.deadlines` as plain text (no countdown, no "passed" flag) and up to 10 open `ds.clarifications`.
- Word draft opens with "Actions before submission" including "Clarification questions to raise with the
  buyer" (`actionItems` hub 1528, `actionParts` hub 1549).
- Small inconsistency: hub 824 treats a clarification as answered when `response_summary` is filled, hub 1545
  when `response` is filled, and reads `question || question_summary` in one place and
  `question || text` in the other.

## 2. What the research says matters at this stage

1. Bids are thrown out for things that are not about quality: a missing pricing schedule, an unsigned form
   of tender, a missing insurance certificate, an unanswered question, going over a word limit. The bidder
   carries the responsibility for a compliant submission.
   https://www.trackerintelligence.com/resources/procurement-news/common-mistakes-suppliers-make-in-tender-submissions/
   https://www.localgovernmentlawyer.co.uk/procurement-and-contracts/308-procurement-features/16804-rejection-incomplete-bids
2. A failed pass/fail question can properly disqualify a bid where the documents say so, and the courts have
   upheld that. Pass/fail items need to be found and treated as gates before any drafting.
   https://www.mondaq.com/uk/government-contracts-procurement-ppp/674012/do-not-pass-go-pass-fail-questions-and-their-consequences
   https://localgovernmentlawyer.co.uk/procurement-and-contracts/308-procurement-features/37143-pass-fail-questions-and-disqualification
3. Standard practice is to break the documents into single requirements and tag each as mandatory or scored
   on day one ("must" and "shall" are the cue), with a source reference, an owner and where it is answered.
   Teams then use a shorter checklist of returnables for the final pass.
   https://www.responsive.io/blog/proposal-compliance-matrix
   https://loopio.com/?p=186814
4. Clarification questions: ask early, because after the clarification deadline you usually cannot ask at
   all; one issue per question; keep your identity and anything that gives away your bid out of the wording,
   because buyers normally publish every question and answer to all bidders.
   https://clarkslegal.com/insights/articles/clarification-questions-tips/
   https://assets.crowncommercial.gov.uk/wp-content/uploads/RM1557.15-Attachment-2-How-to-tender-v5.0.docx
   https://www.writing-skills.com/knowledge-hub/bids-and-proposals/tender-clarification-questions-guide-with-examples
5. Under the Procurement Act 2023, conditions of participation judge the supplier and are separate from the
   award criteria that judge the tender, and buyers may modify the notice and documents during the tender
   period. A reader therefore needs to keep supplier gates apart from scored questions, and needs a way to
   take in a reissued pack.
   https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/guidance-conditions-of-participation-html
   https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/modifying-a-competitive-procurement-html
(Findings come from search summaries of these pages; the pages were not opened in full.)
## 3. Gaps, ranked

1. Requirements are extracted but never shown. The dataset holds pass/fail items, returnables, dates and
   issues, yet the only way to see them is to download the .xlsx or the JSON. Nothing on the Readii screen
   says "these N items are pass/fail". The run can finish with a draft in hand and no one having looked.
2. Silent cuts. Questions past the 8th are dropped without a word (1440). Pack text past 120,000 characters
   is not read by QX or DSQ, and the user is not told (the 180,000 cut in EXTRACT is at least noted). In a
   multi-file pack the forms and the selection questionnaire often sit in later files, so a pass/fail item
   can be missed with no warning. This undermines any "can't hide" promise unless fixed with it.
3. No clarification drafting. `clarifications` is an empty array in the DSQ schema with no instruction, so
   it comes back empty. `issues` are extracted (area, issue, priority) but not turned into questions.
   EXTRACT's `notes` (conflicting dates and the like) are shown once in a collapsed block and not saved.
4. Clarification deadline is not surfaced. It may be in `deadlines`, but the facts form has only the
   submission deadline (FIELDS 1075), the result panel shows only "due <date>" (1548), and the hub board
   counts down to submission only.
5. No three-way tag. Suitability items carry Pass/Fail, Exclusion or Scored; checklist items carry only
   "Required". There is no "Information" class and no tag on scored questions that have a minimum score.
6. No addendum handling in Readii. A reissued pack means a fresh run; nothing compares old and new. (The hub
   has "Add pack files" and "Mark changed", which re-score but do not list what changed.)
7. The dataset does not travel with the Draft3r pack (`exportPack`), so Draft3r never sees pass/fail items
   or clarifications from a Readii page run.
8. No bid plan (who does what by when). The matrix has an owner column at best; nothing dated on screen.

## 4. Verdict on "Requirement tags and clarification drafts"

Partly there. The data model is most of the way: pass/fail is already an extracted field on suitability
items, the returnables list exists, the clarification deadline has a slot, and the hub already displays
clarifications and puts them in the Word draft. What is missing is everything the user would see in Readii:
no requirements view, no mandatory-first ordering, no drafted questions, no deadline countdown.
Alternatives weighed:
- Compliance checklist export: already exists (the .xlsx matrix and the JSON dataset). Low added value.
- One-page bid plan: useful, but it sits better on the hub, which owns deadlines, the board and the Word
  outputs, and it depends on the same dataset being trustworthy first.
- Addendum tracking: real need (finding 5), but it needs pack text or a requirement list kept from the
  first read to compare against. The recommended upgrade creates that list, so it is the natural next step,
  not the first one.
Recommendation: build the provisional upgrade, narrowed to reuse what is there. Do not add a new
extraction. Extend the DSQ dataset call, show the dataset on screen pass/fail first, draft clarification
questions from the issues, and fix the two silent cuts in the same change, because without that fix the
mandatory-first view gives false comfort.
One limit to state plainly: this improves Readii page runs. Bids started on the hub get their dataset from
the hub's cloud task, which this page change does not touch. Keep the field names the hub already reads so
that the cloud task prompt can adopt the same shape later and the hub's existing section lights up.

## 5. Build outline: "Requirements" panel with pass/fail first, and clarification drafts
### Data (all additive, in `datasets/run-<id>`; rename nothing)
- suitability[] and submission_checklist[]: add `tag`: "Mandatory" | "Weighted" | "Information".
  Derive in code as a fallback so old datasets still work: assessment Pass/Fail or Exclusion -> Mandatory;
  Scored -> Weighted; checklist status "Required" -> Mandatory; anything else -> Information.
  Keep `assessment` and `status` untouched: matrix.js reads them and was not available to check.
- quality_criteria[]: tag Weighted; add optional `min_score` (string, verbatim) so a scored question with a
  pass mark shows in the mandatory view too.
- clarifications[]: {id, question, reason: "gap"|"contradiction"|"missing", refs (file and page of each
  side), priority, status: "draft"|"sent"|"answered"|"dropped", response_summary, response}. Write both
  `response_summary` and `response` when the user records an answer, because the hub checks one name at
  hub 824 and the other at hub 1545. Keep the text in `question` (the hub reads it at both places).
- deadlines[]: unchanged shape. Clarification deadline is the row whose milestone matches /clarif/i.
- meta: add `coverage` {chars_read, chars_total, files_read[], questions_found, questions_drafted}.
### Functions to change
- `DSQ` (931): add to the prompt: tag rule in words ("must", "shall", "pass/fail", "will be excluded" =
  Mandatory); ask for `min_score`; ask for clarifications with the fields above, "one issue per question,
  written so it can be published to all bidders, no bidder name, no detail of the bidder's approach, quote
  the two conflicting references for a contradiction, only where the pack is silent or conflicts, at most
  10". Keep "JSON only" and the lots rules.
- `autoStart` (1411):
  - remove the silent cap: keep extracting all questions; if drafting stays capped at 8 for cost, record the
    rest in the dataset and show a warning step ("12 scored questions found, 8 drafted here").
  - pack longer than 120,000 characters: run DSQ once per 120,000 character slice (split on the
    `=== file | page` markers), merge arrays, drop duplicates by normalised `requirement`/`item` text. Cap
    at 4 slices and say so in `meta.coverage` and in the flow step note if anything is still unread.
  - pass EXTRACT's `notes` (keep them in `S.readNotes` at 1257) into the DSQ call as "known oddities" so
    conflicting dates become clarification drafts.
- `buildDataset` (932): carry `tag`, `min_score`, the new clarification fields and `meta.coverage`.
- `exportPack` (962): leave alone this round. Draft3r's importer rebuilds the pack key by key (draft3r
  line 81) and would drop extra blocks.
### Functions to add
- `tagOf(item, kind)`: the fallback tag rule above.
- `reqRows(ds)`: flattens suitability, submission_checklist and quality_criteria into
  {tag, ref, text, source, lot, kind} rows, sorted Mandatory, Weighted, Information.
- `renderReqs(d, ds)`: a "Requirements" block in the Drafts detail, placed directly under the header
  (`box.appendChild(head)`, about line 1030), above the question list. Contents:
  1. Date strip: submission deadline and clarification deadline, each with days left; "passed" in the late
     style; "not stated in the pack" when missing (never guess a date).
  2. Coverage line when `meta.coverage` shows a cut or undrafted questions. Warning style, not collapsed.
  3. Filter chips: Mandatory (default) | Weighted | Information | All, each with a count.
  4. Table: tag, ref, requirement (verbatim, clipped with expand), source, lot. On small screens stack to
     cards; no horizontal page scroll.
  5. Clarifications: list of drafts with reason and refs, editable text, status select, "Copy all open
     questions" (plain numbered text for the buyer's portal) and a response box. Saves with
     `S.db.doc("datasets/" + d.run_id).update({clarifications: [...]})`, editors only (`S.canEdit`).
- Load the dataset when a draft is selected: a one-off `S.db.doc("datasets/" + id).get()` cached in
  `S.dsCache[id]`, since there is no listener on `datasets`. Refresh the cache after a save.
- Flow panel (`flowRender` 1380): add a button "See pass/fail items (N)" beside "Open the draft", and put
  the count and the clarification deadline in the "ds" step note at 1449.
### Edge cases
- Old datasets with no `tag`: fallback rule; clarifications empty -> show "None drafted for this run" with a
  "Draft clarification questions" button only if the pack text is still in memory (`S.packText`); pack text
  is not stored, so after a reload say "Run the pack again to draft questions".
- Imported `readii.pack.v1` drafts (`d.source === "pack"`) have no dataset: hide the block, show one line.
- DSQ call fails (existing fallback at 1451 builds a questions-only dataset): show "Requirements were not
  read: only the scored questions are listed" rather than an empty mandatory list that looks like a pass.
- Zero mandatory items found: say "No pass/fail items were found in the text read", plus the coverage line.
  Never show a green tick.
- Clarification deadline passed: show the drafts anyway, marked "deadline passed on <date>".
- Dates the model returns in the wrong form: show the raw string, no countdown.
- Multi-lot packs: show the lot column only when `ds.lots` has more than one entry.
- Model text goes in with `textContent` only (the page already builds DOM with `el()`); keep that.
- View-only users: read the panel, no edit controls.
### Test with made-up data
- Paste a made-up ITT into "Paste text instead" with: a clarification deadline, a submission deadline, two
  pass/fail items using "must" and "will be excluded", one insurance minimum, three returnable forms, ten
  scored questions (one with a minimum score), a word limit stated as 500 in one place and 750 in another,
  and a referenced appendix that is not included. Expect: pass/fail items first, ten questions listed with a
  warning that eight were drafted, a contradiction question quoting both limits, a missing-document question
  for the appendix, both dates with days left.
- Paste 300,000 characters of filler with a pass/fail line at the very end. Expect it to be found, or a
  coverage warning naming the unread part. Never neither.
- Open a draft saved before the change: block renders from the fallback rule, no errors.
- Download the matrix from the new dataset: `m.check.ok` still true, row counts unchanged.
- Edit a question, mark one answered, reload: state kept; "Copy all open questions" leaves it out.
- With made-up data in a hub-shaped dataset, confirm the field names read correctly at hub 824 and hub 1545.
### Must not break
- `buildMatrix` and the matrix check (matrix.js not seen: add fields only, keep `assessment`, `status`,
  `requirement`, `item`, `source`, `lot`, `deadlines[].milestone/date/time/status` as they are).
- `saveDatasetFile` JSON read by T3mplate ("or use a dataset you already have"): extra keys only.
- The one-press flow order and its step ids (`flowSet` ids score, read, send, save, qs, ds, mx, q<ref>,
  store); `F.retryQ`; the no-go stop that saves nothing.
- `exportPack` schema `readii.pack.v1`; Word exports; the chat skill's writes to runs and drafts.
- The hub's `datasetOf` reading and "Matrix dates and clarifications" section.
### Size, cost and database limits seen
- Page is 163 KB before supporting files; the panel is roughly 6-9 KB of JS and CSS. No concern.
- Claude calls per run today: 1 (facts) + 1 (questions) + 1 (dataset) + 2-3 per question. Chunked dataset
  reads add up to 3 calls on long packs; `rate_limited` is already handled in the catch at 1510, but a
  chunk that fails must mark coverage as partial, not stop the run.
- The dataset is one database document. The per-document size limit is not stated in the page; the hub
  chunks long text across documents (`chunks`, hub 1341, `CHUNK_BYTES`), which suggests a limit exists.
  Keep verbatim requirement text clipped (for example 1,200 characters per item) and cap items at about 250.
- `quota_exceeded` is handled for runs (1645) and the flow (1510); the new update call needs the same
  message.
### Follow-ons (not this round)
- Hub cloud task adopts the same dataset fields; clarification deadline chip on the hub board; hub 824 and
  hub 1545 agree on field names.
- Addendum tracking: compare a reissued pack against the saved requirement list and dates.
- Carry the dataset in the Draft3r pack so pass/fail items show beside the answers.
