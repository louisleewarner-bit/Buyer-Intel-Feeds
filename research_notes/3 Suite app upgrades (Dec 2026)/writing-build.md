# Writing stage build: Marks check in Draft3r

## Files
- `SP/up/draft3r/index.html`: 9 anchored edits, +609 bytes (402,521 to 403,130). Valu3 not touched.
- `SP/up/draft3r/marks.js` (new, 20.7 KB minified, 8.8 KB gzipped): `window.S3Marks`. Built with terser from the
  readable source `SP/up/notes/marks.src.js` (28 KB). Rebuild: `terser notes/marks.src.js -c -m -o draft3r/marks.js`.
- `SP/up/wtools/patch.py` re-applies all nine edits to a pristine page: `python3 patch.py orig/draft3r.html out.html`
  (it asserts each anchor occurs exactly once). `wtools/pw.js` is the Playwright test, `t_marks.js` the Node comparison.

## What changed
`marks.js` (all logic): `stem`, `keywords`, `splitRequirements`, `parseDescriptors`, `signals` (straight ports of
check_answer.py), `subAsks(q, answer)`, `check(draft, q, pack, answer, base)`, `panel(props)` (HTML string, every
value escaped), `onLog(step, gate, answer, checks)`, `click(event, props, k, N)`, `markPrompt(props)`, `words`.
- Parts: plan rows when there is more than one row or the single row was edited; else `q.subasks`; else the splitter
  (a lead-in line ending "including:" / "covering:" is dropped, and a trailing "; and" is tidied).
- Coverage per part as in the Python (60% covered, 30% partial, whole-answer keywords, tags and placeholders removed
  first). Each part is matched to a heading section (heading words count double) for its proof counts: source tags,
  figures (years ignored), timescales, named items. A section holding only placeholders is "Placeholders only" (partial).
- Band, always from rules and shown as a range: no draft 0; a part missing or over the limit 1 to 2 (0 to 1 when
  every part is missing); partial, no proof, open placeholders, more than two stock claims or under 85% of the limit
  2 to 3; otherwise 3 to 4. The top score is never given. Mapped by position to the buyer's scale (`descriptors`, or
  0 to `max_score`); "assumed 0 to 5 scale, no descriptors stored" otherwise. `threshold` adds a warning. `q.sv` adds
  "guide only". On a sparse scale such as 0/1/3/5 the two ends can land on the same score, so one number shows.
- Fixes: top three by band steps (times weighting / 5 when the weighting is a number), cheapest first on ties.
  "Add proof" and "fill placeholders" carry "Only if you can evidence it." and point to the pack's evidence and Gaps.
  No fix supplies content.

