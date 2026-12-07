# Stage: finding and screening (Fish3r and Ledg3r V2.0)

Read-only audit, 7 Dec 2026. F = SP/work-fish3r/publish.html (797 KB, 8,564 lines). L = SP/work-ledg3r/publish.html
(521 KB, 5,058 lines). Scripts = SP/skillpack-v2/skills/three-suite/scripts/. Line numbers are for these copies.
No app database was read; statements about data volumes are therefore unknown and flagged as such.

## 1. What the apps do today

### Fish3r (finds notices, screens them per client, pipeline)
Collections (S at F:2261): `clients`, `settings`, `tenders`, `pipeline`, `prospects`, `leads`, `rejects`, `inbox`,
`scout` (docs `config`, `state`, `request`, `removed`), `alerts`, `access`.

- Notices in: paste, file, AI read, or the scheduled check. `parseFindInput` F:5995 -> `noticesFromJson` F:5857
  (OCDS releases via `noticeFromRelease` F:5812; a `{notices:[...]}` file via `noticeFromAi` F:5988) -> `findStore` F:6219.
- Scheduled check: `syncScoutConfig` F:7430 saves each client's patterns to `scout/config` (`scoutPatterns` F:7420).
  The cloud script `fish3r_check.py` reads Find a Tender and Contracts Finder, keeps releases that match, and writes
  `inbox/chk-...` docs `{at, pages, total, live, partial, windowTo, by, package:{releases}}` (max about 150 KB each).
  `processInbox` F:7442 turns each into notices, runs `findStore`, deletes the inbox doc.
- `findStore` F:6219: one lead per `noticeKey` F:5776 (ocid, else `fts-<noticeId>`, else Contracts Finder guid, else a
  hash of title and buyer). An existing lead is updated only when the stage moves on or the deadline or value changes.
  New notices go through `fitsFor` F:6162 (per client, minimum score `FIND_MIN` 40). No fit: written to `rejects/` when
  the notice names a client's work; big ones come to Find marked Check (`worthCheck` F:6825).
- Lead document (`leadDoc` F:6199): title, buyer, desc, cpv, regions, value, deadline, expected, stage
  (tender / engagement / pipeline), code, urgent, ocid, noticeId, url, published, framework, lots, source, deadlineFrom,
  status (new / saved / screened / dismissed, plus `archived`), tenderId, addedAt, updatedAt, and later `intel`, `check`,
  `changed`. There is NO incumbent or contract-end field on a lead.
- Screening: `leadTender` F:6012 builds a tender from a lead; scoring factors at F:1207 use `t.incumbent`
  (client is incumbent 100%, another incumbent takes 40 off competition) and `t.expectedTender`.
- Learning already present: "Not a fit" on each card (`nofitHTML` F:6610, `applyNofit` F:6616) adds won't-do words to
  the client; Rejected tab with near-miss reasons (`rejectReasons` F:6827); "Second look" rescue (`RESCUE_MIN` F:5759);
  a "why was this not shown" lookup (`whyLookup` F:6497).
- Find filters: status, client, sort, value, closing, regions, stage, verdict (F:2272, test at F:6768).

### Ledg3r V2.0 (awards database)
Collections: `awards` (live, on the watch list), `archive` + `archiveindex` (older awards, gzip packs by period),
`orgs`, `watch/config`, `state`, `runs`, `inbox`, `buyerstats`, `supplierstats`, `fwstats`, `buyerintel`, `aliases`,
spend collections. Hard limit: 25,000 records (`DB_CAP` L:4679). Saved docs are kept under about 240,000 characters
of gzip-base64 (L:2400, `packRecs` L:2152).

- Renewals tab (`viewRenewals` L:3321, `renewalsList` L:3281): contracts whose stated `contractEnd` falls in a window
  (3 to 18 months by default; also 0-3, 0-12, 0-24), with incumbent, value, latest possible end, and "Re-tender likely
  from" = end minus 12 months (`retenderHtml` L:3295). Source is `viewAwards()` L:1703: LIVE awards only.
- Frameworks mode (`fwList` L:3119, `frameworksPanel`): frameworks, DPSs and lists ending in 12/24/36 months, built
  from EVERY archived period at Compact archive (`fwAdd` L:3053, `fwSave` L:3081 -> `fwstats/sNN` + `fwstats/meta`).
  Re-procurement guide = end minus 18 months (`fwReproc` L:3115).
