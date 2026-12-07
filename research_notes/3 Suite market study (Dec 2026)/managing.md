# Market study: bid management, proposal workflow and capture software, against the T3nder hub

Date: 7 December 2026. Web research only. Compared against the hub as described in `joining.md` and `joining-build.md`
(the hub edits in `joining-build.md` are built and tested but were not yet published when the notes were written).

How to read this: every product fact has a source link. "Unverified" means I could not confirm it on a vendor page or a
readable listing. G2 and Capterra pages refused direct reading (HTTP 403), so review-site facts come from search
summaries of those pages and are weaker than vendor pages. Vendor pages are marketing; none of their claims are tested.

---

## 1. Products covered

Ten products or groups, chosen for UK public sector relevance first, then for what they show about the category.

| # | Product | Type | Why included |
|---|---|---|---|
| 1 | Thornton & Lowe Tender Library + Tender Pipeline | UK bid library, bid/no-bid, tasks, tender search | UK consultancy selling its own tool; closest business model to the 3 Suite |
| 2 | Stotles (Bid Studio) | UK tender intelligence plus bid qualification, drafting, bid projects | UK, public prices, joins finding and bidding |
| 3 | Tracker Intelligence Bid Manager (BiP Solutions) | Bid tracker inside a UK tender alert service | Task 3 |
| 4 | Contracts Advance | UK tender intelligence plus advisory services | Task 2 |
| 5 | Bidhive (owned by Responsive since May 2025) | Bid pipeline, bid/no-bid, capacity, debrief analytics | Purest "bid management" tool |
| 6 | Responsive (formerly RFPIO) | Enterprise response management | Workflow side |
| 7 | Loopio | Response management | Workflow side; portal extension launched Sept 2025 |
| 8 | Altura | European tender workspace ("Bid Book") | Best clarification, risk and readiness features found |
| 9 | Proposify, Qwilr, PandaDoc | Sales proposal tools | Client-facing features and small-team pricing |
| 10 | Unanet CRM capture; XaitPorter and Privia | Shipley-style capture gates; co-authoring and colour-team reviews | Gate and review practice |

Shorter notes on BidWork, BidWriter, AI Tender Writer, mytender.io, AutogenAI, TenderEyes, CRM add-ons, Shipley and
Lohfeld, Executive Compass and Expedience are in section 1.11.

### 1.1 Thornton & Lowe: Tender Library and Tender Pipeline (UK)

- What it is: "AI-powered bid management software ... developed from the ground up by bid professionals", two tools
  under one login: Tender Pipeline (finding and tracking tenders) and Tender Library (bid content, AI search, AI
  writing and review). Source: G-Cloud 15 pricing document,
  https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/722937/235634672648809-pricing-document-2026-01-29-1655.pdf
- Features listed on G-Cloud 15: central bid library; AI smart search; content reuse; bid/no-bid decision management;
  task and deadline management with a red, amber, green system; "bid continuity and knowledge retention"; integrated
  tender pipeline; user permissions; AI-assisted bid writing and content review.
  https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/475332057730803 and
  https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/235634672648809
- "Bid Starter Pack": pre-written answers to common tender questions, written by its own bid writers (pricing document
  above).
- Pricing (public): Tender Pipeline free; Tender Pipeline Premium £300 + VAT a year; Tender Library 1 user £2,750 + VAT
  a year, 2 to 3 users £4,900, 4 to 5 users £6,500, more by quote; Premium included with Library. Two-week free trial
  for one user. Same pricing document and G-Cloud listing.
- Security claims: UK data location; Cyber Essentials (not Plus); ISO 9001; no ISO 27001 for the company, but hosting
  "within an ISO 27001-certified environment"; two-factor login; role-based access; single-tenant data; TLS 1.2+;
  annual in-house penetration test; user-defined audit retention. G-Cloud listing and pricing document above.
- Limits stated by the vendor: not designed for mobile; no API; no customisation (G-Cloud listing above).
- Services tie-in: outsourced bid writing and an "AI Bid Review & Tender Evaluation" service delivered through the
  same software (pricing document above).
- Target: UK public sector bidders from new bidders to bid teams.
- Weakness and complaints: one Capterra review says it "lacks more advanced features" (search summary of
  https://www.capterra.com/p/196040/Tender-Library/; page not read directly). No client portal, colour-team review or
  win/loss analytics is claimed anywhere I read.
- Last 12 months: the G-Cloud 15 listing and pricing document are dated 29 January 2026 and add AI writing and review
  and the paid Premium tier. Exact launch dates unverified.

### 1.2 Stotles, including Bid Studio (UK)

- Features (vendor page): tender feed from "100+ portals"; buyer profiles; AI bid/no-bid reports with "fit score, win
  probability, risks, and requirement traceability to the tender pack"; a bid pipeline with four stages (Pre-tender,
  Qualified, Bid drafting, Submitted); one-click hand-off of a tender to the bid team; Bid Studio drafting from a
  content library; an MCP connector for Claude or ChatGPT; CRM enrichment. https://www.stotles.com/stotles-ai
- Pricing (public, + VAT, annual billing): Sales Studio Free £0, Basic £99 a month, Growth from £475 a month; Bid
  Studio Free (3 bid/no-bid reports), Bid Studio Growth from £495 a month (15 reports a month, 5 active bid projects,
  AI drafting, SharePoint and Google Drive); End-to-end Growth from £873 a month; Expert tiers by quote with SSO and
  multi-team setup. Slack and Teams on Basic and above; CRM integration on Growth and above.
  https://www.stotles.com/pricing
