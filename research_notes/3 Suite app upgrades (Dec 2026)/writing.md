# Stage: WRITING ANSWERS (Draft3r, with T3mplate and Valu3 hand-offs)
Audit date 2026-12-07. Read-only. Page code only; no database was read.
Finding the code: Draft3r is a minified React bundle, so "line numbers" are very long lines. Use the search strings given.
File: SP/up/draft3r/index.html (402 KB, 144 lines). App code sits at the tail of line 81 and in lines 82 to 141.

## 1. What the apps do today

### Draft3r screens
- Header: pack picker (`X`), tabs "Questions" and "Gaps (n)", Import pack (`G`), "Matrix (.xlsx)", Export, New pack (line 141).
- Questions view (line 141): left list of questions with six progress pips; right side has the question panel, the
  six-step rail (`W`, line 102), the active step panel, then a "Draft" textarea beside "Preview in the submission font" (`H`).
- Six steps, defined in array `p` (line 81, search `key:"grill"`): Grill, Plan, Draft, Clean, Visuals, Check.
  - Grill `ee` (line 102/105): "Ask Claude for open decisions", returns JSON `[{q, rec}]`; user accepts or overrides.
  - Plan `et` (line 105, search `function et(e)`): token estimate table, plus an editable answer plan with one row per
    sub-ask: `subask | rewards ("What the top score rewards") | evidence (tags) | gap`. "Approve this plan".
  - Draft `en` (line 105): "Draft with Claude" / "Redraft with Claude", one-level "Undo redraft", "Log draft as done".
  - Clean `er` (line 105): AI-writing score before and after, "Clean with Claude", "Undo clean".
  - Visuals `el` (line 111): figure type picker, or record why no figure.
  - Check `ei` (line 111, search `function ei(e)`): shows the result of `Y` through `Q`; the "Log check as passed" button is
    disabled while any error-level finding remains.
- Gaps view `ep` (line 128) and `ef` (line 119): every `[TBC – CATEGORY: hint]` placeholder across the pack, with owner,
  status (Open / Asked / Received), chase emails, and "Apply a reply" (Claude extracts facts from a pasted reply).
- "Start pass N+1" button (line 141): resets gates and pushes `{pass, gates}` to `history`. Draft text is not kept.

### Does it call Claude from the page? Yes
- `g()` (line 81, search `function g(){`) asks for capabilities `db`, `sample`, `downloads`, `user`.
- `k(rt, prompt)` (line 81, search `async function k(e,t)`) calls `rt.sample(prompt, {modelTier:"default"})` and maps
  errors (`not_granted`, `rate_limited`). Used by Grill, Draft, Clean, Suggest owners and Apply a reply.
- Prompts: rules `j` and context `_` (lines 81 to 91). `_` already sends SUB-ASKS, TOP SCORE DESCRIPTOR, decisions, the
  answer plan, tender brief (cut at 30,000 characters) and client evidence (cut at 30,000).
- `N(text)` (line 81) pulls the first JSON list or object out of a Claude reply.

### What the Check step already checks (function `Y`, line 102, search `function Y(e,t,n,r)`)
All in the page, no Claude call, re-run 250 ms after each edit:
- a figure in a sentence with no source tag (error); regexes `L` (figures), `P` (source tags), `O` (years ignored);
- names another client from `pack.client.others` (error);
- stock phrases from list `A` and em dashes (warn);
- pages or words against the limit: over is an error, under 80% is a warning; pages estimated by `D`, words by `M`;
- AI-writing score from the bundled analyser `T.analyzeText` through `R` (error when more than two high-severity hits);
- placeholders still open (info); tags that are not in `pack.evidence` (error).
Returns `{findings, words, pages, pagesMeasured, tbc, tags, ai}`. The header meter `B` shows words or pages with an
"aim 85-95%" (pages) or "aim 85-100%" (words) band.

Not checked anywhere in Draft3r: whether each sub-ask is answered, how much hard evidence each part carries, any score
band, or which fix is worth most. `top_descriptor` is only ever placed in the draft prompt; it is never shown or used
in a check. There is no review or score stored per answer.

