# UK public procurement data sources and recent changes for bid intelligence (as of 7 December 2026)

Scope: England-focused UK public procurement data that a construction bid-intelligence toolset reads (new notices several times a day; award database per buyer). Researched 7 Dec 2026. Older facts are marked with their date. Some primary pages (Contracts Finder API docs, Companies House developer specs, legislation.gov.uk) could not be fetched because of rate limiting or timeouts, so some points rest on search-result summaries. These are flagged.

## 1. Procurement Act 2023 notice types (UK1–UK17): which give earlier warning or better buyer intelligence?

### Takeaway
Under the Act (procurements started from 24 Feb 2025) every notice, above and below threshold, goes on Find a Tender (the Central Digital Platform). Notice types are UK1–UK7 and UK9–UK17; there is no UK8. For early warning, the most useful are UK1 pipeline, UK2 preliminary market engagement and UK3 planned procurement. For buyer intelligence, UK7 contract details, UK10 change, UK11 termination, UK9 performance (from 1 Jan 2026) and UK17 payments compliance are new or much richer than under the 2015 Regulations. A tool that only screens UK4 tender notices and UK6/UK7 awards misses most of the new value.

### Cited Findings
- Full list from Find a Tender: UK1 Pipeline; UK2 Preliminary market engagement; UK3 Planned procurement (can cut the minimum tender period to 10 days); UK4 Tender notice (including framework and dynamic market set-up, but not framework call-offs); UK5 Transparency notice (before a direct award); UK6 Contract award notice (after the award decision, before signing; starts standstill); UK7 Contract details notice (after signing; mandatory for all below-threshold contracts); UK9 Contract performance; UK10 Contract change; UK11 Contract termination (including successful completion); UK12 Procurement termination (procurement cancelled); UK13–UK16 dynamic market intention, establishment, modification and cessation; UK17 Payments compliance. The page has no UK8. — [Find a Tender: Notice types and sequences](https://www.find-tender.service.gov.uk/Home/NoticeTypes)
- Timings: UK7 within 30 days of signature above threshold (120 days for light-touch); for contracts over £5m the contract document within 90 days (180 for light-touch). UK10 requires the modified contract document within 90 days for contracts over £5m. UK11 is due within 30 days of a contract ending. UK17 is due within 30 days of 31 March or 30 September. — [Find a Tender: Notice types](https://www.find-tender.service.gov.uk/Home/NoticeTypes)
- Sequencing: UK1, UK2 and UK3 can be published in any order. Framework call-offs have no UK4. A direct award after a failed competitive procedure gets a separate OCID. Errors are corrected by UK12 (for a wrong UK5/UK6) or UK11 (for a wrong UK7). Lots cannot be removed once published. — [Find a Tender: Notice types](https://www.find-tender.service.gov.uk/Home/NoticeTypes)
- Below threshold: a UK4 must be published before advertising elsewhere; UK7 is mandatory and other notices are optional. If a value change takes a contract above threshold, a UK10 and later a UK11 are required. No notices are required for concessions, utilities, schools, or where Northern Irish rules apply. — [Find a Tender: Notice types](https://www.find-tender.service.gov.uk/Home/NoticeTypes)
- UK1 pipeline: mandatory for contracting authorities with annual spend above £100m. It covers contracts over £2m (including VAT and options) expected within the next 18 months. It is due within 56 days of 1 April (26 May for 2025) and must be updated at least yearly. Others may publish voluntarily. Page updated 21 Oct 2026. — [gov.uk short guide: UK1 pipeline notice](https://www.gov.uk/government/publications/procurement-act-2023-short-guides/uk1-the-new-pipeline-notice-html)
- UK2 is mandatory where market engagement is expected or has happened; otherwise the tender notice must explain why. — [gov.uk e-learning Module 2: Transparency](https://www.gov.uk/government/publications/the-official-procurement-act-2023-e-learning/module-2-transparency) (summarised via search result)
- UK3 is optional and published at the pre-procurement stage. — [gov.uk guidance: Planned Procurement Notice](https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-define-phase/guidance-planned-procurement-notice-html) (summarised via search result)
- UK9 contract performance (s.71): from 1 Jan 2026, authorities in England and Wales must publish supplier performance (KPIs) for contracts over £5m on the CDP. — [Browne Jacobson, 13 Apr 2026](https://www.brownejacobson.com/insights/transforming-public-procurement-in-2026-key-changes-to-the-act)
- Payments disclosure (s.70): from 1 Apr 2026, authorities must publish individual payments over £30,000 (inc. VAT) under new-regime contracts, quarterly. The first period was 1 Apr–30 Jun 2026, with a deadline of 29 Jul 2026. — [Browne Jacobson](https://www.brownejacobson.com/insights/transforming-public-procurement-in-2026-key-changes-to-the-act)
- UK17 payments compliance (s.69): the first reporting period was 1 Oct 2025–31 Mar 2026, with a deadline of 30 Apr 2026. — [Browne Jacobson](https://www.brownejacobson.com/insights/transforming-public-procurement-in-2026-key-changes-to-the-act)
- Supplier registration: from 1 Apr 2026, suppliers awarded notifiable below-threshold contracts (£12,000 central government; £30,000 sub-central) must register on the CDP. The resulting unique identifier goes in the UK7. — [Browne Jacobson](https://www.brownejacobson.com/insights/transforming-public-procurement-in-2026-key-changes-to-the-act)
- PPN 022: from 1 Oct 2026, central government bodies must state in the contract details notice whether UK-produced steel will be used. This applies to procurements of £10m or more, or using more than 500 tonnes of steel. There are four origin tags; non-UK, mixed or unknown origin needs a rationale. — [Osborne Clarke, July 2026](https://www.osborneclarke.com/insights/regulatory-outlook-july-2026-regulated-procurement)

### Inferences
- Early warning: poll `stages=planning` on the Find a Tender OCDS API to catch UK1, UK2 and UK3. Pipeline notices from large buyers (NHS trusts, big councils, housing bodies, central government) give 6–18 months' notice of £2m+ construction work. UK3 also signals a possibly shortened (10-day) tender window, which a screening tool should flag urgently.
- Contract expiry and re-procurement forecasting: UK7 contract details give contract start and end dates and the supplier, and UK10 changes extensions or values. Storing end dates per contract lets the tool forecast re-tenders. UK11 confirms the actual end, including early termination, which is a strong signal of a re-procurement or an incumbent in trouble.
- Incumbent weakness: UK9 performance notices (contracts over £5m, from 2026) and UK11 terminations are new evidence for "is the incumbent vulnerable?". UK17 and the s.70 payment data show buyer payment behaviour, which helps a subcontractor or SME judge cash-flow risk.
- Supplier identity: since Apr 2026 the CDP unique supplier identifier in UK7 gives better winner de-duplication than name matching. Key on it, with Companies House number as a fallback.
- Notice-type detection: OCDS `tag` and `stages` are coarse. The UK notice type (UK1…UK17) is not confirmed here to be a distinct OCDS field. The tool should derive it from the release `tag` or the notice form code. Verify against live data.

### Gaps
- The exact OCDS field for the UK notice code (for example a `noticeType` extension or `tag` values such as `planning`, `tender`, `award`, `contract`, `contractAmendment`, `contractTermination`) could not be confirmed from official docs in this session.
- Whether UK9 performance and s.70 payment data are exposed via the OCDS API or only as separate CDP publications is unconfirmed.
- The Browne Jacobson dates are secondary (law-firm) commentary. They are consistent with each other but not checked against the Procurement Regulations 2024 text.

## 2. Contracts Finder vs Find a Tender after the Act: status and dates

### Takeaway
Find a Tender is now the single platform for all Procurement Act notices, above and below threshold, from 24 Feb 2025. Contracts Finder survives only for procurements started under the Public Contracts Regulations 2015 (PCR reg. 110 below-threshold duty). That last duty moves to the Central Digital Platform on 1 May 2027, deferred from 1 Oct 2026. Contracts Finder volume is therefore shrinking now and should end as a source of new notices in 2027. It remains essential for historic awards before 2025.

### Cited Findings
- From 24 Feb 2025, all notices for new procurements, above and below threshold, go on Find a Tender, which keeps its name as the CDP's notification service. — [Browne Jacobson](https://www.brownejacobson.com/insights/transforming-public-procurement-in-2026-key-changes-to-the-act); search summary of [CPC: Central Digital Platform](https://www.thecpc.ac.uk/learning/find-a-tender-service)
- The Procurement (Amendment) (No. 2) Regulations 2026 (SI 2026/746) came into force on 1 July 2026. They defer by seven months, from 1 Oct 2026 to 1 May 2027, the date when authorities stop publishing below-threshold contract notices on Contracts Finder; publication then moves to Find a Tender. — [Osborne Clarke, Regulatory outlook July 2026](https://www.osborneclarke.com/insights/regulatory-outlook-july-2026-regulated-procurement)
- SI 2026/746 moved the commencement of regulation 5 of the Procurement (Amendment) Regulations 2026 (SI 2026/360) from 1 Oct 2026 to 1 May 2027. The explanatory memorandum says the sole remaining Contracts Finder requirement sits in regulation 110 of the PCR 2015. — search summaries of [Practical Law](https://uk.practicallaw.thomsonreuters.com/w-050-5914), [in2thebargain, 11 Jul 2026](https://in2thebargain.com/2026/07/11/the-procurement-amendment-no-2-regulations-2026/) and [Explanatory Memorandum](https://commonsbusiness.parliament.uk/Document/103356/Pdf?subType=Standard). The primary pages were not opened; [legislation.gov.uk](https://www.legislation.gov.uk/ukdsi/2026/9780348278811) timed out.
- Find a Tender describes Contracts Finder only as a service where notices from before 24 Feb 2025 may have been published. — [Find a Tender: Notice types](https://www.find-tender.service.gov.uk/Home/NoticeTypes)
- Scotland, Wales and Northern Ireland keep their own portals (Public Contracts Scotland, Sell2Wales, eTendersNI). — search summary of [AutoRFP guide](https://autorfp.ai/tenders/united-kingdom/contracts-finder) (vendor source)

### Inferences
- Any logic that treats Contracts Finder as "the below-threshold feed" is outdated. New-regime below-threshold work (UK4/UK7 with a low value) arrives on Find a Tender, so screening rules keyed on source platform need changing to key on value.
- Plan to stop polling Contracts Finder for new notices after 1 May 2027, while keeping a stub to detect any further deferral. Keep historic Contracts Finder awards in the buyer database.
- During the overlap, some pre-Act procurements will appear on both platforms (see section 5), so de-duplication is needed.

### Gaps
- Whether Contracts Finder will be switched off, made read-only or archived after 1 May 2027, and whether its API will stay available for historic data, was not found in any official source.

## 3. Find a Tender OCDS API: endpoints, parameters, limits, keys, bulk data

### Takeaway
Reading is via `GET https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages` (and `ocdsRecordPackages`), with `updatedFrom`/`updatedTo`, `stages=planning,tender,award`, `limit` up to 100 and cursor pagination. No key appears to be needed for reading. Throttling is signalled by 429 or 503 with `Retry-After`. The `CDP-Api-Key` header applies only to the eSender (publishing) API. Daily XML zips are on data.gov.uk.

### Cited Findings
- Release packages: `GET /api/{version}/ocdsReleasePackages`. The query parameters are:
  - `limit`: 1–100, default 100.
  - `cursor`: string, up to 300 characters.
  - `updatedFrom` and `updatedTo`: `YYYY-MM-DDTHH:MM:SS`.
  - `stages`: `planning`, `tender` or `award`, comma-separated.

  A single notice is `/ocdsReleasePackages/{nnnnnn-yyyy}`; a process is `/ocdsReleasePackages/{ocds-h6vhtk-hhhhhh}`. Responses: 400 for an unknown parameter, 429 (wait `Retry-After` seconds; sample 11), and 503 (also with `Retry-After`). No numeric rate limit is published. — [Find a Tender API: GET ocdsReleasePackages](https://www.find-tender.service.gov.uk/apidocumentation/1.0/GET-ocdsReleasePackages)
- A sibling `GET /api/{version}/ocdsRecordPackages` returns compiled records per OCID (all releases for a process). — [Find a Tender API: ocdsRecordPackages](https://www.find-tender.service.gov.uk/apidocumentation/1.0/GET-ocdsRecordPackages) (listed in search results)
- Filters on updated date, not publication date. — [Find a Tender API docs](https://www.find-tender.service.gov.uk/apidocumentation/1.0/GET-ocdsReleasePackages)
- The next-page cursor is returned in `links.next`, and no key is needed to read. — [developer notes, 29 Nov 2026](https://notes.nicolasdeville.com/api/uk-tenders/) (third party)
- The eSender / notice submission API (`/api/{version}/notice/submission/...`) needs a `CDP-Api-Key` header and a registered account. It is for publishing, not reading. — [Find a Tender API how-to guide](https://www.find-tender.service.gov.uk/apidocumentation/api-how-to-guide)
- Notices map to OCDS 1.1.5 with Open Contracting Partnership extensions. Daily zip files containing one XML file per notice are on data.gov.uk. All content is under the Open Government Licence v3.0. The gov.uk page was last updated 1 Jan 2021 (old). — [gov.uk: Open contracting / Transparency data](https://www.gov.uk/government/publications/open-contracting)

### Inferences
- Poll incrementally on `updatedFrom` set to the last run time minus a safety overlap. Because the filter is on update time, amended notices (UK10, corrections) come back again, so upsert by release `id` and OCID rather than inserting.
- Always follow `links.next` until it is empty, honour `Retry-After`, and add a back-off for 503s.
- For the award database, use `ocdsRecordPackages` per OCID to get the full chain (UK6 → UK7 → UK10 → UK11) instead of stitching releases together.
- For a backfill, the data.gov.uk daily XML zips may be cheaper than paging the API.

### Gaps
- No official published rate limit, and no official statement on read authentication (official docs are silent; the third-party note says no key is needed).
- Whether `stages` supports values beyond planning, tender and award for contract-stage notices (UK7, UK9, UK10, UK11) is unconfirmed. These may come back under `award` or only when `stages` is omitted. Test with live calls.

## 4. Other free UK data for buyer intelligence

### Takeaway
The useful free complements are: Contracts Finder (historic and pre-Act data, OCDS plus a daily CSV harvester); council "spend over £500" data (actual payments to suppliers, quarterly); Companies House (supplier size and accounts, 600 requests per 5 minutes with a free key); and the new CDP payment and performance publications. Commercial platforms bundle all of this. Tussell starts at about £11.4k a year (2024 figure); Stotles has a free tier.

### Cited Findings
- Contracts Finder OCDS endpoints:
  - Search: `https://www.contractsfinder.service.gov.uk/Published/Notices/OCDS/Search` (filter by publication date and stage).
  - Record: `/Published/Notice/records/{OCID}.json`.
  - Release: `/Published/Notice/releases/{NoticeId}.json`.
  - Daily CSV: `/harvester/Notices/Data/CSV/{year}/{month}/{day}`.

  A buyer register CSV is at `https://supplierregistration.cabinetoffice.gov.uk/notices/buyers.csv`. The output is OCDS v1.0 with some v1.1 enhancements. Licence is OGL v3.0. — [gov.uk: Open contracting](https://www.gov.uk/government/publications/open-contracting) (page dated 2021)
- Contracts Finder OCDS search parameters are `publishedFrom`, `publishedTo`, `stages`, `limit` and `cursor`. The v2 keyword search is `POST api/rest/2/search_notices/json`. No official rate limit was found; an over-limit request may return a "Request forbidden" (403-style) page. — search summaries of [CF OCDS Search docs](https://www.contractsfinder.service.gov.uk/apidocumentation/Notices/1/GET-Published-Notice-OCDS-Search) and [CF v2 search docs](https://www.contractsfinder.service.gov.uk/apidocumentation/Notices/2/POST-rest-searches-search). The direct fetch was rate-limited.
- The v2 search takes a JSON body with `searchCriteria` (keyword, publishedFrom) and `size`, and results come back in `noticeList`. `publishedFrom` alone can return older notices, so re-check `publishedDate`. — [developer notes, Nov 2026](https://notes.nicolasdeville.com/api/uk-tenders/) (third party)
- Local Government Transparency Code 2015: English councils must publish all expenditure over £500 (including procurement card transactions) at least quarterly, within one month of the quarter end. Publishing over £250 is recommended but optional. — search summaries of [gov.uk LGTC 2015](https://www.gov.uk/government/publications/local-government-transparency-code-2015/local-government-transparency-code-2015) and [LGA local transparency guidance](https://www.local.gov.uk/our-support/research-and-data/data-and-transparency/local-transparency-guidance)
- Companies House API: the default limit is 600 requests per 5-minute window, with 429 above it. Higher limits are available on request; users report 1,200 per 5 minutes after asking. A free API key is required. — search summaries of [Companies House developer guidelines](https://developer.company-information.service.gov.uk/developer-guidelines) and [CH forum](https://forum.companieshouse.gov.uk/t/companies-house-api-limits/8626). The direct fetch of the rate-limit page was rate-limited.
- Tussell: annual subscription, quote-based. The G-Cloud listing showed "from £11,400 per year ex VAT" on a three-year commitment (dated May 2024, likely out of date). — search summaries of [Tussell plans](https://www.tussell.com/plans) and [G-Cloud listing](https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/430518247842905)
- Stotles: the Free plan includes unlimited basic UK procurement data, workflow tools and unlimited users. Paid tiers are Essentials, Growth and Expert (custom). Capterra shows "Basic £50 per user", which may be out of date. — search summaries of [Stotles pricing](https://www.stotles.com/pricing) and [Capterra](https://www.capterra.com/p/235578/Stotles/pricing/)

### Inferences
- Spend-over-£500 data shows who actually gets paid (including framework call-offs and works under the notice thresholds). It is the best free way to find "usual winners" where notices are missing, but each council publishes CSVs in its own format, which needs per-council scrapers.
- Companies House: pull the size band and accounts type (micro, small, full) and the SIC codes per winner to label incumbents as SME or Tier 1. Cache results to stay within 600 per 5 minutes.
- Stotles Free is worth benchmarking against the in-house tool, since it already does buyer profiles. Tussell is the reference for award-level spend analytics, at roughly £11k or more a year.

### Gaps
- Not researched or verified in this session:
  - Planning Data platform (planning.data.gov.uk) endpoints and datasets.
  - Crown Commercial Service and regional construction framework registers.
  - The Open Contracting Partnership data registry entry for the UK.
  - Cabinet Office "procurement pipeline" publications beyond UK1.
  - Spend Network pricing.
  - Whether a national aggregated feed of the spend-over-£500 data exists.

## 5. Official guidance, licence terms and known pitfalls

### Takeaway
Find a Tender and Contracts Finder data are under the Open Government Licence v3.0, so reuse is allowed with attribution. The main pitfalls are:
- Duplicates across the two platforms during the transition.
- Re-delivery of amended notices because the filter is on updated date.
- Value fields: framework UK4/UK6 values are maximum envelopes, not spend.
- No UK7 or UK4 for framework call-offs in some cases.
- Supplier name variants (now mitigated by the CDP unique identifier).

### Cited Findings
- OGL v3.0 applies to all content except where stated. — [gov.uk: Open contracting](https://www.gov.uk/government/publications/open-contracting)
- Framework call-offs have no UK4. A direct award after a failed competition gets a new OCID. Lots cannot be removed from a published notice. — [Find a Tender: Notice types](https://www.find-tender.service.gov.uk/Home/NoticeTypes)
- During the transition the same tender may appear on both services; one developer de-duplicates on title and buyer. Awarded, cancelled and expired notices need filtering out; planned tenders may have no deadline. — [developer notes, Nov 2026](https://notes.nicolasdeville.com/api/uk-tenders/) (third party)
- UK1 values include VAT and options. — [gov.uk UK1 short guide](https://www.gov.uk/government/publications/procurement-act-2023-short-guides/uk1-the-new-pipeline-notice-html)

### Inferences
- Value hygiene for buyer statistics:
  - Exclude or flag framework and dynamic-market notices (UK4/UK6 for frameworks, UK14) from median and largest-value statistics, because their values are ceilings.
  - Treat Act values as possibly VAT-inclusive, unlike PCR 2015 values, which were usually ex-VAT. Check `value.amountGross` and `amountNet`, or the hasVAT flags, if present.
  - Prefer UK7 values over UK6 values, and apply UK10 changes.
- Incumbent share: count call-offs and UK7s per supplier per buyer, but note that framework call-offs may surface only as UK7s, with no tender.
- De-duplicate across platforms by OCID where both carry one. Otherwise use normalised title + buyer + value + date proximity.
- Planning stage notices (UK1) are forecasts. Do not count them as awards.

### Gaps
- No official Cabinet Office guidance on reuse pitfalls or data quality for CDP/OCDS data was found in this session.
- No official statement on how framework values are recorded in the OCDS output (for example `tender.value` vs `techniques.hasFrameworkAgreement`). Verify against sample notices.
