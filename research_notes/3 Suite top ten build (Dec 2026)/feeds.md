# Build notes: Scotland / Wales / NI coverage, and pre-tender signals for watched buyers

7 Dec 2026. Local only: nothing published, no scheduled task changed, no commit, no database read. Made-up test data only.

## 0. One correction to the brief
The brief says the check fetches notice feeds through the Buyer Intel Feeds MCP server and saves them under the input
folder. The scripts do not work that way: `fish3r_check.py` reads Find a Tender and Contracts Finder itself with
`urllib` (the three-suite skill says Job 1 "needs a shell that can reach" both hosts), and the input folder holds only
app documents. The MCP server (`server.mjs`) is a host-allowlisted fetch proxy (`feeds_fetch {url, chunk}`) used by
Ledg3r; it has no feed definitions, so "adding a feed" means adding a host. I built for both routes (section 3).

## 1. What each source covers
- Find a Tender (already read): above-threshold notices UK-wide, and Procurement Act 2023 notices (UK1 to UK17) from
  bodies under the Act: England, Wales (from 24 Feb 2025, through Sell2Wales) and Northern Ireland, including
  below-threshold tender notices where the Act requires them. Scotland's devolved bodies are NOT under the Act: only
  their above-threshold notices are passed on.
- Contracts Finder (already read): England-focused, lower-value notices.
- Missed today: Scottish below-threshold notices (the largest gap), Welsh "site" notices below the Act's publication
  floors, and NI notices that never leave eTendersNI / eSourcing NI.

### Public Contracts Scotland: works
- `https://api.publiccontractsscotland.gov.uk/v1/Notices?dateFrom=mm-yyyy&noticeType=N&outputType=0` (docs at `/v1`).
  No login. One calendar month and ONE notice type a call; OCDS 1.1 release package; Open Government Licence.
- Types used: 2 contract notice, 5 utilities, 21 social and other services, 102 website contract notice (below
  threshold; the busiest list); early: 1 prior information notice, 4 utilities PIN, 101 website PIN.
  (3, 103, 104 are awards: not read.)
- Limits: no "since" filter and no paging (whole month each time, about 0.2 MB for type 102); release `date` is a day,
  not a time; a month with no notices returns a package with no `releases` key; buyer ids are portal-local (`org-12`);
  OCIDs (`ocds-r6ebe6-…`) differ from Find a Tender's, so the two cannot be joined by id.
- Shape (field names): `ocid, id (rls-N-DEC123456), date, tag [tender|planning], buyer {id, name}, parties[] {id, name,
  roles, identifier.legalName, address.region}, tender {id, title, description, status active|planned, classification,
  items[].deliveryAddresses[].region, lots[], value, tenderPeriod.endDate, communication.futureNoticeDate,
  techniques.hasFrameworkAgreement, documents[] {documentType contractNotice|plannedProcurementNotice, url}}`.
  The public notice link is the document url `https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=…`.

### Sell2Wales: same API, failing at the moment
- `https://api.sell2wales.gov.wales/v1/Notices?dateFrom=mm-yyyy&noticeType=N&outputType=0&locale=2057` (same software;
  OCIDs `ocds-kuma6s-…`). Types: 2, 5, 21, 51 website invitation to tender; early 1, 4, 52 website PIN, 201 UK1 pipeline.
- On 7 Dec 2026 every list call with notices in it returned HTTP 500 "Error converting data type nvarchar to float"
  (a fault on their side; the same from the alternative host named on their help page). Only empty months answered.
  The run therefore reports `wales: unavailable`. The Welsh normaliser is tested on made-up data in the documented
  shape only, never against a real Welsh response.
- Other route: `www.sell2wales.gov.wales/Notice/Download/Download.aspx` is a form-post download page (not built).

### Northern Ireland: no public feed
- eTendersNI (`etendersni.gov.uk/epps`) has no API, RSS or open-data file that I could find; its list pages return
  nothing without a browser session. eSourcing NI redirects to a sign-in (HTTP 401). Not built; the run prints
  `ni: no public feed (seen through Find a Tender only)`. Whether NI below-threshold notices reach Find a Tender in
  full was not established from an official source.