- Repeats tab (`viewIncumbents` L:3225, `incTargets` L:3028): renewals that look closed to an entrenched incumbent, and
  the list that gives a way in.
- Exports: CSV, JSON, and "Export as notices" (`exportRenewals` L:3312, `noticeOf` L:3299, `fwNotice` L:3164): a
  `{notices:[...]}` file with ocid `bi-renewal-<award key>` / `bi-fw-<key>`, stage `pipeline`, `expected`, `incumbent`,
  `contractEnd`, `buyerIntelKey`.
- Buyer intel for the suite: `intelAdd` L:2373, `intelPack` L:2388, `intelSave` L:2395 write `buyerintel/s00..s23` +
  `buyerintel/meta` at Compact archive (`compactArchive` L:2477); `intelRefresh` L:2412 adds new awards after each
  import. Fields per buyer: k, n, c (core name), a (awards), v [total, median, min, max, count], s (top suppliers),
  cpv (top 6, five digits), last, recent (10 awards). NO contract end dates.

### Hand-offs between the two (and onward)
1. Ledg3r `buyerintel` -> Fish3r `leads/<id>.intel`: `cloud_run.py` part C runs `intel_attach.py`, matching on
   `core_name(buyer)`. Fish3r shows it with `buyerIntelHTML` F:6642 (awards, median, usual winners, size fit).
   This is the only automatic link, and it carries nothing about renewals.
2. Ledg3r "Export as notices" file -> Fish3r paste/file import. Manual, and LOSSY: `noticesFromJson` F:5862 sends every
   `notices` entry through `noticeFromAi` F:5988, which reads `summary` (not `desc`), `location` (not `regions`), sets
   `expected: ""` and `ocid: ""`, and drops incumbent and contractEnd. So a renewal imported this way loses its
   description, region, expected date and its stable id (the key falls back to a title hash), and `leadOpen` cannot
   tell it from an undated tender. Also Ledg3r sets `expected` to the contract END, while Fish3r reads `expected` as
   "tender notice expected", so even a faithful import would show the wrong date.
3. Fish3r -> hub: `prospect_sync.py` (pipeline and leads to hub prospects, hub runs back to pipeline stages).
4. Fish3r `recordAwards` F:7788 keeps award releases seen by the check; Ledg3r is not written to by Fish3r.
5. Cloud job layout: skill `three-suite` Job 1 reads Fish3r `scout`, `inbox`, `pipeline`, `leads`, hub collections,
   and Ledg3r `buyerintel` (read only), then runs `cloud_run.txt` (stored as a file beside the Fish3r page with
   `fish3r_check.txt`, `prospect_sync.txt`, `intel_attach.txt`). Writes go out as batches of up to 50 entries / 700 KB.

## 2. What the research says matters at this stage

Most public material is from vendors of tender-tracking tools; treat numbers as claims, not measurements.
1. Work done before the notice decides most outcomes. One vendor study reports a 4% win rate on "cold" published
   tenders; another cites the APMP claim that most outcomes are shaped before the tender is released.
   https://www.stotles.com/resource/blog/successful-government-suppliers
   https://stotles.com/resource/blog/the-work-that-wins-the-bid-happens-before-the-rfp-exists
2. Contract end dates are the standard early signal: suppliers are advised to build a 12 to 24 month pipeline from
   expiring awards, with engagement 12 to 18 months before tender.
   https://www.trackerintelligence.com/?p=34007
   https://www.tussell.com/insights/what-is-pre-tender-intelligence-predicting-tenders-getting-in-early
3. Official early notices do not cover most work. A pipeline notice is only required from authorities spending over
   GBP 100 million a year, and only for contracts over GBP 2 million; planned procurement notices and market
   engagement are optional. Smaller buyers and smaller contracts (the usual SME range) give no formal warning, so
   award end dates are the only systematic signal there.
   https://www.gov.uk/government/publications/procurement-act-2023-short-guides/uk1-the-new-pipeline-notice-html
   https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-plan-phase/guidance-pipeline-notice-html
4. Incumbents hold a real advantage at re-tender (older US figures put incumbent wins at roughly 50 to 70%), so a
   re-tender lead must name the incumbent and say whether the client IS the incumbent (defend) or is not (needs a way
   in). No rigorous UK figure was found.
   https://civiciq.com/blog/how-incumbents-win-government-contracts
