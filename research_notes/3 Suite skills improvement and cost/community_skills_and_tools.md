# Community skills, MCP servers and open-source tools for a UK bid-writing toolkit (December 2026)

Method note: research done 7 December 2026. Sources were SkillsMP's public search API (queried directly, because the SkillsMP connector in this session, "llwmcp", returned "trial ended on 21 November 2026"), raw GitHub files (the GitHub REST API was blocked in this session, so star counts and last-push dates for most repos come from SkillsMP's index, not GitHub), PyPI JSON, the official MCP registry API, gov.uk and web search. No client or tender details were used in any query. "repo stars" means stars of the whole repository that holds a skill, not of the skill itself.

## 1. Anthropic's official skills repo and directory: what is relevant

### Takeaway
github.com/anthropics/skills now has 19 skills. The four document skills (docx, xlsx, pdf, pptx) and doc-coauthoring are the relevant ones, and the docx skill folder now carries an Apache 2.0 LICENSE, so it can be forked and adapted. Anthropic's separate knowledge-work-plugins repo (Apache 2.0) holds the more bid-relevant skills: grant-rfp-writer, proposal-builder and vendor-review.

### Cited Findings
- The repo lists 19 skill folders: academy-guide, algorithmic-art, brand-guidelines, canvas-design, claude-api, discernment-nudge, doc-coauthoring, docx, frontend-design, internal-comms, mcp-builder, pdf, pptx, skill-creator, slack-gif-creator, theme-factory, web-artifacts-builder, webapp-testing, xlsx. The page shows about 205k stars and 66 commits. — [anthropics/skills/skills](https://github.com/anthropics/skills/tree/main/skills); [anthropics/skills](https://github.com/anthropics/skills)
- The README says "many skills in this repo are open source (Apache 2.0)". It names docx/pdf/pptx/xlsx as the skills that "power Claude's document capabilities", shared as a reference. All skills are "provided for demonstration and educational purposes only". — [anthropics/skills README](https://github.com/anthropics/skills)
- `skills/docx/LICENSE.txt` is the Apache License 2.0 text (fetched from raw.githubusercontent.com). — [docx LICENSE.txt](https://raw.githubusercontent.com/anthropics/skills/main/skills/docx/LICENSE.txt)
- doc-coauthoring: "structured workflow for co-authoring documentation… proposals, technical specs, decision docs". SkillsMP shows its last update as 2025-12-04. — [doc-coauthoring](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring)
- New or not-yet-familiar items in the list are "discernment-nudge" and "academy-guide". I did not open these, so their purpose is unverified. — [anthropics/skills/skills](https://github.com/anthropics/skills/tree/main/skills)
- anthropics/knowledge-work-plugins (Apache 2.0 LICENSE, about 37.6k repo stars, updated 2026-09-15 per SkillsMP) contains three relevant skills:
  - `small-business/skills/grant-rfp-writer`: "finds grant and solicitation opportunities the organization actually qualifies for, runs a hard go/no-go before anyone starts writing, drafts the application"
  - `small-business/skills/proposal-builder`: turns call transcripts, photos, an RFP or drawings into a proposal
  - `operations/skills/vendor-review`
  — [grant-rfp-writer](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/grant-rfp-writer); [proposal-builder](https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/proposal-builder); [LICENSE](https://raw.githubusercontent.com/anthropics/knowledge-work-plugins/main/LICENSE)
- anthropics/claude-for-legal has a `commercial-legal/skills/stakeholder-summary` skill: "translates a contract review into a summary the business stakeholder will actually read". It may be useful for the claims-review and commercial side. — [stakeholder-summary](https://github.com/anthropics/claude-for-legal/tree/main/commercial-legal/skills/stakeholder-summary)

### Inferences
- The user's environment already has the docx, xlsx, pdf, pptx and doc-coauthoring skills (as anthropic-skills:*) and the small-business grant-rfp-writer and proposal-builder skills. The gain is in copying patterns from them, not in installing them.
- With docx now Apache 2.0, a custom "accessible Word output" or "word-count/format check" skill can legally vendor the docx skill's OOXML scripts, provided the licence notice is kept.

### Gaps
- I could not see per-skill last-commit dates because the GitHub API was blocked. I did not confirm whether xlsx, pdf and pptx also carry Apache LICENSE files; I checked docx only.
- I could not reach the claude.ai skills directory listing to check for newer first-party bid or procurement skills.

## 2. Public skills (SkillsMP / GitHub) for RFP, tender, bid/no-bid, scoring, procurement, OCDS, grants, CVs and case studies

### Takeaway
Several real, licensed proposal skills exist. The strongest pattern sources are Microsoft's `proposal-response` (MIT; traceable claim/evidence model, untrusted-content boundary) and alirezarezvani's `rfp-responder` (MIT; requirement tagging, proof-point matrix, bid/no-bid scoring scripts). There is also a UK Find a Tender OCDS skill (MIT). I found nothing specific to UK construction bids, Procurement Act 2023, clarification-question tracking, CV management or evaluator-style marking against UK published criteria.

### Cited Findings

**General RFP and tender response skills**
- **microsoft/hve-core `proposal-response`** (MIT; repo about 1.7k stars; updated 2026-11-06). "Build traceable internal-review proposal, RFI, RFP, tender, bid, and questionnaire responses from supplied questions and approved sources."
  - It has three operations: analyze, contribute and draft.
  - It registers every approved source as an `SRC` record before any claim cites it, and keeps stable IDs for questions and claims in a `response-evidence.yml` file.
  - It forces `response_status: internal_review_draft` and `release_decision: outside_skill_scope`, so the skill can never mark a bid as approved.
  - It applies an "untrusted-content-boundary" to tender documents, so instructions embedded in them are ignored.
  — [proposal-response SKILL.md](https://github.com/microsoft/hve-core/tree/main/.github/skills/project-planning/proposal-response); [LICENSE (MIT)](https://raw.githubusercontent.com/microsoft/hve-core/main/LICENSE)
- **alirezarezvani/claude-skills `commercial/skills/rfp-responder`** (MIT; v2.8.0; repo about 30.9k stars; updated 2026-10-30).
  - `rfp_parser.py` tags each requirement MANDATORY / WEIGHTED / NICE-TO-HAVE from cue words (must/shall, should/weighted numbers, may/preferred). It also extracts scoring criteria, deadlines and format constraints.
  - `response_drafter.py` builds a proof-point matrix (STRONG / PARTIAL / GAP, each tied to a verifiable source).
  - It applies the Shipley win-theme method.
  - `winrate_predictor.py` produces a factor-model win estimate with a confidence band and a deterministic BID / PARTNER-BID / NO-BID verdict.
  - It states that it "never invents claims".
  — [rfp-responder](https://github.com/alirezarezvani/claude-skills/tree/main/commercial/skills/rfp-responder); [LICENSE (MIT)](https://raw.githubusercontent.com/alirezarezvani/claude-skills/main/LICENSE)
- The same repo has `business-growth/skills/sales-engineer` ("RFP coverage gaps, competitive feature matrices… runs rfp_response_analyzer.py") and `business-operations/skills/procurement-optimizer`. — [sales-engineer](https://github.com/alirezarezvani/claude-skills/tree/main/business-growth/skills/sales-engineer)
- **mohitagw15856/pm-claude-skills** (MIT; repo about 1.3k stars; updated 2026-07). Relevant skills:
  - `plugins/pm-gov/skills/rfp-response`: "compliant, competitive response to an RFP/RFQ/ITT". Its output template runs compliance matrix, then executive summary, then a response per evaluation criterion, then proof, then assumptions/risks/clarifications, then a format check (page limits, forms, deadline).
  - `plugins/pm-construction/skills/bid-tender-review`: analyses "a construction bid or tender package for scope gaps, risk-shifting exclusions, unit-rate red flags, and front-loading in the schedule of values". It is written from the buyer side, but useful for commercial self-review.
  - `rfp-writer` and `architectural-specification`.
  These are prompt-only skills, short and generic.
  — [rfp-response](https://github.com/mohitagw15856/pm-claude-skills/tree/main/plugins/pm-gov/skills/rfp-response); [bid-tender-review](https://github.com/mohitagw15856/pm-claude-skills/tree/main/plugins/pm-construction/skills/bid-tender-review); [LICENSE](https://raw.githubusercontent.com/mohitagw15856/pm-claude-skills/main/LICENSE)
- **revfactory/harness-100 `55-rfp-responder`** (Apache 2.0; repo about 1.3k stars; last updated 2026-03-22). It runs an agent-team pipeline (requirements analysis, capability matching, technical proposal, pricing proposal) with sub-skills `win-theme-builder` and `pricing-calculator` ("cost estimation, bidding strategy, and price simulation"). It has not been updated for about 8 months. — [rfp-responder](https://github.com/revfactory/harness-100/tree/main/en/55-rfp-responder/.claude/skills/rfp-responder); [pricing-calculator](https://github.com/revfactory/harness-100/tree/main/en/55-rfp-responder/.claude/skills/pricing-calculator); [LICENSE](https://raw.githubusercontent.com/revfactory/harness-100/main/LICENSE)
- **a5c-ai/babysitter `rfx-document-generator`** (buyer-side RFx creation with evaluation criteria; about 1.9k repo stars). I did not check its licence. — [rfx-document-generator](https://github.com/a5c-ai/babysitter/tree/main/library/specializations/domains/business/supply-chain/skills/rfx-document-generator)

**UK procurement data skills (OCDS)**
- **buriedsignals/Anomaly `data-skills/gb/find-a-tender-notices`** (MIT; repo 2 stars; updated 2026-10-27).
  - It retrieves Find a Tender OCDS release packages by update window, stage (tender/award) and cursor.
  - It maps OCDS fields to a procurement-processes/awards contract (ocid/lot, buyer_id, CPV, procurement_method, tender_value).
  - It runs anomaly detectors such as `short_submission_period`.
  - It notes that contract change notices (`contractAmendment`) appear only in unfiltered pages, and it warns against treating tender value as award value.
  — [find-a-tender-notices](https://github.com/buriedsignals/Anomaly/tree/main/data-skills/gb/find-a-tender-notices); [LICENSE (MIT)](https://raw.githubusercontent.com/buriedsignals/Anomaly/main/LICENSE)
- **truonggiang0111/b2b-ai-mcp-skills `uk-gov-tenders-buyer-leads`** (Contracts Finder OCDS tenders, awards and buyer leads; 0 stars; updated 2026-11-27). No LICENSE file was found (404), so it cannot be redistributed. — [uk-gov-tenders-buyer-leads](https://github.com/truonggiang0111/b2b-ai-mcp-skills/tree/main/skills/uk-gov-tenders-buyer-leads)
- Comparable non-UK skills show the same pattern: jokull/icelandic-data `tenders` (TED API plus OCDS bulk), mvanhorn/printing-press-library `pp-eu-tenders` / `pp-tenderned` (offline EU/Dutch tender corpus CLI), tinyfish-io `tenders-finder` (Singapore). — [icelandic tenders](https://github.com/jokull/icelandic-data/tree/main/.agents/skills/tenders); [pp-eu-tenders](https://github.com/mvanhorn/printing-press-library/tree/main/cli-skills/pp-eu-tenders)

**Grants, scoring, CVs and case studies**
- K-Dense-AI/scientific-agent-skills `research-grants` covers NSF/NIH/DARPA proposals, including "review" criteria. It is US-research oriented. — [research-grants](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/research-grants)
- Searches for "evaluation rubric scoring", "case study writing", "competitor analysis tender", "word count limit", "procurement act", "clarification questions tracker" and "resume cv tailor" returned no bid-relevant skills. The results were generic evaluation harnesses, memory tools or unrelated skills. — [SkillsMP search API](https://skillsmp.com/api/v1/skills/search?q=procurement%20act)

### Inferences
- **Worth copying from rfp-responder:**
  - deterministic requirement tagging by cue words, a cheap script with no LLM tokens
  - the STRONG/PARTIAL/GAP proof-point matrix
  - a scripted factor-model bid/no-bid with named factors
  These map directly onto the user's triage and compliance-matrix skills.
- **Worth copying from Microsoft proposal-response:**
  - stable IDs for questions, claims and sources
  - "every claim cites a registered source", which suits the claims-review skill
  - an explicit untrusted-content boundary for tender packs
  - a fixed "internal draft only" status
- An evaluator-style marking skill is a genuine gap. No public skill marks drafts against UK published scoring bands (for example 0–5 descriptors) and quality/price weightings, so building one is justified.
- CV and case-study management, clarification-question logs and Procurement Act 2023 compliance (notice types, assessment summaries, standstill) also appear unserved in public skills.

### Gaps
- Star counts and last-push dates for most repos come from SkillsMP's index; GitHub was not directly queryable. I did not check licences for a5c-ai/babysitter, K-Dense-AI or jokull.
- SkillsMP returns at most about 20 results per query ranked by repo stars. Small, high-quality skills from low-star repos may have been missed.

## 3. MCP servers for UK procurement data, Word/Excel editing and document parsing

### Takeaway
Free, MIT-licensed, actively maintained options exist for:
- Companies House (aicayzer/companies-house-mcp)
- Word (GongRzhe Office-Word-MCP-Server; UseJunior safe-docx; docxredline for tracked changes)
- Excel (haris-musa/excel-mcp-server)
- cheap parsing (Microsoft MarkItDown, Docling)

UK tender-data MCPs are mostly hosted, commercial or unverified (BidSkim, Oro Intel, TenderCite, Tendergraph, MCPBundles, Apify actors). The user's own Find a Tender / Contracts Finder feed is likely as good and cheaper.

### Cited Findings

**UK tender and award data**
- The official MCP registry lists `app.vercel.tendercite/tendercite` ("Search UK public tenders and get cited evidence of deadlines, amendments, and cancellations"), `ai.tendergraph/tendergraph` ("Find public tenders, research buyers and suppliers… with source evidence") and `app.slxd/tender`. None lists a source repository. — [MCP registry API](https://registry.modelcontextprotocol.io/v0/servers?search=tender)
- Other third-party UK tender MCPs found:
  - **BidSkim** (hosted; claims coverage of Find a Tender, Contracts Finder, Public Contracts Scotland and Sell2Wales, deduplicated) — [mcp.so BidSkim](https://mcp.so/servers/bidskim-uk-tenders-contract-renewals)
  - **Oro Intel MCP** (Contracts Finder plus Find a Tender notices, awards, documents, buyer/supplier profiles, frameworks) — [glama Oro Intel](https://glama.ai/mcp/servers/oro-intel/oro-intel-mcp)
  - **MCPBundles Contracts Finder** (hosted, OCDS) — [mcpbundles](https://www.mcpbundles.com/directory/contracts-finder)
  - **Tender MCP** (Contracts Finder plus TED plus SAM.gov) — [glama Tender MCP](https://glama.ai/mcp/connectors/io.github.OjasKord/tender-mcp)
  - **Apify actors** (paid per run) — [Apify UK tenders MCP](https://apify.com/primebuyer/uk-tenders-mcp)
  I verified these only from listing pages, not their code or licences.
- Find a Tender covers above-threshold notices. Sub-threshold opportunities appear on Contracts Finder. — [Find a Tender help](https://www.find-tender.service.gov.uk/help/summarised-search)

**Companies House**
- aicayzer/companies-house-mcp (MIT; run with `npx -y companies-house-mcp`; needs a free COMPANIES_HOUSE_API_KEY; not affiliated with Companies House). The PyPI `companies-house-mcp` 0.0.6 was released 2026-04-29. — [GitHub](https://github.com/aicayzer/companies-house-mcp); [LICENSE](https://raw.githubusercontent.com/aicayzer/companies-house-mcp/main/LICENSE); [PyPI](https://pypi.org/project/companies-house-mcp)
- Alternatives:
  - bartram-companies-house (PyPI; 12 tools including officers, PSC, charges, insolvency, disqualifications; newer versions run without a key) — [PyPI](https://pypi.org/project/bartram-companies-house)
  - registry entries `com.macaroonnetwork/companies-house-live-search-v1` and `app.datatoll/uk-companies-house` — [MCP registry](https://registry.modelcontextprotocol.io/v0/servers?search=companies)

**Word and Excel**
- GongRzhe/Office-Word-MCP-Server (MIT). PyPI `office-word-mcp-server` 1.1.11 was released 2025-12-31, so it has had no release for about 11 months. Tools create and read documents, add headings/paragraphs/tables/images, format text, search and replace, and convert to PDF. It notes that documents lacking styles break heading and table operations. — [LICENSE](https://raw.githubusercontent.com/GongRzhe/Office-Word-MCP-Server/main/LICENSE); [PyPI](https://pypi.org/project/office-word-mcp-server/)
- Newer registry entries:
  - `io.github.UseJunior/safe-docx` ("surgical editing of Word .docx… with formatting preservation") — [safe-docx](https://github.com/UseJunior/safe-docx)
  - `io.github.CloudCorpRecords/docxredline` ("redline, and finalize .docx files with native Word tracked changes") — [docxredline](https://github.com/CloudCorpRecords/docxredline)
  I did not check either licence.
- haris-musa/excel-mcp-server (MIT; PyPI 2.3.9 released 2026-12-03, actively maintained). — [LICENSE](https://raw.githubusercontent.com/haris-musa/excel-mcp-server/main/LICENSE); [PyPI](https://pypi.org/project/excel-mcp-server/)

**Cheap document parsing**
- Microsoft MarkItDown (MIT; PyPI 0.1.10 released 2026-12-03) converts PDF, DOCX, XLSX and PPTX to Markdown locally. — [LICENSE](https://raw.githubusercontent.com/microsoft/markitdown/main/LICENSE); [PyPI](https://pypi.org/project/markitdown/)
- Docling (MIT; PyPI 2.156.0 released 2026-12-02) does layout-aware PDF/DOCX parsing including tables. — [LICENSE](https://raw.githubusercontent.com/docling-project/docling/main/LICENSE); [PyPI](https://pypi.org/project/docling/)
- `io.github.GeminiGeorge22/pdf-docx-to-markdown-mcp` (PDF/Word to Markdown with OCR and RAG-ready chunks) is a registry entry; its licence is unchecked. — [MCP registry](https://registry.modelcontextprotocol.io/v0/servers?search=docx)

### Inferences
- **Biggest cost win:** run MarkItDown, or Docling for table-heavy PDFs, as a local pre-processing step when reading tender packs and harvesting past submissions. Claude then reads compact Markdown instead of raw PDFs or images, and no MCP is needed (a Bash call is enough).
- **Companies House MCP:** useful for the triage skill (supplier and competitor financial checks, PSC, insolvency) and for competitor analysis of award winners from the user's award feed.
- **Commercial UK tender MCPs:** these overlap with the existing feed. Deduplication across Public Contracts Scotland and Sell2Wales (BidSkim's claim) is the only feature that might add coverage.
- **docxredline / safe-docx:** potentially useful for editing client Word templates without breaking styles. This is a known weak point, as the GongRzhe server itself notes. Check both before adopting.

### Gaps
- I could not verify maintenance, pricing or data freshness for BidSkim, Oro Intel, TenderCite or Tendergraph. None exposes a public repo or licence in the listings seen.
- I did not test any MCP server.

## 4. Open-source RFP/proposal tools (answer-library tools) whose features suggest improvements

### Takeaway
No mature, widely adopted open-source, self-hosted RFP answer-library tool was found. The market is dominated by commercial products (Loopio, Responsive/RFPIO, AutoRFP.ai). The useful open-source "features to copy" come from the skills in section 2, not from standalone apps.

### Cited Findings
- mizcausevic-dev/rfp-response-assembler (TypeScript; AGPL-3.0, confirmed from its LICENSE file; 0 stars) targets RFP coverage, evidence reuse and submission readiness. It is unproven, and AGPL is a strong copyleft licence. — [awesome.ecosyste.ms entry](https://awesome.ecosyste.ms/projects/github.com%2Fmizcausevic-dev%2Frfp-response-assembler); [LICENSE](https://raw.githubusercontent.com/mizcausevic-dev/rfp-response-assembler/main/LICENSE)
- Responsive and Loopio are described as the two market leaders, both built around a curated content library with AI first-pass answers. — [G2 best RFP software 2026](https://learn.g2.com/best-rfp-software); [G2 discussion](https://www.g2.com/discussions/what-are-the-best-rfp-response-tools-with-ai-generated-first-pass-answers-drawn-from-a-managed-content-library)
- The case for building your own tool is that "the library sits in a database you control", with the warning that you must own and maintain the content. — [Tray.ai blog](https://tray.ai/blog/why-build-your-own-rfp-tool/)

### Inferences
- These commercial library features are common in such products but I did not verify them from vendor docs here:
  - per-answer owner and review date (content freshness / expiry)
  - usage and win tracking per library answer
  - duplicate detection
  - confidence flags on AI first-pass answers
  They suggest adding "last verified", "used in bids X/Y" and "outcome" metadata to the anonymised answer library and to the harvest skill.

### Gaps
- I did not fetch Loopio or Responsive product documentation, so specific feature claims are not cited.

## 5. Buyer guidance on AI-written bids (PPN on AI, declarations, detection)

### Takeaway
PPN 017 (Feb 2025, under the Procurement Act 2023; replaces PPN 02/24) does not prohibit supplier AI use. It gives optional, "For Information Only (Not Scored)" questions asking suppliers to disclose AI use in creating tenders and to confirm the content was checked for accuracy. It warns buyers of more bids and clarification questions and of a need for extra due diligence. It says nothing about AI detection tools. Commentators say buyers cannot reliably detect AI use, but generic or identical answers are a scoring risk.

### Cited Findings
- PPN 017 was published 17 February 2025 (originally issued November 2023, as PPN 02/24 later). It states that "suppliers' use of AI is not prohibited during the commercial process". It suggests "asking suppliers to disclose their use of AI in the creation of their tender". — [PPN 017 HTML](https://www.gov.uk/government/publications/ppn-017-improving-transparency-of-ai-use-in-procurement/ppn-017-improving-transparency-of-ai-use-in-procurement-html)
- Annex B gives three example questions, each "For Information Only (Not Scored)":
  - Q1: "Have you used AI or machine learning tools, including large language models…", with a request to "confirm that they have been checked and verified for accuracy"
  - Q3: whether AI is used in delivering the products or services
  The PPN says the questions "should not be scored or taken into account when assessing a tender", and that buyers must not "discriminate against particular suppliers".
  — [PPN 017 HTML](https://www.gov.uk/government/publications/ppn-017-improving-transparency-of-ai-use-in-procurement/ppn-017-improving-transparency-of-ai-use-in-procurement-html)
- "If suppliers use AI tools to create tender responses, additional due diligence may be required". Buyers should expect a "greater volume of bids and clarification questions" and protect confidential buyer information from being used as AI training data. The page does not mention AI detection. Procurements started before 24 February 2025 follow PPN 02/24. — [PPN 017 HTML](https://www.gov.uk/government/publications/ppn-017-improving-transparency-of-ai-use-in-procurement/ppn-017-improving-transparency-of-ai-use-in-procurement-html); [PPN 017 PDF](https://assets.publishing.service.gov.uk/media/67af7ba0e270ceae39f9e279/PPN_017_Improving_transparency_of_AI_use_in_procurement.pdf)
- Burges Salmon: the refresh aligned with the Procurement Act 2023 with "no changes in policy". Authorities may still pose scored AI questions where relevant to requirements. — [Burges Salmon](https://www.burges-salmon.com/articles/102k15q/improving-transparency-of-ai-use-in-public-procurement-ppn-017-published)
- Tussell (Ben Pollard, 20 Jan 2026; a vendor article):
  - "procurement teams cannot reliably detect AI usage" but can ask
  - generic, formulaic answers score poorly
  - suppliers remain responsible for accuracy, data protection and IP
  - its FAQs are internally inconsistent on whether AI-written bids risk disqualification
  — [Tussell](https://www.tussell.com/insights/do-ai-bid-writers-work-for-public-sector-bidding)
- Trowers & Hamlins notes that bidders using the same AI platform on the same ITT could produce "substantially similar responses". Browne Jacobson says this demands skilled evaluators and nuanced scoring methodology. Scottish guidance aims to mitigate "generic" AI-only responses and says checking accuracy is the bidder's responsibility. — [Trowers](https://www.trowers.com/insights/the-ai-advantage-artificial-intelligence-and-public-procurement); [Browne Jacobson](https://www.brownejacobson.com/insights/use-of-ai-in-public-sector-procurements); [Scottish Procurement Journey](https://procurementjourney.scot/print/pdf/node/862)

### Inferences
- The toolkit should hold a standard, accurate answer to the PPN 017 Annex B disclosure question for each client: AI-assisted drafting from the client's own verified content, with human review and fact-checking. The final submission-check skill should flag any AI-disclosure question in the tender pack.
- The existing de-AI and claims-review skills fit the guidance well. The risks buyers name are inaccuracy and fabricated claims (due diligence) and generic or similar answers, not AI use as such.
- Do not paste confidential buyer documents into tools that train on inputs, given the PPN's emphasis on confidential information.

### Gaps
- I found no 2026 Cabinet Office update replacing PPN 017, and no UK guidance endorsing or using AI-detection tools on bids.
- I did not check devolved equivalents (Wales, Northern Ireland) or the Scottish SPPN in detail.

## 6. Accessibility of Word outputs (supporting gap)

### Cited Findings
- accesswatch/acb-large-print-toolkit (MIT, Copyright 2026 Jeff Bishop) is a Python CLI/GUI that audits .docx against Microsoft Accessibility Checker rules and WCAG 2.2 AA, with some auto-fixes. It is built around large-print guidelines. — [awesome.ecosyste.ms entry](https://awesome.ecosyste.ms/projects/github.com%2Faccesswatch%2Facb-large-print-toolkit); [LICENSE](https://raw.githubusercontent.com/accesswatch/acb-large-print-toolkit/main/LICENSE)
- Word's built-in checker "may not catch all possible accessibility issues". — [Maricopa accessibility handbook](https://open.maricopa.edu/accessibilityhandbook/?p=210)

### Inferences
- A small python-docx check (heading hierarchy, alt text on images and bid visuals, table header rows, document title, minimum font size) added to the final submission-check skill would cover the main gap. The ACB toolkit is a licensed source of rule logic to adapt.

### Gaps
- I did not test the ACB toolkit against bid documents.
