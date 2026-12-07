# Fish3r wave 2 build notes

Local only. Nothing published, no database read or written, no task or git change, ArtifactData not used.

Files (all in SP/w2/fish3r):
- `base.html`: copy of SP/up/m2/fish3r/index.html, read-only, byte-identical (805,887 bytes).
- `index.html`: the built page, 874,416 bytes (+68.5 KB).
- `patch.py`: rebuilds index.html from base.html. `python3 -I patch.py [base] [out]`. 35 anchored replacements, each
  asserted to occur exactly once before anything is written. Reads `add.js` (new code) and `add.css` (styles).
- Tests: SP/w2/t (`lib.js` stand-in database and Claude, `data.js`/`seed.js` made-up data, `t_*.js`, `chk.py`).

## What was built

### 1. Saved Explain read-outs (brief item 4)
- Every Explain result is saved with its tender. The client card on Screen shows "Claude's read-out, saved <date>"
  with a Refresh button, and "Written before the tender details changed." when the inputs hash differs.
- Manual Explain saves too. The read-out is saved only for a tender that already has an id.
- Explain prompts now go through `exPrompt`: the same prompt, but other clients' names are taken out of the
  screening result (Team up partner names become "another firm on your list"). This changes manual Explain as well.

### 2. Bid/no-bid note per client (feature 1, as changed)
- Button "Write bid/no-bid note" on each client row of a lead whose triage is Go or Review, and on every fitting
  client row of an Expected re-tender lead. Not on Watch, dismissed or no-fit rows. Nothing runs on load or in bulk.
