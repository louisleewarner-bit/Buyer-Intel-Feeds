# Build notes: finding ("Expected re-tender" leads, plus bid header fields)

Files changed: up/ledg3r/index.html (+5.1 KB), up/fish3r/index.html (+8.4 KB, limit was 12), up/scripts/cloud_run.py,
up/scripts/prospect_sync.py, new up/scripts/retender_attach.py. Nothing published, no database read, no task changed.

## What changed

### Ledg3r
- `rwPack(a)`, `rwAdd(map, a, today, to)`, `rwSave(map, chunks)`, `rwMeta()`, `rwLive()`, `rwLiveSoon()`, const `RW_FIELDS`
  (placed after `fwSave`). `packRecs(recs, per)` gained an optional rows-per-document (default 300 as before).
- `compactArchive`: collects non-framework contracts ending within 24 months from every archived period and the stored
  awards, saves them after the frameworks list, and adds a sentence to the Done note. A failure here is caught: every
  existing save has already finished and the note says to press Compact archive again.
- After each import (`importText` and the inbox run, beside `intelRefreshSoon`): `rwLiveSoon()` rewrites the stored
  awards' part only when it has changed (one read of `renewstats/meta`; no write when the signature matches).
- "Export as notices" files (contracts and frameworks) now start `{"tool":"ledg3r", ...}` so Fish3r reads them in full.
- Untouched: `intelCeilFix`, `intelAdd/Pack/Save/Refresh`, buyerintel shards. Renewals tab unchanged.
- Test hooks added to `window.BI`: rwAdd, rwPack, rwSave, rwLive, rwMeta, compactArchive, isCeiling, CMP.

New Ledg3r documents (collection `renewstats`):
- `renewstats/sNN` `{kind:"renewstats", n, gz}`: archive + stored awards, built by Compact archive (1,500 rows a document,
  split further if over 220,000 characters).
- `renewstats/lNN` `{kind:"renewstats", live:1, n, gz}`: stored awards only, rewritten after imports.
- `renewstats/meta` `{kind, builtAt, shards, n, from, to, chunks, fields, liveAt, liveShards, liveN, liveSig}`.
- Row (array): key, ocid, title, lot, buyer key, buyer name, contract end, latest possible end, value (null when not
  stated or when `isCeiling`), vat, ceiling 0/1, [up to 3 supplier names], cpv, regions, url, award date, procedure,
  description (300), supplier count, contract start.

### Cloud
- `retender_attach.py --renew DIR --fw DIR --config FILE [--state FILE] --out DIR [--now YYYY-MM-DD]`. Standard library,
  prints one line of counts. Contracts ending in 6 to 18 months, frameworks 6 to 24; must match a `scout/config`
  pattern (strong on title + lot + description, looser ones on title + lot; frameworks on title + lot). Per-supplier
  rows of one contract (same buyer, title, lot, end) become one entry with the incumbents joined. A contract shorter
  than 12 months with no term wording is kept only on a strong match. Cap 150 a run, soonest end first.
- Writes `inbox/rt-<yyyymmdd>-<n>` `{at, by:"cloud", kind:"retender", total, live, package:{tool:"ledg3r", notices}}`
  (140,000 characters a document) and the register `scout/retender` `{sent:{<lead id>: <end date>}, at, built, fwBuilt}`.
  An entry is sent again only when its end date changes. Register entries drop out 6 months after the end.
- `cloud_run.py` part D: runs only when `bi/renewstats` or `bi/fwstats` exists AND `retender_attach.txt` is in the
  scripts folder; otherwise no output line at all. Wrapped in try/except. Adds one `retender:` line. `--skip-check`
  and every existing line are unchanged (checked against the original script on the same folders).

### Fish3r
- New: `noticeFromLedger`, `rtShift`, `rtCore`, `rtWords`, `rtMatch`, `retenderHTML`, `rtDefend`, `bidHead`.
- Changed: `noticesFromJson` (branch on `tool === "ledg3r"`; the AI route is untouched), `leadDoc` (carries `retender`),
  `leadOpen` (closed 6 months after `maxEnd || end`), `findStore` (never Check or Rejected; update when the end moves;
  hint), `leadCard` (stage "Expected re-tender", "Re-tender likely from <date>" or "now", the contract line, Defend
  pill), `leadText`, `leadTender` (fills Incumbent), stage filter option "Expected re-tender", `processInbox`
  (`kind:"retender"` documents are not shown as an automatic check), Find result line, `FIND_SRC`.
- Lead fields: `retender {end, maxEnd, from, incumbent[], suppliers, awarded, ceiling, type}`, `source:"ledg3r"`,
  id/ocid `bi-renewal-<award key>` or `bi-fw-<framework key>`; on a matching new tender `retenderOf` + `changed`.
- Hint rule (slightly tighter than the outline, to avoid noise on big buyers): same buyer, and either three shared
  title words, or a shared four-digit CPV plus one shared title word. Closest title wins. Nothing is merged.
- Test hooks added: Store, noticeFromLedger, rtMatch, retenderHTML, rtDefend, leadDoc, leadOpen, leadCard, ffPass,
  bidHead, trackBase, syncPipeDeadline.

### Part B: exact field names (for checking against the hub builder)
- Fish3r `pipeline/<id>` (written by `trackBase`, kept in step on tender save by `syncPipeDeadline(tid, deadline, d)`):
  `clarificationDeadline` (YYYY-MM-DD or ""), `decisionDeadline` (same), `weighting` ({quality, price, socialValue}
  or null), `totalValue` (number or null), `link` (string), `lots` (list of lot NAMES, up to 12).
  Already there: `reference`, `lot`, `tenderId`.