- Target: UK public sector suppliers, sales and bid teams.
- Standout: finding, buyer data, qualification and drafting in one product, with a published price.
- Weaknesses: tasks and deadlines inside bid projects are not described on the pricing or AI pages (a search summary
  mentions "task and deadline tracking", unverified). No clarification log, review gates, client portal or outcome
  analytics described. Bid work starts at about £5,940 a year.
- Last 12 months: "Intent Engines" is labelled New and the MCP connector is described as beta
  (https://www.stotles.com/stotles-ai). Dates unverified.

### 1.3 BiP Solutions: Tracker Bid Manager, Delta supplier side, PASS

- BiP's brands include Tracker Intelligence (supplier-side tender intelligence), Delta eSourcing (buyer-side
  e-tendering) and PASS (training and consultancy). Search summary of BiP pages; see
  https://www.trackerintelligence.com/solutions-for-bid-managers/
- Tracker Bid Manager: create a bid from any tender notice and manage it to completion; bid status tracking across
  several bids; central document storage; multi-user access with invited collaborators who need no Tracker licence; a
  discussions tab; an audit trail; tracking of timescales, workflow, performance and success rates; ISO 27001 claimed.
  Available to all Tracker customers at any subscription level.
  https://www.trackerintelligence.com/resources/procurement-news/why-use-a-bid-management-tool/ (article dated January
  2019, so the current state of the tool is unverified). Tasks and milestones are mentioned in a search summary of
  https://trackerintelligence.com/?p=4644, which returned 404 when fetched.
- Tracker plans: Tracker, LOGIQ, dynamIQ, analytIQ; no prices published; 3-day free trial; dedicated customer success
  manager; training and events. https://www.trackerintelligence.com/solutions-for-bid-managers/
- AI: "Aria Intelligence" summarises tenders and contracts to speed bid decisions; version 2.0 is described as "coming
  soon" with personalised insights and next steps; "Ask Aria" is a chat assistant on Tracker's data.
  https://www.trackerintelligence.com/aria-intelligence/ (launch dates unverified).
- Delta supplier side: free supplier account with a supplier profile, unlimited users, an online message centre and a
  Response Manager for answering tenders; clarification is through the portal's Q&A. This is a submission portal, not a
  bid management tool. https://www.delta-esourcing.com/?p=7294 (via search summary).
- PASS: procurement training, consultancy days and bid support for suppliers, including bid reviews; "Bid to Win"
  training is sold alongside Tracker. No prices found. https://www.stotles.com/partners/pass-procurement-pass-bid-support
  and https://trackerintelligence.com/?p=13390 (via search summaries; the Delta training page returned 404).
- Read-across: BiP's model is data subscription plus training plus consultancy, with a light bid tracker thrown in
  free. The tracker is a retention feature, not the product.

### 1.4 Contracts Advance (the product the owner named)

- Finding: the product is "Contracts Advance" (site name "Contracts Advance", domain contractsadvance.co.uk, based at
  23 Gay Street, Bath). It is a UK public sector tender intelligence service with advisory services. It is not a
  contract management product, and I found no bid workflow features in its public pages.
  https://contractsadvance.co.uk/
- Software modules: New Notices (daily tailored email of tenders published in the last 24 hours); Active Contracts
  (contracts ending in future, for re-tender planning); Competitor Analysis; Buyer Analysis; a market analysis
  dashboard of award notices; Partnership Directory (other customers to team or subcontract with); fully exportable
  data; Customer Success Hub; Resource Centre; regular masterclasses. https://contractsadvance.co.uk/?p=268
- Pricing (public, ex VAT): Search £1,399 a year (new notices only); Discover £2,099 (adds active contracts and an
  account manager); Explore £2,999 (adds competitor and buyer analysis). Two and three year terms are discounted
  (for example Explore £7,299 for three years). "Unlimited user access." Free trial offered.
  https://contractsadvance.co.uk/pricing/ and https://contractsadvance.co.uk/?p=268
- Services: bid writing "through a trusted partner", bid strategy and management, bid reviews (1 day £750 for bids up
  to 10,000 words; 2 days £1,495 up to 20,000 words), an online bid writing course.
  https://contractsadvance.co.uk/pricing/ and https://contractsadvance.co.uk/
- Not found on any page read: bid/no-bid scoring in the software, pipeline stages, tasks, deadlines, AI, integrations,
  security certifications. A third-party listing (Vendr) calls it a "tender intelligence and bid-management SaaS
  platform with workflow tooling" but that page could not be read (403), so in-app workflow features are unverified.