- No Claude call of its own. It is built from the saved read-out for that client: the tender's when the lead is in
  Screen, otherwise one saved on the lead. If none is saved, the press runs Explain once for that client (that
  client's fields only), saves it, then builds the note. A later press uses the saved one and says so.
- Note: recommendation from the rule verdict (Go = Bid, Review = Bid with conditions, Watch = Not enough to say,
  No-go = No bid); Reasons (Verdict + What helps, up to 5); Risks (What holds it back); Ask the client; Check in the
  tender documents (the rules' own tender-pack questions); Next step (If they bid) with the lead's deadline or
  expected date as the key date.
- Unsupported-figure check on every Claude line: each £ amount, each number of 3 or more digits and each named
  accreditation must appear in what Claude was given plus the lead text. A failing line is collapsed as
  "Held back: it cites X, not found in the lead or card." and the text is only shown when opened.
- Under the note: date and "Written by Claude from the lead and the client card. Check it before relying on it."
  Buttons: Write again (fresh Explain), Edit (plain text and recommendation, marked "Edited by hand on"), Copy, Clear
  (with confirm). A note for a lead that has since changed says so.
- Handled: Claude unavailable (message, buttons withdrawn; a note can still be built where a read-out is saved),
  rate limited (message, one-minute hold, no repeat call), unreadable read-out (message, nothing saved), view-only
  (message, no call made), storage full or save refused (note stays on screen marked not saved, with Save note).

### 3. Client digest (feature 2, unchanged brief)
- "Digest" button on the Find head opens a view in the list area. Client picker; period: Since the last digest,
  Last 7 days, Last 14 days, Choose dates. Uses each lead's `addedAt`. Dismissed and closed leads are left out.
- Groups: Go, Review, Expected re-tender. Each row: title (link only when http or https), buyer, value, deadline and
  days left, one-line reason, and the note's recommendation if there is one. "Closes within 7 days" flag. Watch leads
  are left out and counted. Only leads that fit the chosen client appear.
- Copy as email text (Subject line first), Copy as formatted text (HTML plus plain text on the clipboard, falls back
  to plain text), Download (.html) through the page's downloads service. Mark as sent, with Undo. Nothing is sent.
- An empty period says "No new Go, Review or Expected re-tender leads for <client> <period>. There is nothing to send."
- No Claude call.

### 4. Screen all with AI (SP/w2/notes/screen-ai-brief.md)
- Button next to Screen all, only when Claude is available: new notices shown in Find plus titled tenders already in
  Screen (deadline not passed) that lack AI fill, AI fit or a read-out. Confirm line: "N tenders, about M Claude
  calls, a few minutes. Uses your Claude usage." Cap 20 a run; it says how many are left.
- Per tender, soonest deadline first: screen, AI fill (quick model), AI fit (only clients the rules do not rule
  out), Explain for each Go or Review client (one client's card per call). A step whose inputs are unchanged is
  skipped.
- Progress list with step states, Stop, and Resume after a reload (queue in localStorage key `tt-sa-run`, in
  try/catch; never resumes by itself). Rate limited: waits 20 seconds, tries once more, then "redo later" and carries
  on. Claude withdrawn, storage full or a refused save stops the run. View-only: does not start.
- End summary table: tender (opens it in Screen), deadline, each client's verdict and score, flags for AI fit
  differing from the rules, deadline within 7 days, notice only with no pack read, redo later, failed step.
- Deviation from the brief: the screen step does not call `screenLead(quiet)`, because that resets the tender open
  in the Screen form. `saScreen` writes the same tender and lead fields directly and leaves the form alone. AI fill
  is skipped for a tender that is open in Screen with unsaved changes.

### 5. Early signals and Scotland / Wales notices (feeds builder's extra item)
- `noticesFromJson` accepts `package.tool` "signal" and "devolved" through `noticeFromFeed`: fields clipped (title
  300, buyer 160, description 1500), CPV 8 digits, regions only from REGIONS, dates checked, https links only, stage
  and code from fixed lists, nation only Scotland or Wales, signal type and reasons from fixed lists, client ids
  pattern-checked. The supplied client name is dropped; the card uses the client list's own name.
- `processInbox` passes the kind on; these are not shown as an automatic check and do not touch `scout/state`.
- A signal with no keyword fit is kept as a lead (never Rejected, never Check). A Scotland or Wales notice with no
  fit is left out and not written to Rejected. A signal whose OCID is already a lead adds `signal` to that lead.
- Card: "Early signal" pill and a line giving the notice type and the reason (top buyer of X, or buyer of an
  expected re-tender that suits X). Scotland and Wales leads show the nation and source. The client filter keeps a
  signal raised for that client. Both kinds are picked up by Screen all with AI like any notice.

### Small fix found while testing
- A stored lead's link is now used on the card only when it starts http or https (the live page would render a
  `javascript:` link from a stored lead). The Rejected tab card has the same pattern and was not changed.

## Stored shapes (all additive; old documents load unchanged)
- `tenders/<id>.explains[clientId]` = `{at, text (max 6000), truncated, inputsHash, verdict, score}`.
  `inputsHash` covers the tender and client parts of the prompt plus the verdict, not the day-to-day score detail.
- `tenders/<id>.aiFit.hash` (string, added by the batch); `tenders/<id>.aiDone` = `{fill: <hash of notice text>}`.
- `leads/<id>.explains[clientId]`: the same read-out shape, only while the lead has no tender.
- `leads/<id>.bidNotes[clientId]` = `{v:1, by:"claude", from:"explain", at, exAt, rec, verdict, score,
  reasons:[{t, nf?}], risks:[{t, nf?}], unknowns:[{t, nf?}], docs:[string], next:{t, nf?, date}, sig}`; after a hand
  edit `{v, by, from, at, exAt, rec, text, editedAt, sig}`. `nf` lists what was not found. The whole map is written
  with `update`, so clearing one client's note leaves the others. `updatedAt` is not touched.
- `leads/<id>.signal` = `{type, code, watched, matchedBy, why[], clients:[{id, why}]}`; `leads/<id>.nation`.
- `scout/digest` = `{sent: {clientId: ISO time}, prev: {clientId: ISO time or ""}, at}` (new document).
- localStorage `tt-sa-run` (per viewer): the batch queue and step states.

## Anchors (patch.py, in order)
1 `.pill.worth{...}` style line (CSS added after it). 2 `window.__tenderTriage = {Store, ` (code added before, hook
`w2` added). 3-4 `explain()` call and result lines. 5-8 `explainInner`, the read-out head, `renderExplain`,
`cardHTML` (saved read-out). 9 the "Not a fit" button in `leadCard` (note button). 10 `<div class="lead-acts">`
(notes). 11 `const title = L.url ?` (link check). 12 first line of `renderFindList` (editor hold, digest view).
13 `${screenAllHTML(f, today)}` (batch and Digest buttons). 14 `box.innerHTML = head + bulk` (run panel).
15-17 `onClick`, `onInput`, `onChange`. 18-23 `noticesFromJson`, `leadDoc`, `processInbox` (two), `findStore`
(two). 24-25 result line. 26 `FIND_SRC`. 27-30 `leadCard` pill, meta, no-fit text, signal line. 31-32 client filter
in `renderFindList` and `findVisibleNew`. 33-35 the `sample` and `downloads` answers, `subscribeAll`.

## Tests and results (made-up data: Northshire Council, Example Build Ltd, Sample Roofing Ltd)
- `node --check` on both inline scripts: OK. New network or eval tokens: none. `innerHTML` uses 51 to 56, all fed by
  the page's `esc`. Em dashes unchanged (12, all in the base page). Rebuild from base is byte-identical.
- Playwright, Chromium, stand-in `window.claude` (db kept in localStorage so reloads keep data, sample, downloads):
  - `t_notes.js` 47/47: buttons only on Go, Review and re-tender rows; no call before a press; one call per press;
    prompt for client A holds nothing from client B's card and the reverse; note saved, shown after reload; note
    from a saved read-out with no call; figure, year, count and accreditation flags; unreadable reply; rate limit;
    storage full then Save note; edit while a background update arrives; copy; clear; hostile markup in lead title
    and in Claude's reply shown as text; Claude refused; no Claude; view-only.
  - `t_digest.js` 28/28: each period, grouping and order, 7-day flag, Watch left out, other client absent, email
    text, clipboard HTML (as made and as read back), download, hostile title escaped in all three, http/https links
    only, Mark as sent, since-last-digest after it, empty digest, reload, no Claude call.
  - `t_sa.js` 52/52: count and confirm line, no call before Start, batch order, step order, quick model for fill,
    fit sent only non-ruled-out clients, one client per Explain, saved fields, summary flags, open Screen form
    untouched, saved read-out after reload, note from it with no call, stale marker, skip done steps, manual
    Explain saves, cap of 20 with 9 left, Stop, reload, Resume without repeats, rate limit once and twice, Claude
    withdrawn, no Claude, view-only.
  - `t_feeds.js` 21/21: signal and devolved documents in the shapes from feeds.md, including junk and hostile
    fields; nothing in Rejected; signal added to an existing lead; cards; client filter; same documents again;
    both kinds through Screen all with AI.
  - `t_old.js` 6/6: same seed through base.html and index.html with no Claude: every lead card byte-identical, same
    documents written by the re-tender and automatic-check routes, same tabs and result line; no console errors.
  - Console errors: none in any run. Screenshots checked at 1300 px and 390 px (no sideways scroll).

## Not tested
- The real database, real Claude replies, real clipboard in the claude.ai frame, real volumes.
- Whether real Explain replies always keep the five headings. If not, the note says it could not be read.
- `Store.update` on a real document is assumed to replace a top-level field (as the page already relies on).
- Two people writing notes on the same lead at once: the last write of the `bidNotes` map wins.
- The digest and note views on a real phone; the downloads prompt.
- `scout/digest` against the real access rules.

## Limits to know
- Only the first four client rows of a lead are shown by the page, so only those get a note button.
- A signal lead with no keyword fit is not in the digest (the digest lists fits only).
- The manual "Check fit with AI" on Screen still sends every client, as before; only the batch narrows it.
- The note's recommendation follows the rule verdict; Claude's read-out supplies the wording.
- Rate-limit wait is 20 seconds (`SA.wait`); the estimate of calls for new notices is a guess from the lead-level fit.

## Publish-time notes
1. Capabilities are unchanged: `db`, `sample`, `downloads`, `mcp` as now. Omit `capabilities` on the redeploy.
2. If the live page has moved, copy it to base.html and run patch.py; it stops on any anchor that no longer matches.
3. Publish this page before the scheduled check starts writing `sg-` and `dv-` inbox documents (an old page sends
   them down the AI route). Same order rule as last round.
4. The scheduled job lists the whole `scout` collection: it will now also see `scout/digest`. cloud_run reads
   scout documents by name, so the extra document should be ignored; worth one look on the first run.
5. three-suite skill notes: add the new fields above, `scout/digest`, and the two inbox kinds.
6. First use writes nothing by itself: notes, read-outs and digest dates appear only after a press.
