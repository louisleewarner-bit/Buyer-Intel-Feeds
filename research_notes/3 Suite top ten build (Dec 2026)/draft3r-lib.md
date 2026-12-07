# Draft3r: shared library and inline text tools (local build, nothing published)

SP = /tmp/claude-0/-home-user-Buyer-Intel-Feeds/89af12d9-ea85-53f1-8834-e11b76bc9e40/scratchpad

## Files
- `SP/w1/draft3r/base.html`: untouched copy of the live page (403,130 bytes, already has the marks.js edits).
- `SP/w1/draft3r/index.html`: patched page, +128 bytes (403,258).
- `SP/w1/draft3r/lib.js`: new, 51 KB, readable (not minified), exposes `window.S3Lib`.
- `SP/w1/draft3r/marks.js`: unchanged copy.
- `SP/w1/draft3r/patch_lib.py`: `python3 patch_lib.py base.html index.html`. Re-running gives a byte-identical index.html.
- Tests: `SP/w1/t/unit.js` (Node), `SP/w1/t/pw.js` (Playwright), screenshots `SP/w1/t/picker.png`, `SP/w1/t/bar.png`.
- Valu3: not built. See "Valu3" below.

## Anchors used (2, each occurs once in base.html, both are pure insertions in front of the anchor)
1. `<style>*,:before,:after{box-sizing`
   -> `<script src="lib.js"></script>` inserted in front. This puts lib.js after every other script tag in the head,
   so after marks.js. The marks.js and matrix script tags are not touched.
2. `(0,s.jsx)("textarea",{className:"textarea flex-1 min-h-[520px]","aria-label":"Draft text",`
   -> inserted in front:
   `(0,s.jsx)("div",{ref:_e=>{try{_e&&window.S3Lib&&window.S3Lib.mount(_e,Q,t.savePack)}catch(e){}}}),`
   An empty div above the draft box. lib.js draws its own toolbar into it and owns its children.
Both anchor strings are still present, unchanged and unique after the patch (the script asserts this), so a later
builder can reuse either. In scope at anchor 2: `Q` (step props: rt, pack, q, ans, patch, toast) and `t` (the `w()`
hook result). No bundle function was edited. Note `k`, `N`, `c` are shadowed inside `eh`, so lib.js makes its own
`rt.sample` and `rt.downloads.save` calls with the same options and error wording as the page's `k` and `S`.

## What was built
Toolbar above the Draft box: Library, Save selection to library, Shorten, Expand, Rewrite plainer, and an
"Earlier versions (n)" list with Restore (so restore works on any step, and without marks.js).

Feature 1, library (dialog drawn by lib.js, appended to body):
- Insert from library: search by word, client filter (default "this client and any client"; "All clients"; one
  client), type filter. Insert at the cursor. Evidence goes in as `text [TAG]`; passages go in as saved.
- Tag handling: the page's Check step rejects tags not in `pack.evidence`, so on insert the item is added to the
  pack's evidence through the page's `savePack`. Same text already in the pack: that tag is reused. Tag free: the
  item's tag is used. Tag taken by different text: next free number with the same prefix (tested: CS-1 became CS-2).
  No tag: prefix from proof type (CS, A, F, P, LD).
- Flags: "Expired" (expiry date before today), "Check this is still true" (not used or updated for 18 months),
  "Another client". Expired or another client's item: an in-page confirm box with the reason and "Insert anyway".
  No window.confirm anywhere. Delete also asks in the page.
- This pack's evidence: "Save to library" per item opens the form prefilled (tag, proof type guessed from the tag
  prefix, client), so the user can add date and expiry before saving.
- Save selection to library: opens the form as an answer passage (title required, topic prefilled from the question).
- Add / edit form. Import and export as JSON (export can be all clients or one client plus "any"; uses
  `rt.downloads.save`). Import validates every item, drops bad ones, keeps the newer copy on an id clash.
- The library never creates content. No Claude call touches it.

