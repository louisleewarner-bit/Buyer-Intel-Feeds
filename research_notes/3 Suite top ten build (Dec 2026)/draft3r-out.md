# Draft3r: Sources view and output in the buyer's format (local build, nothing published)

SP = /tmp/claude-0/-home-user-Buyer-Intel-Feeds/89af12d9-ea85-53f1-8834-e11b76bc9e40/scratchpad

## Files
- `SP/w1b/draft3r/base.html`: untouched copy of `SP/w1/draft3r/index.html` (403,258 bytes; has marks.js and lib.js wired in).
- `SP/w1b/draft3r/index.html`: patched page, +40 bytes (403,298).
- `SP/w1b/draft3r/out.js`: new, 78 KB, readable, exposes `window.S3Out`.
- `SP/w1b/draft3r/patch_out.py`: `python3 patch_out.py base.html index.html`. Re-running gives a byte-identical file.
- `lib.js`, `marks.js`, `patch_lib.py`: unchanged copies. No edit to either script was needed.
- Tests in `SP/w1b/t/`: `unit.js` (Node), `pw_out.js` (Playwright), `pw_prev.js` (copy of the earlier builder's suite),
  `mk_templates.py` (builds the made-up templates), `verify.py` (reopens the output with zipfile, minidom, openpyxl,
  python-docx). Screenshots `sources.png`, `mapping.png`. Output samples `pw-*.docx`, `pw-*.xlsx`.

## Anchors and hooks
Two page anchors, each once in base.html, both pure insertions, both still unique afterwards (the script asserts it):
1. `<style>*,:before,:after{box-sizing` -> `<script src="out.js"></script>` in front, so out.js loads after jszip,
   marks.js and lib.js. The script also asserts that out.js directly follows lib.js.
2. `Q=P&&L&&O?{rt:e,` -> `answers:z,` straight after. This passes the pack's answers map to the step props so
   "all answers" can be exported. The step components ignore the extra prop.
No new mount point in the bundle. out.js wraps `S3Lib.mount` (the page calls it on each render of the draft box) and
draws its own bar in a sibling div `#s3o-host` under lib's toolbar. If lib.js did not load, out.js defines a small
`window.S3Lib = {stub:true, mount}` so the existing page hook still reaches it. If out.js does not load, nothing changes.
The sibling div is added by hand inside a React-managed parent; the children there are static, and it held through
question and pack switches in the tests.

## What was built
Bar under the library toolbar: Sources, Word file, Fill the buyer's template.

Feature 1, Sources (a panel in the page, above the draft box, so the selected sentence stays in view):
- Rows are the claim-bearing sentences: figure (years alone ignored), date or timescale, accreditation, named role,
  past project. Patterns are the ones in marks.js, plus "in/since/during 2025" style years as a date. A sentence that
  carries a tag is also listed. Table rows count; headings, FIG lines and placeholder-only lines do not.
- A tag written after the full stop ("... one day. [KO-2]") stays with its sentence.
- Each tag is resolved: evidence text plus file and page. File and page come from the evidence item if it has them
  (`file`/`source_file`/`filename`/`doc`, `page`/`source_page`, free text `source`). If not, the evidence text is
  looked for in any pack text held with `=== file | page N ===` markers; only an exact match on one page is used
  (a match of a 30+ character clause is labelled "part of this text"). More than one page, or no match: "page not
  recorded". Pack references such as [ITT 4.2] show as "Tender pack, ITT 4.2" and get a page only if a line starting
  with that number is on exactly one page; otherwise "Not checked against the pack text".
- Counts: claims with a source, unsupported (no working tag), broken tags (evidence-style tags not in the pack; same
  tag list as the page's own check). Click a row to select the sentence in the draft box.
- The counts go nowhere else. Marks check is untouched.

Feature 2a, Word file (hand-written WordprocessingML, zipped with the page's JSZip, saved through
`rt.downloads.save` with a Blob, the same as the Matrix button; plain link fallback off claude.ai):
- This answer, or all questions in the pack. Title, client and buyer line, header (client | tender), page number footer.
- Question ref and title as Heading 1 (new page per question), `## ` as Heading 2, bullets, tables with a shaded
  header row, bold, FIG lines as a highlighted note, PAGEBREAK, word count against the limit (can be turned off).
- Placeholders highlighted yellow. Brand colour and font: taken from `pack.brand` or `pack.client.brand` if a pack
  ever carries one (none does today; the page has no brand fields), else typed in the dialog and remembered per client
  in localStorage. Empty means Calibri and dark grey. Colour and font are validated before they reach the XML.
- Source tags: three choices, "take out" (default), "keep", "number the sources and add a source list". The dialog
  shows "Chosen: ..." and the saved message repeats it. The same choice applies to template filling and copy-all.

Feature 2b, Fill the buyer's template (drop or choose .docx / .xlsx):
- Excel: reads workbook, shared strings and sheets with string parsing (no DOM). Finds each question by ref ("Q1",
  "Q1.", "Question 1", ref at the start of a cell; Q1 does not match Q10) or title. Proposes a cell to the right
  (a column headed answer/response wins, score and buyer-use columns are skipped), else the cell below. Merged cells
  resolve to their top-left cell. Writes inline strings, keeps the cell's style, drops the row's `spans` hint, widens
  `<dimension>` if needed. Only the edited sheet part changes.
- Word: lists places in document order (paragraphs, empty table cells), proposes the next empty one after the
  question, stops at the next question. Keeps the paragraph's own properties; a paragraph holding a section break is
  kept and the answer goes in front of it. Text boxes are ignored.
- Mapping preview first. The user can type a cell (and pick a sheet) or pick a place. Refused: not empty unless
  "Replace what is there" is ticked, formula cells, pictures or fields, two answers in one place, bad references,
  answers over Excel's 32,767 characters, questions with no draft. Unmapped questions are left out and named.
- Always a new file ("name - filled.ext"). Note shown: "Check the file in Word or Excel before you upload it." No
  wording claims the file is ready.
- Unreadable file (not a zip, old .doc/.xls, no workbook or document inside): message plus "Copy all answers" text box.
- No network calls, no eval. All HTML through `esc()`, all XML through `xesc()` (control characters and lone
  surrogates removed).

## Tests (made-up data: Northshire Council, Example Build Ltd)
- `node --check out.js`: pass. The page's inline module script (340,560 characters): pass.
- `node unit.js <draft3r dir>`: 16 groups pass (escaping, sentence offsets, claim kinds, page markers and locate,
  tag resolution, counts, tag modes, brand, match scoring, docx parts well formed with hostile text, docx zip, xlsx
  fill with every other part byte-identical, odd sheet XML, docx fill with only document.xml changed, odd document
  XML, unreadable files).
- `python3 verify.py`: 8 output files reopen; every XML part parses; openpyxl reads the filled cells, the formula,
  wrap style and second sheet; python-docx reads the filled table cell, the kept buyer text and the built file's styles.
- `node pw_out.js <dir> db SP/suite3` (stubbed `window.claude`, jszip served from SP/suite3): 56 of 56. Covers counts
  (4 / 2 / 1), row click, counts following edits, both Word exports, bad colour, mapping preview, correcting a cell,
  refusing a non-empty cell then allowing it when ticked, formula and duplicate refusals, Word template mapping and
  correction, unreadable template fallback and copy, hostile markup in draft, evidence, file name and question title,
  no off-page requests apart from the page's own Google Fonts link, no console errors, no native dialogs.
  `noout` (out.js 404): 4 of 4, page and library toolbar work. `nolib` (lib.js 404): 4 of 4, output bar still works.
- Earlier builder's suite re-run against the new index.html: db 74 of 74, nomarks 73 of 73, nolib 3 of 3, local 14
  of 14. Same numbers as before.

## Not tested
- Opening the files in real Word or Excel (only Python readers). Real buyer templates: content controls, protected
  sheets, sheets using a namespace prefix (these fall back to copy-all), tracked changes, legacy form fields.
- Real `downloads.save`, the real database, drag and drop (the file input path was tested), phones, screen readers.
- Very large templates (25 MB file cap, 40 MB per XML part).

## Known limits
- Excel answers are plain text; line breaks show only if the cell already wraps, and rows may need resizing.
- Word template answers are plain paragraphs: bullets become "• " lines and tables become "a | b" lines.
- Figures are not embedded in the Word file; a highlighted note marks the place.
- A Word content control with prompt text counts as "not empty"; the user has to pick it and tick Replace.
- After a filled file is saved the dialog asks for the template again (the zip in memory has been changed).

## For the coordinator at publish time
- Publish `out.js` as a supporting file in the same publish as `index.html`, `lib.js` and `marks.js`.
- Patch order: patch_lib.py, then patch_out.py (it expects the lib.js script tag to be there).
- No new capabilities and no new database collection. One localStorage key per client: `suite3:out:brand:<client>`.
- Valu3 was not patched; anchor 2 would need checking there.