5. Stated end dates slip: contracts are extended where the original terms allow it, and late re-tendering is a known
   cause. An "expected re-tender" must be shown as a guide with the latest possible end, never as a deadline.
   https://cms.law/en/gbr/legal-updates/risks-of-brexit-extensions-for-public-contracts
6. Selective bidding matters: in a survey of 500 UK firms, 56% had win rates under 40%, and the high performers did
   more upstream capture and stricter qualification. Early leads only help if they stay few and well matched.
   https://dev.to/bid_solution/pushing-beyond-the-status-quo-bid-solutions-1ncl
   https://info.mercell.com/en/procurement-insights/bid-no-bid-public-procurement

## 3. Gaps, ranked

1. No renewal ever reaches Fish3r on its own. The knowledge sits in Ledg3r; the per-client matching sits in Fish3r.
   The only bridge is a manual file that Fish3r reads badly (hand-off 2 above).
2. Ledg3r's Renewals (contracts) only covers live awards. Awards are archived by award date (`archCandidates` L:2150),
   so long contracts awarded two to four years ago, exactly the ones ending soon, drop out of Renewals unless their
   period is loaded by hand. Only frameworks are rebuilt from the whole archive (`fwstats`).
3. Ledg3r matches on one watch list, not per client. It cannot say "this renewal suits client X" or "client X is the
   incumbent". Fish3r can (`fitsFor`, `isClient` F:1799) but has no incumbent or end date on a lead.
4. Fish3r's early-stage view depends on official UK1/UK2/UK3 notices, which most smaller buyers never publish.
5. When the real tender appears it has a new ocid, so nothing ties it back to an earlier expected re-tender lead.
6. Smaller: cross-portal duplicates (the same tender on Find a Tender and Contracts Finder has different ids;
   `noticeKey` only falls back to title and buyer when there is no id). Learning from rejections is one-way (won't-do
   words only; nothing suggests new keywords from saved leads).

## 4. Verdict on "Re-tender early warning"

PARTLY THERE. Ledg3r has the radar (Renewals, frameworks list, Repeats, a notices export) and Fish3r has every piece
needed to receive it (pipeline stage, `expected`, incumbent scoring, the inbox route, a cloud job that already reads
Ledg3r). What is missing is the join, plus archive coverage. The join is small because both ends exist.

Alternatives considered:
- Learn from saved/rejected leads: half built already (Not a fit, Rejected tab, Second look, why lookup). The missing
  half (suggest keywords from saved leads) is a tuning gain on notices the user already sees.
- Weekly "what you missed": largely covered by the Rejected tab and the why lookup; a digest script already exists.
- Better dedupe: real but minor; costs a few duplicate cards.
None of these produces work earlier. The research is consistent that timing is the biggest lever, and for buyers
below the pipeline-notice thresholds award end dates are the only source.

RECOMMENDATION: build Re-tender early warning, as a three-part change (Ledg3r shard, cloud script, Fish3r intake).

## 5. Build outline

### Route (cheapest reliable)
Ledg3r builds a compact `renewstats` list -> the existing scheduled Job 1 reads it with one more read-only `list`
call -> a new script `retender_attach.py` filters it with the client patterns Fish3r already publishes in
`scout/config` and writes ONE inbox document -> Fish3r's existing `processInbox` -> `findStore` does the per-client
fit and creates the leads. No new page-to-page link, no new credentials, Ledg3r stays read only to the job.

### A. Ledg3r: publish the renewals list
- New `rwAdd(map, rec, today)` beside `fwAdd` L:3053: keep a record when `contractEnd` is between today and today plus
  24 months, `!isFwRec(rec)` (frameworks already travel in `fwstats`), buyer key not "unknown". Key by `rec.key`.
- New `rwPack(a)` (array form, like `fwPack` L:3066): [key, ocid, title(200), lot(120), buyer.key, buyer.name,
  contractEnd, maxEnd, amount or null, vat, isCeiling 0/1, up to 3 supplier names, cpv (4), regions (3), url,
  awardDate, procedure, description(300)].
- New `rwSave(map, chunks)` copying `fwSave` L:3081: `packRecs` -> `renewstats/sNN` `{kind:"renewstats", n, gz}` and
  `renewstats/meta` `{builtAt, shards, n, from, to, fields}`. Call it in `compactArchive` L:2477: `rwAdd(rwagg, rec,
  today)` in the per-record loop at L:2492 and for live awards next to L:2530, then `await rwSave(...)` after
  `fwSave` L:2533.
