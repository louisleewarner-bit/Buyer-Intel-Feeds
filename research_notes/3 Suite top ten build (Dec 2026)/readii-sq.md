# Build notes: Readii selection questionnaire auto-fill

Local only. Nothing published, no real database read, no ArtifactData, no git, no scheduled tasks.

## Files
- `SP/w1/readii/index.html`: the new page. 188,105 -> 224,413 bytes (+36.3 KB; the hope was under 25 KB, see "Not done").
- `SP/w1/readii/base.html`: untouched copy of the live page (byte-identical to `SP/up/readii/index.html`).
- `SP/w1/work/sq.js` (the new script block), `patch.py` (rebuilds index.html from base.html + sq.js; `python3 patch.py`),
  `test.js` (new Playwright test), `old-test.js` (last round's test plus two flow checks), `chk.js`, `test-out.txt`, `old-out.txt`.

## What was built
1. Standard answers per client (Clients tab). Each client row has a "Standard answers (N)" button. It opens a panel for
   that one client: question, answer, source, date confirmed, expiry. Marks: "From the card", "Expired",
   "Check: Last confirmed ..., over 12 months ago".
2. Filling the store
   - From the card: worked out live from the client's own Fish3r card each time, never saved, so it follows the card.
     Sections read: 00/01 company details (name, number, address, VAT, etc.), 02 turnover for up to three years and the
     accounts basis, 03 insurance (level, period, status, expiry taken from the period), 05 accreditations and policies
     (expiry taken from "valid until ..." text). Anything flagged with the card's gap flag is skipped.
   - By hand: "Add an answer" (pick one of 49 standard questions, or type your own) and "Edit" on any row. Editing a
     card answer saves a copy that replaces it; "Remove" brings the card's answer back.
   - "Learn from a completed questionnaire": drop a file (PDF, Word, Excel, text). One Claude call lists question and
     answer pairs. Nothing is saved. The user ticks pairs, then "Save ticked". A pair whose answer is not in the file
     word for word is locked and cannot be kept (guard against Claude rewording). Text over 200,000 characters is cut
     and the user is told.
3. Using it (Drafts tab, new "Selection questionnaire" block under Requirements; also a "Fill the questionnaire (N)"
   button when the one-press flow finishes). Questions are the run's `suitability` items. Each shows Filled (source
   and date), Check (expired, over 12 months old, no date, or loose match) or No answer stored (blank). The user can
   type over any answer for that run. Exports: "Copy all as text" and "Download table (.csv)" through the page's
   `downloads.save` service (ref, question, answer, source; formula characters defused).
4. Matching: keyword regex per standard key first; own questions by shared words. Only leftovers go to Claude, in one
   call, with keys and wordings only (no answer text). Claude replies a key or "none"; a key not held by this client
   is refused. A Claude match is always "Check". Claude never writes answer content.
5. Pass/fail: for Mandatory items, a red box at the top lists items that would fail: insurance or turnover below the
   amount asked (amount nearest the cover's name), expired insurance/accreditation/policy, or "Not held". A second
   line counts pass/fail items with no answer.
6. Per client: answers are keyed by the client code. A run uses only `draft.client`. If that code is not under
   Clients, no answers are shown. Removing a client also deletes its answers document.

## Storage shape (all additive)
- New collection `answers/<client code>`: `{ code, updatedAt, items: [{ key, q, a, source, confirmed, expires, origin }] }`.
  `key` is stable (`co_number`, `ins_pl`, `fin_turnover`, `fin_turnover_2`, `acc_iso9001`, `x_<slug>` for own questions).
  `origin` is "user" or "learned". Card answers are not stored. Limits: 200 items, 180,000 bytes, answer 2,000 chars.
- `datasets/<run id>` gains one field `sq: [{ k, key?, a? }]`: `k` is the question's index in `suitability`, `key` is
  Claude's match (or "none" so it is not asked twice), `a` is text typed for this run. Written with `update({sq})`.
- `clients`, `runs`, `drafts`, `packs`, `config` unchanged. New listener on `answers` (errors ignored, so the rest of
  the page is unaffected if it fails).

## Tests and results (made-up data: Northshire Council, Example Build Ltd, Sample Roofing Ltd)
- `node chk.js ../readii/index.html`: both inline scripts pass `node --check`.
- `node test.js`: 84 checks, "ALL PASSED". Stubbed `window.claude` (in-memory db, canned replies). Covers: card
  pre-fill (flagged facts skipped, expiry dates, Not held); add, edit, remove; learn with confirm step (nothing saved
  before ticking, non-verbatim answer locked, only ticked pairs saved); fill with all three states; expired answer;
  12-month check; failing pass/fail items at the top (insurance level, expired, turnover); typed answer kept on the run
  and after reload; copy text; CSV download; two clients kept apart (run and Clients tab, another client's key
  refused); unknown client; store full (typed answer, learn save, run edit); Claude busy; empty file; view-only user at
  400px; client removal; hostile HTML in answers, files and pack questions shown as text; old run with no
  questionnaire, no dataset, imported pack; page with no `claude` object; saved shapes unchanged; no console errors.
- `node old-test.js`: last round's 61 checks plus 2 new (flow button present and opens the filled list): 63 pass.

## Found on the way
- `GNG.parseCard` returns rows as objects, so a turnover table with bare year headings ("2024", "2023") has its
  columns reordered by JavaScript. The new code reads the turnover row from the card text instead. The existing
  scorer (gate G5, "latest turnover") still has this and may pick the wrong year on such cards. Not changed here.

## Not tested / not done
- No real Claude call: both prompts are untested against real questionnaires. No real Fish3r card was read; the card
  shape was taken from Fish3r's own parser (sections 00 to 05). Other sections are not read.
- PDF, Word and Excel reading in the learn step (uses the page's existing reader; only .txt was exercised).
- The 200,000 character cut and the "answer list is too big" message were not exercised.
- Real database: whether a new `answers` collection is allowed, and `doc.update` on datasets, were only stubbed.
- theme.css is not on disk, so the styled look was not seen.
- Size: +36.3 KB. The standard question list is 4.6 KB; the learn step about 5 KB. Nothing else is easy to drop.
- Scored suitability questions that need a written answer simply show "No answer stored".
- Amount checks need a pound sign in the question ("£10m", "£5,000,000"); "10 million pounds" is not compared.
- CSV cells starting with = + - @ get a leading apostrophe (so a phone number starting + does too).

## Publish-time notes
- Publish `SP/w1/readii/index.html` only; supporting files unchanged.
- After publishing: open Clients, check one real card's pre-fill by eye, save one answer (proves the `answers`
  collection is writable), and fill one run.
- Cost: one Claude call per learned file; at most one per run for leftovers (none if all match or nothing is stored).
- Answers are shared with everyone who can open the page, like cards.
- Removing a client now also deletes its standard answers.