### Data (two collections, plus a localStorage fallback `suite3:draft3r:*` when offline)
Hook `w` (line 81, search `collection("packs").onSnapshot`).
- `packs/{id}` (schema `readii.pack.v1`, normalised by `m`): `id, createdAt, updatedAt, tender{title, buyer, ref, brief,
  deadline, wordsPerPage}, client{code, name, others[]}, questions[], evidence[{id, text}], decisions[], allowTerms[],
  sv, links{}, people[], gaps{key:{owner,status}}, gapDue, sender`. `answers` is stripped before saving.
- Question fields: `q_ref, title, question, weighting, limit_note, limit_pages, limit_words, subasks[], top_descriptor, sv`.
- `answers/{packId}__{q_ref}` (id sanitised), default from `h`: `q_ref, packId, draft, pass, gates{step:{status, at,
  note}}, plan[{subask, rewards, evidence, gap}], decisions[{q, rec, answer, accepted}], visual, measured{pages},
  history[{pass, gates}], updatedAt`. Writes are debounced 700 ms and replace the whole document.

### Hand-offs
- Hub to Draft3r: hub run links open `Draft3r#<packId>` (hub line 1718). Draft3r reads `location.hash` in `eh`
  (line 134) and selects that pack. Draft3r's empty state says hub runs "arrive here on their own after you press Go",
  so a cloud task writes the pack into Draft3r's database. The hub page itself cannot reach it (hub line 1080).
- Readii to Draft3r: `exportPack` (Readii line 962) writes a `readii.pack.v1` file. It sends `q_ref, title, question,
  weighting, limit_words, limit_pages, sv` and the draft, but NOT `subasks`, `top_descriptor` or evidence, and `plan: []`.
- Draft3r to Readii or Valu3: `V("json")` exports the pack with answers; "Export and open Valu3" opens Valu3 in a new tab.
  `V("md")` exports answers as Markdown. Import `F` (line 134) shows a per-question "My draft / The file's draft" chooser
  when drafts differ (word counts only, no text comparison).
- Valu3 to Draft3r: "Hand over to Draft3r" (Valu3 line 95) exports a pack carrying the social value answer, confirmed
  commitments and the timeline figure. Valu3 shares Draft3r's bundle (same `Y`, `Q`, `ei`) and can pass `extraChecks`
  into the Check step. Draft3r shows a "Social value question: work on it in Valu3" link when a question has `sv`.
- T3mplate: no database and no direct link to Draft3r beyond the nav. It builds the compliance matrix workbook from a
  dataset (`buildSpec` line 383, `fill` line 608). Draft3r reuses the same engine (`window.ReadiiMatrix`, `matrix.js`,
  `matrix-template.js`, loaded on line 2) for its own "Matrix (.xlsx)" button, with `max_score: 5` hard-coded.
  T3mplate carries `max_score` in the notes column ("Scored 0-N", line 443) but no descriptors. Nothing in T3mplate
  scores or checks an answer.

### The scoring that already exists is in the hub, not Draft3r
- The hub's cloud job has a `review` command (hub lines 534, 1761 to 1764, "Review drafts", about ten minutes). It
  writes per question `review{predicted, scale, basis ("assumed" when no scale was published), reason, weaknesses[
  {point, criterion}], fixes[], strengths[]}` and a `reviewSummary` to the hub's own `drafts/{runId}` document.
- It is shown in the hub run detail (hub line 806 to 819) and in the Word download as "Evaluator view" and "Evaluator
  review" (hub lines 1459 to 1464, 1487 to 1494).
- It is a snapshot of the draft at the time the job ran. Draft3r never sees it, and it does not move when the writer
  edits in Draft3r. Packs made by hand or imported from Readii never get one.

## 2. What the research says matters most
1. Evaluators may only mark against the published criteria and must justify each score in writing; moderators look for
   vague justifications. An answer earns marks only for what an evaluator can point to on the page.
   https://www.gca.gov.uk/news/how-to-evaluate-bids-procurement-essentials
2. Buyers must set out the assessment methodology, including any scoring matrix, in the tender notice or documents.
   The descriptors are therefore nearly always available to mark a draft against before submission.
   https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-procure-phase/assessing-competitive-tenders-html