Feature 2, inline tools: select text, press a button. Shorten asks for N first (default: enough to meet the word
or page limit when over, else about 70%). Before/after preview with word counts. "Use this" replaces only the
selection and pushes the previous draft to `answer.versions` (same shape as marks.js, last five). "Keep my text"
changes nothing. "Try again" re-asks. If the draft changed under the preview, the replace is refused.
Checks on the preview: new number, new source tag, missing source tag, missing number (for Shorten a dropped number
is a note, not a warning), em dash, and over the asked word count. Placeholders `[TBC ...]` are not counted as new facts.
Prompt: the rules in the brief, plus keep placeholders and markup; the selection sits between `<<<TEXT` / `TEXT>>>`
and is declared data. Only the selection is sent (no brief, no evidence).

## Storage shape
- Collection `library` in the Draft3r database. Documents `library/s0`, `s1`, ...:
  `{schema:"suite3.library.v1", items:[...], updatedAt}`. Each document is capped at 150,000 bytes of JSON; a new
  shard starts when none has room. Caps: 40 shards, 3,000 items, 12,000 characters per item.
- Evidence item: `{id, kind:"evidence", text, client, tag, source, date, expires, proof, createdAt, updatedAt, lastUsed}`
  with proof one of case study / accreditation / figure / named person / other.
- Passage: `{id, kind:"passage", title, topic, text, client, createdAt, updatedAt, lastUsed}`. `client` is a client
  name or `"any"`.
- Export file: `{schema:"suite3.library.v1", exportedAt, items:[...]}`.
- No database (page opened outside claude.ai): same shards in localStorage key `suite3:library`.
- Full store (`quota_exceeded`, my own caps, or localStorage full): "The library is full. Delete items you no longer
  need, or export it and start again." Local state is rolled back.
- Other new writes: `answer.versions` (existing field) and `pack.evidence` (existing field, on insert).

## Tests run (made-up data: Northshire Council, Example Build Ltd, Sample Homes Ltd)
- `node --check lib.js`: pass. Inline module script of the patched page (340,550 characters): pass.
- `node unit.js`: 17 groups pass (escape, item cleaning, expiry and 18-month rule, search and client scope, shard
  sizes under 200 KB with multi-byte text, full store, export/import round trip and bad files, tag choice, insert,
  version cap of five, number and tag comparison, shorten default, prompt wording, hostile HTML in item markup).
- Playwright, stubbed `window.claude` (in-memory db, canned replies, captured downloads):
  - `node pw.js ../draft3r db`: 74 of 74 pass. Covers every case in the brief: save evidence, second pack insert,
    cross-client confirm, expiry flag and warn, export then import, shorten / expand / rewrite accept and reject,
    version restore (and marks.js showing the same versions), changed-number and new-tag warning, store-full
    message, hostile HTML in an item and in a Claude reply shown as text, no console errors, no native dialogs.
  - `nomarks` (marks.js 404): 73 of 73. `nolib` (lib.js 404): page works, no toolbar, only the 404 logged.
  - `local` (no window.claude, browser storage): 14 of 14, including the "works on the published page" message.

## Not tested
- A real Claude reply, the real database and its real limits, real `downloads.save` behaviour, two people editing
  the library at once (a shard is rewritten whole, so the last save wins within a shard), phones, screen readers.

## Valu3
Not patched. Anchor 2 does not exist there (patch_lib.py stops with count 0): Valu3's answer box is a different
component (`"Social value answer"`, state `$.answer` / `M`) with no `Q` props, `versions` or `patch`. Valu3 also has
its own database, so sharing is by export and import for now.

## For the coordinator at publish time
- Publish `lib.js` as a supporting file with `index.html` and `marks.js` in the same publish.
- Capabilities stay as they are (db, sample, downloads, user). If the db has path rules, `library` needs the same
  read/write levels as `packs`. Nothing is seeded.
- If a later builder also patches this page, run patch_lib.py first or last; it only needs its two anchors intact.
- Seen in passing, not changed: importing a pack whose answer has no `gates` field blanks the page (existing bug).