- Keep it fresh between compactions: after each import (where `intelRefreshSoon` L:2410 is called) rebuild one doc
  `renewstats/live` from `S.awards` only. Same guard conditions as `intelRefresh` L:2412. The script merges archive
  shards and `live` by key.
- Optional and worth it: let `renewalsList` L:3281 also show the saved archive rows (as `fwAll` L:3090 does), so the
  Renewals tab itself stops missing archived contracts. Add a line to the note at L:3340 saying how many came from
  the archive list and when it was built.
- Limits: a handful of extra documents against the 25,000 cap; each under 240,000 characters. If the list is huge,
  `packRecs` splits it. Do not put end dates into `buyerintel` shards: they are already trimmed to fit (L:2400).

### B. Cloud: `retender_attach.py` and `cloud_run.py` part D
- Job 1 step 1 adds: ArtifactData `list` on LEDG3R `renewstats` and `fwstats` -> /tmp/cr/in/bi/; and
  "retender_attach.txt" in the `paths` read from Fish3r. Add the script name to the copy loop in `plan()`.
- Script inputs: `--renew DIR --fw DIR --config f3/scout/config.json --state f3/scout/retender.json --out DIR --now`.
  Steps: unpack shards (same gzip/base64 code as `intel_attach.py`); keep contracts ending 6 to 18 months out and
  frameworks ending 6 to 24 months out (constants at the top); test title + lot + description against the compiled
  `scout/config` patterns (reuse `compile_patterns`/`test` from `fish3r_check.py`: strong on full text, weak on
  title); drop keys already in `retender.json` with the same end date; cap at 150 per run, soonest end first.
- Output: one write `inbox/rt-<yyyymmdd>` = `{at, by:"cloud", kind:"retender", total, live, package:{tool:"ledg3r",
  notices:[...]}}` (keep under 150 KB, split if needed) and one write `scout/retender` `{sent:{key:end}, built, at}`
  (versioned, so add it through `add("page", w, True)` when it exists). Print counts only, as the other scripts do.
- Notice shape (full Fish3r lead shape, not the AI shape): title "Expected re-tender: <title>", buyer, desc (a plain
  sentence: ends, can be extended to, incumbent, value, awarded; then the original description), cpv, regions, value,
  deadline "", expected = end minus 12 months (frameworks: minus 18; DPS: none), stage "pipeline", code "", ocid
  "bi-renewal-<key>" or "bi-fw-<key>", url (the award notice), framework, lots, source "ledg3r", plus
  `retender: {end, maxEnd, incumbent:[names], awarded, awardUrl, ceiling}`.
- If `renewstats/meta` is missing, print "no renewals list in Ledg3r yet: press Compact archive once" and write nothing.

### C. Fish3r: intake, card, screening
- `noticesFromJson` F:5862: when `pkg.tool === "ledg3r"` map with a new `noticeFromLedger(x)` that validates and
  clips every field (title 300, buyer 160, desc 1500, cpv 8 digits, regions against `REGIONS`, ISO dates, https url,
  ocid must start `bi-renewal-` or `bi-fw-`) and keeps `retender`. Return `source: "ledg3r"`. Leave `noticeFromAi`
  alone. The same branch then fixes the manual "Export as notices" file if Ledg3r adds `tool:"ledg3r"` to it and
  sets `expected` to the re-tender date rather than the end date (`noticeOf` L:3305, `fwNotice` L:3167).
- `processInbox` F:7442: when `d.kind === "retender"` set `r.kind = "retender"` (not "auto") and skip the scout
  state write (already skipped: source is not fts/cf).
- `leadDoc` F:6199: carry `retender` when present. `FIND_SRC` F:5756: add `ledg3r: "Ledg3r"`.
- `findStore` F:6219: (a) never write a `retender` notice to `rejects/` and never mark it Check; count it as no fit
  only; (b) for an existing lead with `retender`, update when `retender.end` or `maxEnd` changed, with `changed:
  "Contract end moved to <date>"`; (c) when a NEW tender-stage notice arrives, look for an open `retender` lead with
  the same core buyer name and a shared four-digit CPV or three shared title words; if found, set on the new lead
  `changed: "Looks like the re-tender of a contract you were watching"` and store `retenderOf: <lead id>`; set the
  old lead `changed: "Tender may now be out"`. Do not merge or delete automatically.