### Reachability from this container
No host was blocked by the network policy (no `[agent-proxy]` lines). Three hosts first failed for a different reason:
`api.publiccontractsscotland.gov.uk`, `www.publiccontractsscotland.gov.uk` and `api.sell2wales.gov.wales` send their
certificate without the issuing (intermediate) certificate, so curl, Python and Node refuse them while browsers do not.
Fix used: add that one public intermediate (Sectigo Public Server Authentication CA DV R36, valid to 21 Mar 2036,
SHA-256 8C:54:C3:34…EF:22:E0, taken from www.sell2wales.gov.wales and verified against the trusted root) as an extra
trusted certificate. Verification stays on. If either site changes certificate issuer the fetch fails and is reported
as unavailable; if they fix their chain the extra certificate is harmless.
Hosts the scheduled environment must allow: `api.publiccontractsscotland.gov.uk`, `api.sell2wales.gov.wales`
(or neither, if the pages are fetched through the connector once it is redeployed).

## 2. What was built (scripts in SP/w2/scripts; SP/up/scripts untouched)
- `devolved_attach.py` (new). Reads the two portals from saved pages (`--feeds DIR`) or directly (`--fetch`), turns
  each release into Fish3r's own notice shape (a Python port of the page's `noticeFromRelease`) plus `source`
  (`pcs` / `s2w`), `nation`, `buyerIds`, `ref`; keeps live notices that name a client's work (same strong / looser
  rule as `fish3r_check.py`); drops closed ones; de-duplicates against stored leads, waiting inbox documents and this
  run's check output by OCID or by title + buyer + closing date; register `scout/devolved` `{sent: {ocid: day}, at}`
  (entries dropped after 400 days); cap 150 a run; inbox documents `dv-<yyyymmddhhmm>-<n>`. Also writes
  `OUT/early.json` (every early-stage notice read) for the signals step. A portal that fails is `unavailable`; the
  script still exits 0. After three straight failures it stops asking that portal.
- `signal_attach.py` (new). Section 4.
- `fish3r_check.py`: one new option `--early FILE` writing cut-down early-stage releases (planning tag, UK1 to UK3,
  planned status, or tender period not started). Without the option the script behaves as before (a unified diff
  shows two changed lines: two result dictionaries gained an empty `early` list).
- `cloud_run.py`: part E (devolved) runs only when `devolved_attach.txt` is in the scripts folder AND (`IN/feeds/`
  exists OR `--devolved fetch` is given); part F (signals) runs only when `signal_attach.txt` is there, and prints a
  line only when there are watched buyers. `--early` is passed to the check only when the signals script is installed
  and the check script text knows the option. Both parts are wrapped so a failure never stops the others. New output
  lines `devolved:` and `signals:` follow `retender:`.
- `intel_attach.py`, `prospect_sync.py`, `retender_attach.py`: byte-identical copies.
- Tests: `SP/w2/tests-feeds/test_feeds.py`.

Notice type codes confirmed: Procurement Act UK1 pipeline, UK2 preliminary market engagement, UK3 planned procurement,
UK4 tender (seen live on Find a Tender as `planning.documents[].noticeType` / `tender.documents[].noticeType`, tags
`planning` / `planningUpdate`, `tender.status: planning`). Older rules: F01 prior information notice, F04 utilities
PIN (types 1, 4 and website PINs 101 / 52 on the devolved portals; tag `planning`, status `planned`). Contracts
Finder gives no code: its early engagement notices carry the `planning` tag.

## 3. Repo changes (working tree of /home/user/Buyer-Intel-Feeds, branch claude/amazing-ptolemy-mnj7wx, NOT committed)
- `server.mjs`: the two API hosts added to the allowlist; for those two hosts only the page is fetched with
  `node:https` and the extra intermediate certificate (global `fetch` cannot take one without a new package).
  `feeds_status` now lists six hosts. Nothing else changed.
- `README.md`: three lines describing the new hosts.
- The repo has no tests and no test script (before and after). Checked by hand after the change (server run locally,
  dependencies installed then removed again): `feeds_status` ok; Find a Tender fetch ok (existing path);
  Public Contracts Scotland type 101 ok (new path, real certificate check); Sell2Wales `site_error: HTTP 500`;
  eTendersNI and www.publiccontractsscotland.gov.uk `host not allowed`. Not deployed: the live connector still has
  four hosts until the owner merges and redeploys.
Decision: the fetch and the normaliser live in the check scripts, because that is where the two existing feeds are
fetched and screened; the server change is the small, consistent addition that gives the job a second route.

## 4. Signals
Watched buyers:
1. Buyers of open "Expected re-tender" leads: Fish3r `leads` with `retender`, not dismissed or archived, not ended
   more than 6 months ago. (The register `scout/retender` holds ids and end dates only, no buyer names, so the leads
   are the source.) The client is worked out by testing the lead against `scout/config` patterns (each carries its
   client id `c`). Reason text: "buyer of an expected re-tender".