- Claims: customers have won "over £5bn in contracts" (vendor claim, https://contractsadvance.co.uk/).
- Read-across: it belongs mostly in the "finding" and "buyer history" camps (Fish3r and Ledg3r), not this one. What
  it shows for this camp is the packaging: unlimited users at a flat annual price, tailored onboarding, an account
  manager, masterclasses, and paid bid reviews sold beside the software.

### 1.5 Bidhive

- Owned by Responsive since 13 May 2025; Responsive says it will keep supporting the platform.
  https://www.responsive.io/blog/responsive-acquires-bidhive and
  https://www.businesswire.com/news/home/20250513768176/en/Responsive-Acquires-Bidhive-to-Accelerate-Growth-in-Australia-and-Asia-Pacific
- Features, from third-party write-ups (bidhive.com returned 503, so none confirmed on the vendor site): pipeline
  dashboards; bid/no-bid qualification; compliance and response matrices; AI writing help; team collaboration;
  win/loss analysis (https://aitenderwriter.com/resources/comparisons/bidding-software). A go/no-go log, team capacity
  tracking, workload forecasting and post-submission debrief analytics
  (https://autorfp.ai/blog/bid-management-software, written by a competitor). Bid schedule and task assignment
  (search summary of https://www.trustradius.com/products/bidhive/details).
- Pricing: not public; a free trial for up to five users is listed on G2 (search summary of
  https://www.g2.com/products/bidhive/pricing).
- Target: bid teams with a bid manager running several bids at once.
- Weaknesses: no UK tender feed; value depends on having a defined bid process
  (https://aitenderwriter.com/resources/comparisons/bidding-software); very few independent reviews; "not a drafting
  engine" and now positioned as a pipeline add-on to Responsive (https://autorfp.ai/blog/bid-management-software,
  competitor view).

### 1.6 Responsive (formerly RFPIO)

- Vendor description: supports "intake and go/no-go decisions through authoring, collaboration, approvals, and
  post-submission analytics", with AI across intake analysis, drafting, quality scoring (TRACE Score) and compliance
  checks; integrations with Salesforce, SharePoint, Slack, Teams and e-signature tools.
  https://www.responsive.io/blog/best-rfp-software
- HubSpot integration: start projects and "capture and evaluate bid opportunities" from HubSpot.
  https://responsive.io/integrations/hubspot (via search summary).
- Pricing: not published; three tiers (Emerging, Growth, Enterprise). Third-party figures: Emerging from $10,000 a
  year plus seats; median of $14,750 across a sample of purchases (https://autorfp.ai/blog/bid-management-software,
  competitor source citing Vendr; unverified).
- Security, from the same competitor source: ISO 27001, 27701, 42001 and SOC 2 Type 2 (unverified on the vendor site).
- Target: enterprise proposal teams. Complaints: price, complex per-seat and add-on pricing, search tuning, constant
  library upkeep (same source; and a G2 reviewer quoted in search results saying "the price of the tool is a bit
  high", https://www.g2.com/products/responsive-formerly-rfpio/).

### 1.7 Loopio

- Core: answer library, AI drafting, project management with task assignment, due dates, completion tracking, deadline
  nudges, @mentions and comments (search summaries of https://www.capterra.com/p/133042/Loopio/ and
  https://www.getapp.com/sales-software/a/loopio/).
- Go/No-Go: an add-on built inside Salesforce, with scoring questions, an approval route and win/loss reporting in the
  CRM; for Plus, Advanced and Enterprise plans. https://loopio.com/?p=179679 (via search summary).
- Portal help, launched 3 September 2025: a browser extension that reads questions from a web portal into Loopio
  ("SmartScan for Portals") and fills answers back into the portal form ("SmartFill for Portals"); Chrome or Edge;
  formatting does not carry over. Loopio names SAP Ariba, ProposalTech and Workday; UK public sector portals are not
  named. https://www.businesswire.com/news/home/20250903992556/en (via search summary).
- 1 October 2025: "eight AI-powered innovations" announced at its Product Summit, available autumn 2025.
  https://www.businesswire.com/news/home/20251001716775/en (via search summary; the eight items were not listed).
- Pricing: not published; annual contracts (search summary of https://www.capterra.com/p/133042/Loopio/). A competitor
  says the entry tier has a 10-seat minimum and multi-step approvals need a higher tier
  (https://autorfp.ai/blog/bid-management-software; unverified).
- Complaints: AI answers "still require significant review"; rigid document mapping on import; manual library upkeep;
  export reformatting; reporting described by a rival as basic with limited win-rate visibility (search summaries of
  G2 reviews; https://www.responsive.io/blog/best-rfp-software). HubSpot marketplace reviewers said the integration
  "doesn't work" (https://ecosystem.hubspot.com/marketplace/apps/loopio, via search summary).
- Target: teams answering many similar questionnaires. Not built for UK narrative quality answers.

### 1.8 Altura (Netherlands; European public tenders)

- "Bid Book": one shared table where every stage of the bid lives; linked workflows, so a change in one flows to the
  others. https://altura.io/en
- Tender analysis: reads every document in the pack, finds go/no-go criteria and win factors, each traced to source.
- Requirement analysis: extracts requirements, checks each against past wins and certificates, gives a compliance
  status with reasons, drafts from a knowledge library.
- Clarification questions: scans the pack and the Bid Book for gaps and contradictions, drafts questions with reasons
  and a strategy for each, and "re-runs affected workflows when answers arrive".
- Risk analysis: applies the firm's own red-flag criteria to every clause, linked to the clause, with mitigations.
- Submission readiness: extracts forms, certificates, declarations, formatting rules, page limits and signing
  requirements; gives each a readiness status; can be re-run at any time.
- Approvals: a person approves each AI answer; AI content is marked. Badges: ISO 27001, GDPR, "AI Act ready".
  All from https://altura.io/en
- Pricing: by quote. A competitor says rollout takes 4 to 12 weeks and SSO is top tier only
  (https://autorfp.ai/blog/bid-management-software; unverified). Dutch-first; dashboards listed as "coming soon"
  (search summary of https://europeanpurpose.com/tool/altura).
- Standout: the nearest paid product to what the hub's cloud run does, with better clarification and readiness loops.

### 1.9 Proposify, Qwilr, PandaDoc (sales proposals)

- Proposify: Build $49 per user a month ($39 annual) with content library, AI and an MCP server, document insights;
  Grow $65 adds roles and permissions, approval workflows, account metrics, API; Scale has a $12,800 a year platform
  fee for 10 users and adds SSO, workspaces, custom reporting. E-signature on all plans. Sends to clients are metered
  (10 to 75 a month by plan). https://proposify.com/pricing
- Qwilr: Starter from $35 per user a month (annual), Growth from $55 (5-seat minimum), Scale from $75 (10-seat
  minimum); web-page proposals with e-sign, page analytics, view notifications, payment, CRM integrations, MCP;
  analytics history 60 days, 120 days or unlimited by plan. https://www.qwilr.com/pricing
- PandaDoc: Free; Starter $19 per seat a month (annual); Business $49 adds approval workflows, content library,
  recipient analytics, CRM integrations and up to three deal rooms; Enterprise by quote. Audit trail on every plan.
  https://www.pandadoc.com/pricing/
- Target: small sales teams sending quotes and proposals to private clients.
- Fit with UK public tenders: poor. Buyers require answers in their portal or their own templates, so e-signature,
  payment and "who viewed my proposal" do not apply. What does carry over: a client-facing page with a link and no
  login, view notifications, approval before send, and plain per-user monthly prices with a free start.
- Complaints: PandaDoc ease of use, signing and cost (G2 "cons" counts, via search summary of
  https://www.g2.com/compare/pandadoc-vs-proposify-vs-qwilr); Proposify lower-plan limits (search summary of
  https://www.capterra.com/p/212222/Proposify/).

### 1.10 Capture and review tools: Unanet CRM, XaitPorter, Privia

- Unanet CRM (US government contractors): configurable go/no-go forms with approval workflows; "custom process gates
  for bids and proposals"; configurable win-probability scoring that can follow Shipley or the firm's own method;
  pipeline and revenue forecasts from scored opportunities; task and milestone tracking with status, owners and next
  steps for stakeholders; central document store; mobile app; Outlook integration. No prices.
  https://unanet.com/crm-for-government-contracting/capture-management
- XaitPorter: database-driven co-authoring where several people write separate sections at once; review and approval
  workflow; dashboard of roles, tasks and document progress; automatic numbering and layout. Ratings about 4.7 from
  about 49 reviews. Complaints: learning curve; dated table and rich-text editing; multi-month rollout. Pricing by
  quote. Search summaries of https://www.capterra.co.uk/software/76385/xaitporter and
  https://autorfp.ai/blog/bid-management-software
- Privia: capture and proposal lifecycle tool for US federal bidders; calendar, pipeline, content repository, version
  control, workspace permissions down to file level, and live colour-team reviews where reviewers comment in the
  document and the lead locks it at close. Acquired by Xait; TrustRadius lists it as no longer for sale; older price
  $29 per user a month. Search summary of https://www.trustradius.com/products/privia (current status unverified).
- Shipley and Lohfeld: I found no first-party capture software. Shipley partners with pWin.ai, an AI proposal
  assistant "built with Shipley's best practices" (https://www.shipleywins.com/news/ai-powered-proposals-shipleys).
  Their value here is the method: gate reviews at set decision points, and pink, red and gold team reviews at set
  stages of completion (https://www.goveagle.com/blog/shipley-capture-proposal-glossary).

### 1.11 Shorter notes

- AI Tender Writer (UK, aimed at one or two person SMEs): free plan; Pro £149 a month or £1,490 a year; daily UK
  tender feed, AI fit scoring, unlimited AI drafting of tenders and selection questionnaires, a social value (TOMs)
  generator, a "compliance vault with expiry reminders", a re-tender radar, Word export. Its own page admits "lighter
  team workflow than dedicated bid platforms". https://aitenderwriter.com/resources/comparisons/bidding-software
  (vendor's own comparison page). This is the closest like-for-like rival to the whole 3 Suite on price and scope.
- BidWriter (UK): AI tender writing, pipeline management, framework tracking, bid library, UK data residency; Starter
  £49 a month flat with a free version and trial (search summary of https://www.capterra.com/p/10048048/BidWriter/;
  higher tiers unverified; no user reviews found).
- mytender.io (UK): AI first drafts, collaboration, content library, section delegation with enforced admin review;
  no public prices (search summary of https://www.capterra.com/p/10031061/mytender-io/).
- AutogenAI (UK origin, enterprise): AI drafting from the firm's library; quote only; ISO 27001, SOC 2 Type II and
  Cyber Essentials Plus claimed by a third party (https://autorfp.ai/blog/bid-management-software; unverified).
- BidWork (UK): despite the name it is a construction pre-construction tool: splits tender documents into
  subcontract packages, sends enquiries to the supply chain and compares revisions; from £1,500 a year; integrates
  with Excel, Procore and Causeway (search summary of https://www.softwareadvice.co.uk/software/199336/bidwork). Not
  a quality-bid tool, but relevant to construction clients' pricing side.
- TenderEyes (Tradax Group): listed as an enterprise bid management platform with qualification, pipeline, resource
  management, approval automation, bid library, CRM and CPQ integration and an API (search summary of
  https://www.sourceforge.net/software/product/TenderEyes/). Its domain www.tendereyes.com now redirects to an
  unrelated site, so whether it is still sold is unverified. "Tenderbolt AI" is a different, French product founded
  in 2024 (https://www.tenderbolt.ai/en/solutions/bid-management).
- CRM add-ons: the bid features found inside CRMs are integrations from Loopio (go/no-go inside Salesforce) and
  Responsive (HubSpot and Salesforce), not native CRM modules. I found no AppExchange app that combines go/no-go,
  bid tasks and tender tracking (unverified absence).
- Executive Compass and Expedience: nothing found in the searches run. Unverified either way.

---

## A and B. Capability list for the camp, who has it, and where the 3 Suite stands

Suite status is judged from the audit notes only. "Partly" explains what exists.

| # | Capability | Paid tools that have it (see section 1 for sources) | 3 Suite | Basis in the audit notes |
|---|---|---|---|---|
| 1 | Bid/no-bid qualification with a score | T&L, Stotles (fit score and win probability), Bidhive, Altura, Unanet, Loopio (Salesforce add-on), Responsive, Tracker Aria (summaries) | Yes | Cloud `score` run gives verdict and score; "Decide go or no-go" step |
| 2 | Go/no-go log with approval record | Bidhive, Unanet, Loopio add-on | Partly | Verdict and state are stored; no named approver or reasons log seen |
| 3 | Pipeline of prospects by stage | Stotles, T&L, Bidhive, Unanet, Tracker, BidWriter | Yes | Coming up list from the Fish3r pipeline; stage and stageLabel |
| 4 | Forecasting: value, win probability, weighted pipeline | Unanet, Stotles (win probability), Bidhive | No | `value` is carried; no weighted forecast or totals described |
| 5 | Capacity and workload planning | Bidhive (capacity, workload forecast), TenderEyes (resources) | No | Not present |
| 6 | Tasks with owners and due dates | T&L (RAG), Loopio, Responsive, Bidhive, Unanet, Tracker, XaitPorter | Partly | One computed "next action" per bid; no task list, no owners |
| 7 | Backwards plan from the deadline (milestones) | Bidhive (schedule), Tracker (milestones, unverified), Unanet | Partly | Key dates (up to 8) from the matrix; no generated internal plan |
| 8 | Calendar view and calendar feed | Privia (calendar), Unanet (Outlook) | Partly | "Next 14 days" strip; no calendar export or feed |
| 9 | Reminders and notifications (email, chat) | Loopio (nudges), Stotles (Slack, Teams), Qwilr and PandaDoc (view alerts) | Partly | Morning and weekly digest; no event-driven alerts |
| 10 | Team roles and permissions | All except single-user tools; T&L (RBAC), Proposify Grow, Stotles Expert | No | Owner-only writes |
| 11 | Approval workflows | Proposify Grow, PandaDoc Business, Unanet, Responsive, Loopio, Altura (per answer), mytender.io | No | None; single user |
| 12 | Colour-team or gate reviews by people | Privia, XaitPorter, Unanet gates, Loopio review cycles (unverified) | Partly | AI evaluator review with predicted score; no human review round, comments or sign-off |
| 13 | AI answer review against evaluation criteria | T&L (AI review), Responsive (TRACE), Altura | Yes | `review` command, per-question review, predicted score, stale flag |
| 14 | Document store per bid | Tracker, Unanet, Bidhive, Privia | Yes | Pack text, datasets, drafts, client evidence per run |
| 15 | Version control and history | XaitPorter, Privia, PandaDoc (audit trail) | Partly | One-step undo of an import (`draftsprev`); polish and unpolish; no history |
| 16 | Compliance matrix from the pack | Bidhive, Altura, Responsive | Yes | Matrix dataset, Download matrix |
| 17 | Submission readiness check (forms, limits, signatures) | Altura | Partly | Word-limit and TBC checks block the Submission copy; forms and certificates not itemised as a status list |
| 18 | Clarification log | Altura (drafts, strategy, re-run on answers); Delta (portal Q&A, buyer side) | Partly | Questions drafted, open count, deadline, responses read; no sent date, no impact tracking, no re-run on answers |
| 19 | Risk or red-flag analysis by clause | Altura, Stotles (risks in report) | Partly (unverified) | Score stage reads the pack; clause-level risk register not described in the notes |
| 20 | Portal submission help | Loopio (browser extension fills portals) | Partly | Submission copy in Word and Excel; pasted by hand |
| 21 | Content library and reuse | T&L, Loopio, Responsive, Stotles, Bidhive, Proposify, PandaDoc | Yes | `library` answer passages and lessons; client evidence |
| 22 | Starter content for new bidders | T&L (Bid Starter Pack) | Partly | Library passages exist for the owner's sectors; not packaged per customer |
| 23 | Compliance vault with expiry reminders (certificates, insurance, policies) | AI Tender Writer | Partly | `clientevidence` exists; expiry reminders not described |
| 24 | Outcome recording and debrief capture | Bidhive, Tracker (success rates), Unanet | Yes | Submitted, outcome, buyer scores and feedback, award notice |
| 25 | Win/loss analytics and reports | Bidhive, Loopio (in Salesforce), Tracker, Responsive | Partly | Data is held; lessons harvested; no dashboard or report described |
| 26 | Lessons learned fed into future bids | T&L ("continuous improvement", vague) | Yes | `harvest` command; lessons in the library |
| 27 | Client or stakeholder portal, guest collaborators | Tracker (unlicensed collaborators), Responsive (unlicensed subject experts), Qwilr and PandaDoc (client pages, deal rooms) | No | Documents and reports only |
| 28 | Discussion or comments on a bid | Tracker, Loopio, Privia | No | None |
| 29 | Integrations (CRM, Slack or Teams, SharePoint or Drive, Outlook) | Stotles, Loopio, Responsive, Proposify, Qwilr, PandaDoc, Unanet | No | Only links and cloud jobs between the suite's own apps |
| 30 | API or MCP connector | Stotles (MCP), Proposify (MCP, API), Qwilr (MCP), PandaDoc, TenderEyes | No | None exposed |
| 31 | Mobile | Unanet (app); most others are browser only; T&L says not designed for mobile | Partly | Hub tested at 390 px wide with no sideways scroll |
| 32 | Audit trail of who did what | Tracker, PandaDoc, T&L (audit info) | No | `editedAt`, `editedFrom` only |
| 33 | Security claims: MFA, SSO, ISO 27001, Cyber Essentials, UK data | T&L, Tracker, Altura, Loopio, Responsive, AutogenAI | No | Nothing claimed; single owner |
| 34 | AI drafting of answers | T&L, Stotles, Altura, Loopio, Responsive, AI Tender Writer, BidWriter | Yes | Drafts per question; revise; polish |
| 35 | Social value drafting | AI Tender Writer (TOMs generator) | Yes | Valu3 stage and `sv` answers |
| 36 | Tender finding joined to the bid record | Stotles, T&L, Tracker, AI Tender Writer, BidWriter | Yes | Fish3r pipeline to hub prospects by scheduled sync |
| 37 | Buyer and competitor award history on the bid | Stotles, Tracker, Contracts Advance, T&L Premium | Yes | `intel` on the run from Ledg3r; award notice on the run |
| 38 | Partner or teaming directory | Contracts Advance | No | None |
| 39 | E-signature, payment, proposal view analytics | Proposify, Qwilr, PandaDoc | No | Not relevant to portal tenders |
| 40 | Multi-author co-writing in one document | XaitPorter, Privia, Loopio | No | Single user; Draft3r and Valu3 swap files |
| 41 | Evidence request to the client | None found | Yes | Evidence request Word file; add evidence and revise |
| 42 | Onboarding, account manager, training, masterclasses | Contracts Advance, Tracker, T&L, Stotles Growth | No | Not a sold product yet |

---

## C. Gaps, scored

Scores 1 to 5 (5 is high): Win = helps win more bids; Time = saves the operator's time; Sell = makes the suite
sellable to small consultancies and SME bidders; Parity = how much its absence would count against the suite in a
comparison. Build size assumes browser apps, a small shared database, scheduled cloud jobs, Claude, and no server.

| # | Gap | Win | Time | Sell | Parity | Total | Build | Notes |
|---|---|---|---|---|---|---|---|---|
| G1 | Multi-user access with roles (owner, writer, reviewer, client contributor) and approvals | 2 | 2 | 5 | 5 | 14 | Large | See "Multi-user" below |
| G2 | Task list per bid with due dates, generated backwards from the deadline, plus a calendar feed and dated email reminders | 3 | 4 | 4 | 5 | 16 | Small to medium | Extends `nextStep` and `keyDates`; a scheduled job can write an .ics file and send the reminders |
| G3 | Win/loss analytics: win rate by client, buyer, sector, value band, score against outcome, loss reasons | 4 | 2 | 4 | 4 | 14 | Small | The data is already on the runs; needs one report page and a few fixed reason codes |
| G4 | Client share page: read-only bid status, key dates, outstanding evidence, with an upload box; no login | 3 | 4 | 5 | 3 | 15 | Medium | Replaces emailing the evidence Word file; see "Multi-user" for the safe way to do it |
| G5 | Human review gates (pink, red, gold or simply "first review, final review"), with comments and a dated sign-off | 4 | 2 | 4 | 4 | 14 | Small alone; medium with outside reviewers | Single user: a gate checklist and sign-off stamp per bid. Reviewer comments need G1 or G4 |
| G6 | Audit trail and a security statement (activity log, data location, backups, MFA, Cyber Essentials) | 1 | 1 | 5 | 5 | 12 | Medium | The log is small; certification and policies are business work, not code |
| G7 | Full clarification log: sent date, buyer's answer, which answers it affects, and a re-check when answers land | 4 | 3 | 3 | 3 | 13 | Small to medium | Altura's loop; the hub already holds questions, responses and the deadline |
| G8 | Compliance vault per client with expiry reminders (insurance, accreditations, policies, accounts) | 3 | 4 | 4 | 2 | 13 | Small | Dates on `clientevidence` items plus a digest line; high value for construction clients |
| G9 | Pipeline forecast: value, win chance, weighted total, and the operator's workload by week | 2 | 3 | 3 | 4 | 12 | Small | `value` and score already arrive from Fish3r; workload needs an hours estimate per bid |
| G10 | Version history of answers beyond one undo | 2 | 2 | 3 | 4 | 11 | Small to medium | Keep the last few `draftsprev` copies with labels; watch the document size limit |
| G11 | Submission readiness list: every form, certificate, declaration, attachment and signature with a status | 4 | 3 | 3 | 3 | 13 | Small | Altura has it; the matrix dataset already extracts most of it |
| G12 | Portal submission help | 2 | 3 | 3 | 3 | 11 | Large as a browser extension; small as a "copy pack" | UK portals vary; a per-question copy button and character counts get most of the gain |
| G13 | Integrations: calendar, email, Teams or Slack, Drive or SharePoint, an MCP connector | 1 | 3 | 4 | 4 | 12 | Medium | Calendar feed and email first; a read-only MCP connector would match Stotles, Proposify and Qwilr |
| G14 | Go/no-go decision record: who decided, when, and the reasons, kept with the bid | 2 | 1 | 3 | 3 | 9 | Small | A short form at the Go step |
| G15 | Self-serve onboarding: sign-up, free trial, starter library, billing | 1 | 1 | 5 | 4 | 11 | Large | Needed only if sold as software, not as a service |
| G16 | Guest comments or discussion on a bid | 2 | 2 | 3 | 3 | 10 | Medium | Depends on G1 or G4 |
| G17 | Capacity planning across a team | 1 | 2 | 2 | 3 | 8 | Medium | Little use for one person; G9 covers the solo case |
| G18 | E-signature, payments, proposal view tracking | 1 | 1 | 2 | 1 | 5 | n/a | Leave out; not how UK public tenders are submitted |

### Multi-user: what would be needed

The hub is owner-only for writes. Three levels, in rising cost:

1. Share by link, read-only (small to medium). A scheduled job or a button writes a per-bid status page (dates, next
   actions, outstanding evidence, word counts) as a separate published page that holds no secrets beyond that bid.
   The client reads it; nothing writes back. Needs: an unguessable link per bid, a way to switch a link off, and
   care that the page holds only that client's data.
2. Guest input without accounts (medium). The share page gains an upload or text box. Because guests cannot write to
   the hub database, input must land in a separate, write-only inbox collection that the owner (or a scheduled job)
   reviews and pulls into the run, as the pack import already does with a table and ticks. Needs: the platform to
   allow non-owner writes into one fenced collection, size limits, a clear "received" receipt, and the existing
   job lock so a pull never collides with a cloud run. If the platform cannot allow it, the fallback is an email
   address or shared-drive folder that a scheduled job reads.
3. True team accounts with roles (large). Needs: sign-in identity for each person; every document tagged with a
   tenant and bid; access rules enforced by the database, not by page code; role checks (owner, writer, reviewer,
   client); an activity log; and a fix for concurrent edits. The current pattern of whole-document writes with one
   undo copy will lose work if two people save at once, so answers would need to be saved one question per document
   with a version number check, which the sync script already uses for batches. Minified Draft3r and Valu3 bundles
   make this harder. Without a server, the limits are whatever identity and access rules the hosting platform gives.
   Selling to several consultancies also needs strict separation between customers; the simplest safe design is one
   separate copy of the suite and database per customer, not one shared database.

Recommendation: level 1 and 2 give most of the selling value (Tracker and Responsive both make a point of outsiders
taking part without a licence). Level 3 only if a customer with a team asks for it.

---

## D. "Go beyond" ideas

What the suite has that the paid tools mostly split across products or lack: one record that runs from the notice,
through the buyer's award history, the pack, the drafts and the evaluator review, to the result and the award notice,
with Claude able to act on a schedule. Stotles and AI Tender Writer join finding to drafting, but nothing I read in
any product closes the loop from outcome back into scoring and drafting.

1. Calibrated scoring from the suite's own results. After each outcome, compare the AI evaluator's predicted score
   per question with the buyer's real score and feedback (already typed in at "Record outcome"). Keep a running
   correction by question type and by buyer. Show it on the next bid: "our predicted scores for this buyer ran one
   band high on social value". No paid tool claims this. Size: small to medium; needs a dozen or more results to mean
   anything, so say so on screen.
2. Notice watch with consequences. A scheduled job re-reads the public notice for each live bid, spots a changed
   deadline, a new clarification answer or an amended document list, then updates the key dates, re-plans the task
   list, and marks which answers the change touches. Altura re-runs its workflows only when the user feeds answers
   in. Honest limit: this works on published notices (the hub already keeps `notice.history`); documents behind a
   portal login still have to be dropped in by hand. Size: medium.
3. Recompete radar tied to the bid record. When an award notice lands on a run (won or lost), create a prospect for
   the re-tender with the contract end date, the winner, the winning value and the lessons from this attempt already
   attached, and bring it into Coming up a set time before expiry. Contracts Advance and Tracker sell expiry data;
   none attach your own last bid, scores and lessons to it. Size: small.
4. Evidence chasing that runs itself. From the TBC items and the compliance vault, a scheduled job drafts a short
   chase for each client, dated backwards from the deadline, and the digest shows what is still missing. With the
   share page (G4) the client sees the same list. No paid tool found produces an evidence request at all. Size: small.
5. A per-client monthly report, written by the scheduled job: bids in hand, dates, outcomes, win rate, scores against
   prediction, lessons, expiring certificates, and re-tenders coming. This is the consultancy's visible deliverable
   and replaces the client login that enterprise tools sell. Size: small.
6. Buyer-specific drafting rules. Before drafting, pull the buyer's past award notices and the suite's own past
   feedback from that buyer, and state three "this buyer rewards" points at the top of each draft. Stotles offers
   "ask about any buyer"; the difference is using your own scored feedback. Size: small to medium.
7. Deadline risk flag. Combine days left, open TBC count, words over limit, unanswered clarifications and unsigned
   review gates into one plain status per bid ("at risk: 6 evidence items open with 3 working days left"), shown on
   the board and in the digest. Paid tools show RAG by task date only. Size: small.
8. Loss follow-up pack. On a loss, draft the feedback request and a one-page comparison of the winner's published
   award value and history against the bid, for the client conversation. Size: small. Legal wording must be checked
   by the owner; I have not verified statutory feedback rights here.
9. Bid economics for the consultancy. Record hours and fee per bid; report win rate and return by client and bid
   type, and feed that into bid/no-bid ("we have lost four of five under this framework lot"). Size: small.

---

## E. Where the suite already matches or beats the paid tools

- One record from notice to outcome. Stotles stops at "Submitted"; Tender Library and Tracker hold the bid but not
  the scored result against predicted scores; the hub records submission, outcome, award notice and lessons.
- Evidence request to the client and "revise with evidence": not found in any product.
- Lessons harvested after a result and stored for reuse: only vaguely claimed elsewhere ("continuous improvement").
- Automatic compliance matrix, drafts, social value answer and evaluator review in one cloud run. Altura is the only
  product read that does comparable pack analysis; none of the UK tools describe an evaluator review with a predicted
  score per question, and only AI Tender Writer mentions social value drafting.
- A stated next action and next date per bid, computed from the bid's state, where most tools show a task list the
  user must build.
- Word-limit and TBC checks that block the submission copy: a simple version of Altura's readiness check.
- Edited answers come home with a preview table and an undo, which avoids the "which file is current" problem that
  XaitPorter reviewers praise it for solving.
- Buyer award history on the bid at no extra licence cost; Contracts Advance charges £2,999 a year for the tier with
  buyer and competitor analysis, and Stotles puts spend and profiles on Growth tiers.
- UK public sector fit: question, word limit, weighting and social value are first-class fields. Loopio, Responsive,
  Proposify, Qwilr and PandaDoc are built around questionnaires or sales proposals.
- Cost: no per-seat fee. Comparable paid stacks: Tender Library £2,750 a year for one user; Stotles Bid Studio from
  about £5,940 a year; AI Tender Writer £1,490 a year.

Where it is plainly behind: anything with more than one person in it, proof of security, reporting, and reminders
that arrive at the moment something is due.

---

## F. What makes these tools sellable to small consultancies and SME bidders

Onboarding
- A free tier or short trial with no sales call: Tender Pipeline free and a two-week Library trial; Stotles free
  tiers; AI Tender Writer free plan; BidWriter free version; Tracker 3-day trial; PandaDoc free plan.
- Starter content so the first bid is not a blank page: Thornton & Lowe's Bid Starter Pack.
- Same-day access and tailored setup: Contracts Advance promises access "on the day your contract is signed" and
  tailored onboarding on every tier.
- A named person: account manager or customer success manager (Contracts Advance, Tracker, Stotles Growth).
- By contrast, enterprise tools take weeks to months to roll out (Altura 4 to 12 weeks, XaitPorter multi-month, per
  a competitor's review), which rules them out for small firms.

Pricing models seen
- Flat annual price by user band: Tender Library £2,750 for one user to £6,500 for five.
- Flat annual price with unlimited users, tiered by data depth: Contracts Advance £1,399 to £2,999.
- Monthly plans with usage caps: Stotles (reports and active bid projects per month); AI Tender Writer £149 a month.
- Per user per month with seat minimums rising by tier: Proposify, Qwilr, PandaDoc ($19 to $107).
- Quote only: Loopio, Responsive, Bidhive, Altura, Tracker, AutogenAI. Hidden prices are the most repeated complaint
  in comparison articles.
- Pattern for small buyers: a published price, under about £150 a month for a solo user or about £3,000 a year, and
  no seat minimum. Caps by number of live bids fit a consultancy better than caps by seat.

Client-facing features
- Outsiders taking part without a licence: Tracker collaborators, Responsive subject experts.
- A link the client can open without logging in, with a notice when it is viewed: Qwilr, PandaDoc.
- Software plus service: Thornton & Lowe, Contracts Advance and BiP all sell bid writing, reviews (Contracts Advance
  £750 a day) or training beside the tool. For a consultancy this is the natural shape: the tool makes the service
  visible and the service makes the tool trusted.
- For the 3 Suite, documents and reports remain acceptable if they are regular and branded; a read-only share page
  per bid would meet most of the expectation without accounts.

Trust and security claims buyers expect
- UK data location stated in plain words (T&L, BidWriter).
- Cyber Essentials as the floor for UK public sector supply chains; ISO 27001 either for the company or, as Thornton
  & Lowe words it, for the hosting environment. Enterprise tools add SOC 2 Type II and SSO.
- Two-factor login, role-based access, encryption in transit and at rest, backups, an uptime figure, and what happens
  to data at the end of the contract (all set out in T&L's G-Cloud listing, which is a good template).
- An AI statement: human stays in control, AI content is marked, answers trace to sources (Altura, T&L, Stotles), and
  a line on whether client content is used to train models. Thornton & Lowe notes that tenders "increasingly ask about
  AI use", so the suite should be able to produce an AI-use statement per bid.
- An audit trail and separation between customers (single-tenant in T&L's case).
- A G-Cloud listing itself works as a trust signal and a ready-made security questionnaire.

---

## What I could not verify

- Bidhive: the vendor site returned 503 and review sites 403, so its features rest on third-party and competitor
  write-ups; pricing unknown; how it is now packaged with Responsive is a competitor's description.
- Contracts Advance: whether the logged-in app has pipeline, notes or workflow tools. Public pages show none. The
  Vendr listing that mentions "workflow tooling" could not be read.
- Tracker Bid Manager: current features (best source is a 2019 article; the product page returned 404); tasks and
  milestones; plan prices; Aria launch dates.
- TenderEyes: whether it is still sold; its domain redirects to an unrelated site.
- Loopio and Responsive: list prices, plan contents, seat minimums and certifications come from competitors or
  search summaries; Loopio's eight October 2025 features were not itemised; nothing confirmed for 2026.
- Stotles: tasks and deadlines inside bid projects; user limits.
- Altura: prices, rollout time, integrations.
- Privia: whether it can still be bought. XaitPorter prices conflict between listings.
- BidWriter, mytender.io, AutogenAI: tiers and prices beyond the single BidWriter Starter figure.
- Executive Compass tools, Expedience, Shipley or Lohfeld first-party software, and any native Salesforce or HubSpot
  bid module: nothing found; absence is not confirmed.
- All user complaints: taken from search summaries of G2, Capterra and similar pages, not from the pages themselves.
- Qwilr, Proposify and PandaDoc prices are in US dollars from their pricing pages on 7 December 2026; UK prices not
  checked.
- Suite status for risk analysis (row 19) and certificate expiry (row 23) is inferred; the audit notes do not cover
  the cloud run's scoring logic in detail.