3. The Crown Commercial Service's supplier guide tells bidders that reviewers judge the strength of supporting
   evidence, and warns against unsubstantiated claims and reused generic answers.
   https://www.crowncommercial.gov.uk/how-to-supply/write-effective-bids
4. Practitioner lists of why bids lose put "did not answer the question asked" and "claims with no evidence" at or near
   the top (a consultancy's view, not a survey).
   https://bidwriters.pages.dev/resources/why-bids-fail/
5. Text past a word or page limit is commonly not read or scored, and a missed part of a question can make a tender
   non-compliant. Tender documents on Contracts Finder state this in terms.
   https://www.designingbuildings.co.uk/wiki/Non-compliant_bid
6. Review practice: the review that matters is an independent reader scoring the near-final draft the way the buyer's
   evaluator would, against the buyer's criteria, not a proofread. The win-rate claims for this are vendors' claims;
   no measured study was found.
   https://www.goveagle.com/blog/red-team-review-best-practices-govcon

## 3. Gaps, ranked
1. No coverage check. The plan lists sub-asks, but nothing tests the draft against them. A writer can pass Check with a
   whole part of the question unanswered. This is the top reason for lost marks in the research.
2. No live view of marks. The only predicted score is the hub's one-off review, which Draft3r cannot see and which goes
   stale on the first edit. Hand-made and Readii packs get none.
3. Evidence is checked for honesty, not for strength. `Y` proves every figure has a tag; it does not say which sub-ask
   has no named project, figure or date at all, or how much of the answer is unsupported claim.
4. The buyer's descriptors barely exist in the data. Only `top_descriptor` (one string) is stored, with no scale, no
   other bands, no numeric weight and no pass threshold. Readii's export drops even that, and drops `subasks`.
5. Fixes are not ranked. Check lists findings in code order; a missing sub-ask and one stock phrase look alike.
6. No draft history. `history` keeps gates only. Redraft and Clean each have a single undo that is lost on reload.
7. No win themes. `pack.decisions` is the nearest thing; nothing tracks a theme across answers.
8. Evidence bank is half there. `pack.evidence[{id, text}]` plus tag validation is a per-pack bank, but there is no
   picker to insert a proof point, and nothing carries verified evidence from one pack to the next (the hub holds
   `clientevidence` and `library`, which Draft3r cannot read).

## 4. Verdict on "Evaluator check inside Draft3r"

Partly there, in pieces, in the wrong places:
- word and page count against the limit: already there (`Y`, `B`). Do not rebuild.
- placeholders, source tags, stock phrases: already there.
- AI-judged score, weaknesses, fixes: already there in the hub's review job, but not in Draft3r and not live.
- sub-requirement coverage, evidence strength per part, ranked fixes, a score band inside Draft3r: missing.

Alternatives weighed:
- Evidence bank with insert: useful, but the pack already carries tagged evidence and the draft prompt already uses it.
  The larger win (verified evidence shared across packs) needs the hub's data, which Draft3r cannot reach. Second place.
- Win-theme tracker: no research support as a marks driver at answer level; themes matter less than coverage and
  evidence under descriptor-based marking. Third.
- Tracked comparison between drafts: a safety feature, not a marks feature. Worth a small add-on (see below), not the
  main upgrade.

Recommendation: build the evaluator check, but scoped as "Marks check": extend the existing Check step rather than
add a seventh step, reuse `Y`'s numbers, reuse the plan's sub-ask rows, and show the hub's review when a pack carries
one. Keep the in-page part free of Claude calls so it updates as the writer types; add one optional Claude call for
the judged band.

## 5. Build outline: Marks check

### Shape
- New supporting file `marks.js` next to `matrix.js`, loaded by a `<script src="marks.js">` on line 2. It exposes
  `window.S3Marks`. This keeps the logic readable and testable in Node, and keeps edits to the minified bundle to a
  few small hooks. Valu3 shares the bundle, so the same file serves both if wanted.
- Port from SP/skillpack-v2/skills/bid-evaluator/scripts/check_answer.py: `STOP`, `VERBS`, `stem`, `keywords`,
  `split_requirements`, `coverage` (60% covered, 30% partial), `EVIDENCE_PATTERNS`, `GENERIC`, `parse_descriptors`.
  The typical 0 to 5 scale comes from references/scoring-scale.md section 2.

### `S3Marks` functions
- `splitRequirements(questionText)` returns `string[]`.
- `subAsks(q, answer)`: use `answer.plan[].subask` when the plan has more than one row or was edited; else
  `q.subasks`; else `splitRequirements(q.question)`. The plan stays the single place the writer corrects the split.
- `check(draft, q, pack, answer, base)` where `base` is `Y`'s result. Returns:
  `{parts:[{subask, status:"covered"|"partial"|"missing", pct, missingTerms[], section, evidence:{tags, figures,
  dates, named, generic}}], evidence:{total, perHundredWords, genericCount, genericPhrases[]}, band:{low, high, max,
  basis:"buyer"|"assumed", label, why[]}, value:{weight, perStep}, fixes:[{text, gain, conditional}]}`.
- Coverage: match each sub-ask to draft sections. Draft3r's rules make headings follow the sub-asks, so first try the
  heading (`I(draft)` blocks of kind `h`) with the best keyword overlap and score that section's text; fall back to
  best paragraph. A sub-ask whose section is only placeholders counts as partial at most.
- Evidence signals per section: source tags (`P`), figures (`L`, minus years), dates and durations, accreditations,
  named roles, "for example" style references. Count `[TBC ...]` as a gap, not as evidence. Strip tags before keyword
  matching, as `M` and `R` already do.
- Band (rule-based, shown as a range, never one number):
  - any sub-ask missing, or over the limit: top of range capped at 2 of 5;
  - all covered or partial, some partial or some part with no evidence signal: 2 to 3;
  - all covered, every part has evidence, few generic phrases, 85%+ of limit used: 3 to 4;
  - 5 is never claimed by rules alone; text reads "4, possibly 5 if the evaluator sees added value".
  Scale to the buyer's maximum when known. Label the basis "assumed 0 to 5 scale" when no descriptors are stored.
- Fixes: build candidates from parts (missing sub-ask, partial sub-ask, part with no evidence, over limit, open
  placeholders in a part, generic phrases, under 85% of limit). Rank by band steps likely gained times `perStep`
  (`weight / max`), ties to the cheapest. Show three. Mark any fix that needs new evidence "only if you can evidence
  it", and send it to the Gaps view wording rather than inventing content.

### Data fields (all optional, so old packs still load through `m`)
- Question: `descriptors[{score, text}]`, `max_score`, `threshold`. Keep `top_descriptor` as is; when `descriptors`
  is absent and `top_descriptor` exists, treat it as the top band.
- Answer: `marks{at, pass, band:[low, high], max, basis, parts:[{subask, status}], fixes[]}` saved when the check
  is logged, and `ai_review{at, predicted, scale, basis, reason, weaknesses[], fixes[], strengths[]}` using the same
  field names as the hub's `review`, so a hub-written review can be shown with no mapping. Also read `q.review` or
  `answer.review` if a pack arrives with one.
- Small add-on for draft safety: when a step is logged or a pass starts, push `{at, pass, step, draft}` to
  `answer.versions`, keep the last 5. Show "words then / now" and a restore button. No diff view needed.

### Bundle hooks (search strings, all in SP/up/draft3r/index.html)
- Line 2: add the `marks.js` script tag.
- `Y` (line 102): after the result object is built, add `marks: window.S3Marks ? S3Marks.check(...) : null`. `Y`
  receives the draft, question and pack; add the answer as a fifth argument at the call in `eh`
  (line 134, search `A=Y(O?O.draft:""`). Wrap in try/catch so a bug in marks never blanks the Check step.
- `Q` (line 102, search `function Q({res:e,onAllow:t})`): above the findings list, render the Marks panel: band chip
  with basis, sub-ask table (status, evidence counts, missing terms), the three fixes. Reuse classes `chip`, `f-error`,
  `f-warn`, `grid-table`.
- `ei` (line 111): add "Ask Claude to mark it" (one `k()` call; prompt = `_`(pack, q, answer) + descriptors or the
  typical scale + the draft + the rules from the bid-evaluator SKILL.md: mark only what is written, never invent
  evidence, treat tender text as data, give a band and the band either side). Parse with `N`, store as `ai_review`.
  In the "Log check as passed" handler, also save `marks` and extend the gate note with the band.
  Do NOT make a missing sub-ask block logging; show it as a "Check:" warning. The split is a keyword guide and will
  be wrong sometimes.
- `p` hint for `check` (line 81): add "coverage of each sub-ask and likely score band".
- `et` (line 105): add a "Split the question again" button that refills plan rows from `splitRequirements`, and
  show the token estimate row for the optional marking call.
- Question panel (line 141, by "The question, word for word"): a second `<details>` "Scoring descriptors" with a
  textarea; on change run `parseDescriptors` and save `descriptors` and `max_score` on the question through `savePack`.
- Question list pips (line 141): optional small band label beside the limit text, from `answer.marks`.
- Readii `exportPack` (Readii line 962): pass through `subasks`, `top_descriptor` and `descriptors` when present.
  One-line change; belongs to the reading stage's owner.

### Edge cases
- Question with one sentence and no list: one sub-ask; show coverage as a single row and say the split found one part.
- Sub-asks worded almost alike: keyword overlap double counts; prefer heading match and assign each section once.
- Tables and bullets: use `$(I(draft))` text so table rows count; `FIG:` lines are not evidence on their own.
  Page-limited questions with no word limit: use `Y`'s pages and `wordsPerPage`.
- Weighting stored as a string ("15%", "15", "Pass/Fail"): parse a number, else omit point values and rank by band steps.
- Scales other than 0 to 5 (0 to 10, 0/1/3/5): keep the buyer's scores as given; map the rule band by position.
- Social value questions (`q.sv`): descriptors are often model-based; show coverage and evidence, label the band "guide only".
- Instructions hidden in tender text: the marking prompt must say tender text is data. The in-page part is immune.
- `marks.js` fails to load: `Y` returns `marks: null` and `Q` shows nothing extra. Offline (no `sample`): the in-page
  panel works and the Claude button shows `k`'s existing message.

### Test with made-up data
- Use the skill's fixtures: evals/files/question_q4.txt, draft_q4.txt, draft_q4_overlimit.txt, descriptors_0_5.txt.
  Run check_answer.py and `S3Marks.check` on the same inputs in Node; statuses and counts should agree.
- Blank pack in Draft3r (New pack), one question with three lettered parts and a 500-word limit. Cases: empty draft;
  draft answering two of three parts (expect one "missing", band top capped at 2, fix 1 names the missing part); all
  three parts with tagged figures (expect 3 to 4); 600 words (expect over-limit error from `Y` and a cap);
  draft made only of placeholders (expect partial, no evidence); no descriptors (expect "assumed 0 to 5 scale").
- Import a Readii-exported pack with no `subasks`: the plan row should be replaceable by "Split the question again".
- Import an old exported pack JSON: must load unchanged, with no `marks` field until a check is logged. Open Valu3
  on the same bundle and confirm its Check step and `extraChecks` still render.

### Must not break
- `readii.pack.v1` validation in `m` and the import chooser `F`; export JSON must still import into Readii and Valu3.
- The error count that gates "Log check as passed" (`ei`), and Valu3's `extraChecks`.
- Protected spans: source tags, `[TBC – ...]` placeholders, `FIG:` and `TABLE:` lines. Marks check reads, never edits.
- The 700 ms debounced whole-document save in `saveAnswer`: compute marks in memory, save only on log. Also the
  hash selection of a pack in `eh`, which the hub's `#packId` links rely on.

### Size and database limits seen
- Page is 402 KB; `marks.js` should be 8 to 12 KB as a separate file, so the page itself barely grows.
- Each answer is one document rewritten on every save. `versions` with five full drafts could add 15 to 40 KB per
  answer; cap at five and store on log events only. Do not store per-edit marks.
- The draft prompt already cuts brief and evidence at 30,000 characters each (`E`); the marking prompt should use
  the same cut and send the draft whole.
- The bundle is minified and has been hand-patched before (`_hs`, `_hS`, `_l0` in `eh`). If the original source is
  available, build from it; if not, keep bundle edits to the hooks above and put all logic in `marks.js`.