2. Each client's top buyers. Client records have no "top buyers" field; they have `buyers` ("Buyers worked with"),
   `targets.buyers` and `caseStudies[].buyer`. The job does not read `clients` today. So: if `IN/f3/clients/` is
   present the script uses those three lists in that order, 20 a client; otherwise it uses the buyers of that
   client's pipeline entries at stage `won`. Reason text: "one of this client's top buyers". The summary line says
   which source was used.
Matching: councils become (place words, kind words): "Northshire Council" = "The Northshire Council" = "Northshire
Borough / Metropolitan Borough / County / City Council" = "London Borough of Northshire"; NOT "North Northshire
Council", "Northshire Town / Parish Council", "Northshire and Westvale Council", and County never equals District
or Borough. Every other body must match on its whole normalised name. Organisation ids: watch-list sources hold
names only, so an id (for example a GB-PPON number) is learned the first time it appears beside a matching name
and kept in the register; later notices from that id match even under another name.
Selection: UK1, UK2, UK3; prior information notices; tender notices whose tender period has not started. From this
run's Find a Tender and Contracts Finder reads and the devolved early file. A notice is raised once; again only when
a later type arrives on the same procurement. Cap 60 a run, newest first.

### Inbox document, kind "signal" (for the page builder)
`inbox/sg-<yyyymmddhhmm>-<n>` (UTC date and time of the run; n counts 140,000-character parts):
```
{ "at": "2026-12-07T14:05:11Z", "by": "cloud", "kind": "signal", "total": 2, "live": 2,
  "package": { "tool": "signal", "notices": [ {
      "title": "...(300)", "buyer": "...(160)", "desc": "...(1500)", "cpv": ["45260000"], "regions": ["Scotland"],
      "value": 120000.0 | null, "deadline": "YYYY-MM-DD" | "", "expected": "YYYY-MM-DD" | "",
      "stage": "pipeline" | "engagement" | "tender", "code": "UK1" | "UK2" | "UK3" | "UK4" | "",
      "ocid": "ocds-...", "noticeId": "012345-2026" | "", "url": "https://..." | "", "published": "YYYY-MM-DDTHH:MM:SS",
      "framework": false, "lots": ["..."], "source": "fts" | "cf" | "pcs" | "s2w",
      "nation": "" | "Scotland" | "Wales", "buyerIds": ["gb-ppon-pnor-1234-nshr"], "ref": "DEC123456" | "",
      "signal": { "type": "Pipeline notice" | "Preliminary market engagement notice" | "Planned procurement notice"
                          | "Prior information notice" | "Tender notice, not yet open",
                  "code": "UK2" | "", "watched": "<buyer name as on the watch list>", "matchedBy": "name" | "id",
                  "why": ["one of this client's top buyers", "buyer of an expected re-tender"],
                  "clients": [ {"id": "<client id>", "name": "<client name or ''>", "why": "<one of the two reasons>"} ] } } ] } }
```
`clients` is empty when a re-tender lead matches no current pattern. `regions` holds only names from the page's
REGIONS list. Register: `scout/signals` `{sent: {<ocid or source-id>: "<type>|<day>"}, ids: {<org id>: <buyer key>}, at}`.
Kind "devolved" documents (`inbox/dv-…`, `package.tool: "devolved"`) carry the same notice fields without `signal`.
What the page should do: a `tool: "signal"` / `"devolved"` branch in `noticesFromJson` like `noticeFromLedger`
(validate, clip, https links only, `regions` against REGIONS), `r.kind = d.kind` in `processInbox`, keep `signal`
and `nation` in `leadDoc`, never send a signal to Rejected or Check (the buyer is the reason, not the keywords),
add `pcs` and `s2w` to `FIND_SRC`. A signal whose OCID is already a lead should add `signal` to that lead.

### What the page does today with these kinds (SP/up/m2/fish3r/index.html, read only)
`processInbox` (line 7511) treats any kind other than "retender" as an automatic check. `noticesFromJson` (5864)
sees `package.notices` with a tool that is not "ledg3r" and sends each through `noticeFromAi` (5996): title, buyer,
CPV, deadline, stage and link survive; the description (it reads `summary`), regions (`location`), expected date,
OCID, code, nation and the whole `signal` object are lost; source becomes "ai"; the lead key becomes a hash of title
and buyer (or `fts-<notice id>`). It then goes through the normal fit test: no fit means Rejected or dropped, so a
signal kept only because of its buyer would vanish, and a fitting one would be an ordinary card with no reason
shown. `scout/state` is not touched and the inbox document is deleted. So: publish the page first.

## 5. Scheduled task prompt: lines to add (Job 1)
- Step 1, Artifact `read` paths: add `"devolved_attach.txt","signal_attach.txt"` (and the new `cloud_run.txt`,
  `fish3r_check.txt`).