- `leadCard` F:6652: stage text "Expected re-tender"; a line under the title: "Current contract ends <date>
  (can run to <maxEnd>). Held by <incumbent>. Award notice." and, when `isClient(incumbent, c)` for a fitting
  client, a "Defend" pill. Say "guide only: the buyer may extend". `buyerIntelHTML` already adds the buyer line.
- Find filter: add "Expected re-tender" to the stage filter options (test at F:6768: treat `L.retender` as its own
  stage value), so the list can be shown on its own and New is not swamped.
- `leadTender` F:6012: set `t.incumbent` from `retender.incumbent` and `t.expectedTender = L.expected`, so the existing
  relationship and competition factors (F:2055-2064) score it properly and pipeline reminders (F:4732) ask "is it
  out yet?" when the expected date passes.
- `leadText` F:6004: add "Current contract ends" and "Incumbent" lines so AI screening sees them.

### Edge cases
- Extended contracts: show both dates; when the end passes with no tender seen, leave the lead and let the existing
  expected-date prompt ask. Leads with no deadline never auto-close (`leadOpen` F:6203), so add: a `retender` lead
  whose `maxEnd || end` is more than 6 months past is treated as closed.
- Dismissed then purged (`purgeDismissed` F:6377): the `scout/retender` sent register stops it coming back.
- One award row per supplier or per lot: Ledg3r keys are per award; group in the script by buyer + normalised title
  + end date and join the incumbents, or the same contract appears several times.
- Call-offs and short one-off works (no recurring need): keep contracts of 12 months or longer, or with term words
  (Ledg3r `RE_MTC` L:2990); show shorter ones only when the pattern match is strong.
- Buyer renamed or merged: match on the award's own buyer name; `intel_attach` core-name matching is unchanged.
- Client edits keywords: `scout/config` changes, so allow a full re-test when its `sig` differs from the one stored in
  `scout/retender` (only unsent keys are added).
- Missing end dates: many awards state none (Ledg3r counts them at L:3331). Report the count in the script summary.

### Test with made-up data
- Script: build three fake `renewstats` shards (gzip of 10 packed rows: one inside the window matching a pattern,
  one outside, one framework, one duplicate per supplier, one with no end) and a fake `scout/config`; run with
  `--now`; assert one inbox doc, the right keys, the sent register, and a second run writing nothing.
- Fish3r (private test copy, made-up client): `window.__tenderTriage.noticesFromJson({tool:"ledg3r", notices:[...]})`
  then `processInbox` (both exposed at F:8475). Check: lead appears as Expected re-tender with the incumbent line;
  not in Rejected when no client fits; a second identical inbox doc gives "seen"; changing `retender.end` updates;
  a made-up tender for the same buyer and CPV shows the "re-tender of" hint; screening shows the incumbent filled in.
- Ledg3r (test copy): import a few made-up awards with end dates, press Compact archive, confirm `renewstats/meta`
  and that the Renewals count matches; Ledg3r exposes `renewalsList`, `renewalRow`, `noticeOf` for the console (L:5046).

### Must not break
- `noticeFromAi` and the AI/paste route; OCDS inbox docs; `scout/state` window tracking in `findStore` F:6266.
- Rejected tab volume and `rejGone`; `prospect_sync.py` (a saved re-tender lead has no deadline: confirm it is passed
  to the hub as an early-stage prospect or skipped, not given a blank deadline row).
- `intel_attach.py` (leaves `retender` alone; it only updates `intel`).
- Ledg3r Compact archive order and its "nothing removed until saved" checks; buyer intel shards and their 240,000 limit.
- Cloud limits: inbox docs about 150 KB; 50 writes / 700 KB per batch; `INBOX_FULL` at 120 waiting docs; Fish3r
  `leads` is read with limit 1000 per page, so keep re-tender leads to a few hundred at most.
- Confidentiality rule of the skill: scripts print counts only.

### Size and limits seen
- Fish3r page 797 KB, Ledg3r 521 KB (publish limit 16 MB; no problem). The Fish3r change is roughly 60 to 90 lines.
- Ledg3r database 25,000 records; saved documents kept under about 240,000 characters.
- Fish3r storage can fill ("Storage is full" F:2255); each re-tender lead is about 2 KB.