- Hub `prospects/<id>` (written by prospect_sync.py): `clarificationDeadline`, `decisionDeadline`, `weighting`
  (only numeric quality/price/socialValue), `value` (from `totalValue`). Each is present ONLY when the pipeline entry
  has it. Already there: `reference`, `lot`, `tenderId`, `url`. `url` now falls back to the pipeline `link` (https
  only) when no lead gives one. `lots` is not sent to the hub.

## How to use it (owner)
1. Open Ledg3r and press Compact archive once (History tab). The Done note ends "... contracts ending within 24 months
   listed for Fish3r".
2. The next scheduled check sends matching contracts to Fish3r. Open Fish3r: they appear on Find as
   "Expected re-tender", with who holds the contract, when it ends and "Re-tender likely from".
3. "Defend" means one of your clients holds the contract now. Use the Stage filter "Expected re-tender" to see them alone.
4. Dates are a guide: buyers extend contracts. If the end date moves, the lead updates and says so.
5. When a real tender from the same buyer for similar work arrives, both cards say so. Dismiss the old one yourself.

## Tested (made-up data only: Northshire Council, Example Build Ltd)
- `node --check` on every inline script of both pages: pass. `py_compile` on all five scripts: pass.
- retender_attach.py, 3 renewals shards + 1 stale shard + live shard + frameworks, `--now 2026-12-07`:
  "contracts listed 10, frameworks listed 3, in the window and naming a client's work 6, short one-off jobs left out 1,
  already sent 0, sent now 6 ..." -> one inbox document, register with 6 ids; two supplier rows joined; live row beat
  the archive row; ceiling row sent with value null. Second run with the register: "sent now 0", plan `{"writes":[]}`.
  End date moved: "sent now 1 (end date moved 1)". No lists: "no renewals list in Ledg3r yet: press Compact archive once".
- cloud_run.py plan/finalize with `--skip-check`: with lists, adds the two writes and the `retender:` line; register
  present -> `NEED page scout retender` and `if_version`; no folders -> output identical to the original script's;
  lists but no retender_attach.txt -> silent; no scout config without `--skip-check` -> existing message, no crash.
- prospect_sync.py before and after on the same folders: old-style entry already on the hub -> no write in both;
  entry with all new fields -> same document plus the four new fields and the `link` url.
- Ledg3r in Chromium (no database): rwAdd keeps contract, drops past/far/no end/framework/unknown buyer; Compact
  archive on one archived period + stored awards wrote `renewstats/meta` and `s00` (3 rows) and still wrote buyerintel
  (ceil 1), fwstats, buyerstats, supplierstats; rwLive with a stand-in database: writes l00 + meta, 0 writes on a
  repeat, rewrites after a new award, creates meta when missing; rwSave keeps the live fields. Page renders, same two
  console errors as the original (schema.json cannot be fetched from a file).
- Fish3r in Chromium (no database): the script's real inbox document through `processInbox`: 7 kept, 1 no fit, 0
  rejects, 0 Check, inbox emptied; same document again: 7 seen, 0 new; moved end: 1 updated, "Contract end moved to
  31 Jul 2028"; new tender, same buyer: hint on both, other buyer none; closed 6 months after the latest end; hostile
  HTML and a javascript: link in a notice are escaped/dropped; AI and OCDS routes unchanged; Ledg3r's own export file
  read with incumbent and dates; scoring shows "Client is the incumbent". Five ordinary cards (UK1, UK2, UK3 urgent,
  UK4, no code) are byte-identical to the original page's. 0 console errors. Screenshot checked.

## Not done / limits
- Renewals tab in Ledg3r still shows stored awards only (the optional archive rows were left out).
- Not tested against a real database, real volumes or the real scheduled job.
- A re-tender Fish3r judges "no fit" is not offered again after client details change (only when its end date moves).
  To re-test everything, delete Fish3r `scout/retender`; existing leads then show as "seen before".
- The script cannot count awards with no end date (they never reach `renewstats`).
- The bid header fields refresh when a tender is saved or tracked again; old pipeline entries get them then.
- The Opportunities report still calls these leads "Pipeline" with "Tender expected <date>".

## Coordinator at publish time
1. Order: Fish3r page FIRST (an old Fish3r would read an `rt-` inbox document through the AI route and make poor
   leads), then Ledg3r, then the script files, then the task prompt.
2. Supporting files beside the Fish3r page: add `retender_attach.txt`; replace `cloud_run.txt` and `prospect_sync.txt`.
3. Scheduled task prompt (Job 1, step 1), add:
   - ArtifactData `list` (read only) on LEDG3R collection `renewstats`, out_dir `/tmp/cr/in/bi`, and the same for
     `fwstats` (so files land in `/tmp/cr/in/bi/renewstats/*.json` and `/tmp/cr/in/bi/fwstats/*.json`). Use a limit
     that covers every shard (meta says `shards` + `liveShards`); a missing shard is skipped, not an error.
   - `retender_attach.txt` in the `paths` read from Fish3r into the scripts folder.
   - Fish3r `scout` must include the document `retender` (it does if the whole `scout` collection is listed).
   - Report the new `retender:` line with the others. Counts only, as before.
4. three-suite skill: add `retender_attach.py` to scripts/, replace `cloud_run.py` and `prospect_sync.py`, document
   the two extra Ledg3r reads, the `retender:` line, inbox `kind:"retender"`, and the register `scout/retender`.
5. First run after publishing rewrites each open hub prospect that has any new field (one batch, version checked).