- Fish3r `scout` must include documents `devolved` and `signals` (it does if the whole collection is listed).
- Optional, for better top buyers: ArtifactData `list` on FISH3R `clients`, `out_dir` /tmp/cr/in/f3 (the script
  reads only `name`, `buyers`, `targets.buyers`, `caseStudies[].buyer`).
- Route A (shell can reach the two API hosts): step 2 becomes
  `python3 -I /tmp/cr/scripts/cloud_run.txt plan --in /tmp/cr/in --scripts /tmp/cr/scripts --out /tmp/cr/out --devolved fetch`.
- Route B (through the connector, after redeploy): for mm-yyyy = this month (and last month on days 1 to 3) call
  `feeds_fetch` on `https://api.publiccontractsscotland.gov.uk/v1/Notices?dateFrom=<mm-yyyy>&noticeType=<N>&outputType=0`
  for N in 2, 5, 21, 102, 1, 4, 101, saving each as `/tmp/cr/in/feeds/scotland-<N>.json` (add `-<mm-yyyy>` when two
  months), and on `https://api.sell2wales.gov.wales/v1/Notices?dateFrom=<mm-yyyy>&noticeType=<N>&outputType=0&locale=2057`
  for N in 2, 5, 21, 51, 1, 4, 52, 201 as `/tmp/cr/in/feeds/wales-<N>.json`. Save either the decoded package or the
  `{data, encoding}` object with all slices joined in `data`. A failed call: save nothing and carry on.
- Report the `devolved:` and `signals:` lines with the others. Counts only.
- Publish order: Fish3r page (with the signal / devolved branches) first, then the script files, then the prompt.

## 6. Tests (python3 -I SP/w2/tests-feeds/test_feeds.py): 24 run, 24 pass
- Normaliser: Scotland tender and PIN, Wales, Find a Tender UK1 / UK2 / UK3 / UK4 / not-yet-open / no-code PIN /
  UK6; awards and cancelled skipped; a link to another site dropped; the shared block identical in both scripts.
- De-duplication: same OCID as a stored lead; same title + buyer + closing date as a Find a Tender release in this
  run's check output; closed and non-matching notices left out; looser signal in a description not kept.
- Buyer names: 11 same-body pairs, 14 near misses.
- Signals: selection by type, both reasons, client tie, client records route, devolved notices, id match under a
  different name, later type raised again, cap of 60, no watched buyers.
- Registers: second run writes nothing (both scripts). Ids `dv-` / `sg-` + 12 digits (UTC date and time) + part.
- Unavailable: an HTML error page, an empty file, an empty month (counts as read), dead network with `--fetch`
  (both portals unavailable, exit 0), a step that crashes inside `cloud_run` (other lines still printed).
- `fish3r_check.py`: cut-down early release gives the same notice as the full one; only two lines differ from the original.
- End to end (`cloud_run plan` + `finalize`, made-up folder, `--skip-check`): output, `plan.json`, data files and
  `calls.json` identical (timestamps masked) for the original scripts, the new driver without the new files, and the
  new driver with both new files but no feed folder and no watched buyers. With feed pages and a re-tender lead:
  `devolved:` and `signals:` lines, `dv-` and `sg-` writes, `NEED page scout signals` and its `if_version`.
- Live, counts only, output deleted: Scotland read 63 notices in 25 s (11 early-stage, all with link and expected
  date); Wales unavailable; new `fish3r_check.py --early` over a short window read 112 notices and wrote 11
  early-stage ones (21 KB); `signal_attach.py` parsed all 22 with a made-up watch list (0 matches, as expected).

## 7. Not tested / limits
- No real Welsh response; no older-rules PIN (F01) seen on Find a Tender in the window read, so its shape there is
  assumed (planning tag, no UK code).
- Not run against the real database, real client patterns, real volumes or the real scheduled job; the Fish3r page
  was not changed, so no kind "signal" or "devolved" document has been through a page.
- The end-to-end identity check used `--skip-check`; the check itself was run live once, separately.
- With `--skip-check` (check run by its own task) there is no Find a Tender early file, so signals come from the
  devolved portals only.
- Scotland is re-read by whole month each run (7 calls, about 25 s). `dv-` and `sg-` documents count towards the
  check's "40 waiting documents" stop.
- Buyer matching does not know renamed or merged bodies, Welsh or Gaelic names, or abbreviations until an id is learned.
- The connector route (B) was tested only on a local run of the server, not on the deployed one.
- Council and housing-association portals: out of scope, not looked at.