## New data fields (all optional)
- Question (read only here): `descriptors` (list of `{score, text}` or pasted text), `max_score`, `threshold`, `review`.
- Answer: `marks{at, pass, band:[low, high], max, basis, parts:[{subask, status}], fixes:[text]}` written only when
  the check is logged; `versions[{at, pass, step, draft}]` last five, written on any step log, on Start pass and before
  a restore (skipped when the draft is empty or unchanged); `ai_review{at, predicted, scale, basis, reason,
  weaknesses[{point, criterion}], fixes[], strengths[]}` (the hub's `review` shape) written when Claude's marking returns.
  `answer.review` / `q.review` are shown if a pack carries one. The gate note gains ", marks 2 to 3 out of 5".
- Check result from `Y` gains `marks` (null if marks.js is absent or throws). Nothing is added to the 700 ms autosave.

## How to use it
1. Open a question and go to the Check step. The Marks check box sits above the usual findings.
2. It shows a likely score range, each part of the question with what proof was found, and up to three fixes.
3. If the parts are wrong, edit the rows in the Plan step; the check follows the plan.
4. A missing part is a warning. You can still log the check; logging saves the marks and keeps a copy of the draft.
5. "Ask Claude to mark it" gives a judged score with reasons (published page only). "Earlier versions" restores a draft.

## Bundle edits (anchor = the BEFORE text; each occurs once in the pristine file)
1. `<script src="matrix-template.js"></script>` -> same + `<script src="marks.js"></script>`
2. `function Y(e,t,n,r){let[a,l]=(0,o.useState)(null)` -> three helpers inserted in front, and `Y` takes a fifth
   argument: `function _s3m(e,t,n,r,a){try{a.marks=window.S3Marks?window.S3Marks.check(e,t,n,r,a):null}catch(e){a.marks=null}return a}`
   `function _s3v(e,t,n,r){try{return window.S3Marks?window.S3Marks.onLog(e,t,n,r):{}}catch(e){return{}}}`
   `function _s3p(e){try{let t=window.S3Marks?window.S3Marks.panel(e):"";return t?(0,s.jsx)("div",{className:"text-sm",onClick:t=>{try{window.S3Marks.click(t,e,k,N)}catch(e){}},dangerouslySetInnerHTML:{__html:t}}):null}catch(e){return null}}`
   `function Y(e,t,n,r,_a){let[a,l]=(0,o.useState)(null)`
3. `i.current=setTimeout(()=>l(function(e,t,n,r){let a=I(e),l=[],i=$(a);`
   -> `i.current=setTimeout(()=>l(_s3m(e,t,n,_a,function(e,t,n,r){let a=I(e),l=[],i=$(a);`
4. `ai:f}}(e,t,n,r)),250))},[e,t,n,r]),a}` -> `ai:f}}(e,t,n,r))),250))},[e,t,n,r,_a&&JSON.stringify(_a.plan||0)]),a}`
   (the plan is a dependency as a string, because an unsaved answer is a new object on every render)
5. `A=Y(O?O.draft:"",L,P,O&&O.measured?O.measured.pages:null),` -> `...O.measured.pages:null,O),`
6. `children:[(0,s.jsx)(Q,{res:e.checks,onAllow:e.onAllow}),` -> `children:[_s3p(e),(0,s.jsx)(Q,{res:e.checks,onAllow:e.onAllow}),`
7. `I({gates:{...O.gates,[e]:t}});` -> `I({gates:{...O.gates,[e]:t},..._s3v(e,t,O,A)});`
8. `checks:A,visual:O.visual,` -> `checks:A,ans:O,patch:I,visual:O.visual,`
9. `history:[...O.history||[],{pass:O.pass,gates:O.gates}]}),` -> `history:[...O.history||[],{pass:O.pass,gates:O.gates}],..._s3v("new pass",null,O,A)}),`
The panel is rendered in `ei` (above `Q`), not inside `Q`, so one hook covers the panel and its buttons. The error
count that gates the log button is not touched.

## Tested
- `node --check`: `marks.js`, `marks.src.js`, and the page's one inline module script (340,452 characters): all pass.
- Node against the skill fixtures (`node t_marks.js draft3r/marks.js <fixtures> SP`), with check_answer.py run on the
  same files with `--word-limit 750 --weight 15 --descriptors`: both drafts agree on words (121, 821), the five parts,
  each status and percentage (covered 100, covered 75, covered 100, missing 0, partial 33; overlimit 67/75/67/0/33),
  missing terms, all six evidence signal counts, generic phrases, descriptor scores and 3.00 per band. 0 differences.
  Known differences by design: the page's default split drops the lead-in line (4 parts where the Python lists 5) and
  tidies "; and"; words use the page's own counter (tags excluded, bare punctuation not counted), where the Python
  counts every run of non-spaces. They match on these fixtures and will differ on tagged drafts.
- Extra Node cases: 0 to 10 scale ("4 to 6 out of 10"), 0/1/3/5 descriptors, "Pass/Fail" weighting (no values),
  one-sentence question (one part), empty question, version cap of five, HTML in every field stays escaped.
- Playwright Chromium, no database, made-up pack imported through the page's own file input (Northshire Council,
  Example Build Ltd, three lettered parts, 500 words, 15%): empty draft "0 out of 5, No draft yet"; two of three
  parts "1 to 2 out of 5", part 3 Missing, fix 1 names it, log button still enabled; all parts with tagged figures
  "3 to 4 out of 5"; over the limit "1 to 2", fix 1 "Cut 118 words", log blocked by the page's existing error only;
  placeholders only "2 to 3", each part "Placeholders only"; second question with no descriptors "assumed 0 to 5
  scale, no descriptors stored". Logging saved `marks` and one version; typing afterwards did not change `marks`;
  restore worked and kept the replaced draft. Ask Claude: without the capability the page's own message showed; with
  a stubbed `window.claude` the reply was stored as `ai_review` and shown escaped. No console errors.
- With `marks.js` answering 404: no panel, same button states in all five cases, only the 404 in the console.

## Not done
- `marks.js` is 20.7 KB minified against the 8 to 12 KB aim (8.8 KB gzipped). The word lists, wording, Claude prompt,
  review display and versions list account for it. Dropping Claude marking and versions would save about 5 KB.
- No descriptor paste box, no "Split the question again" button, no band label in the question list, no change to
  the Check step's hint. Descriptors reach the page only through a pack. The plan rows are the way to correct parts.
- Valu3 shares the bundle but was not patched; `patch.py` anchors would need checking there.
- Not tested: a real Claude reply, the live database path (tests ran on the browser-storage fallback), Valu3.
- If the writer leaves the Check step while Claude is marking, the result is held in memory and saved when that
  question's Check step is next opened; it is lost on reload.

## For the coordinator at publish time
- Publish `marks.js` as a supporting file beside `matrix.js`, in the same publish as the page. Order does not matter.
- Readii's pack export needs to pass `descriptors`, `max_score`, `threshold`, `subasks` for the buyer's scale to show.
