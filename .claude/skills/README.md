# Bid and coding skills

Built from the research report *New skills for bids and coding* (Dec 2026). Start with **bid-workflow**: it maps every skill onto the bid and tool-build chains and sets the clash rules.

## Upgraded (replace your current copies)
| Skill | What changed |
|---|---|
| grill-me | Now a thin, user-typed wrapper (`disable-model-invocation: true`) around **grilling** |
| cunning-plan | Reads lessons.md and decisions.md first; light or full plan; 2-3 priced options; verification per step; five-point self-review; council and premortem priced as large; saves plan.md and progress.md; asks where to run; one gate per phase |
| body-of-abel | New `references/bid-tests.md`: at most 3 questions, Shipley litmus and standalone tests, discriminator rule, each theme in 2+ questions, APMP frames with word budget by weight, storyboard with action captions, executive summary first, premortem round, no number without a source |
| inspector-grilling | Mark-scheme mode: a fresh-context evaluator simulation, scored against the buyer's descriptors, run three times to show the spread; hands comments to receiving-review |
| bid-completion-check | Calls consistency-sweep, bid-visual-qa, rate-card-check and the AI declaration check; a blocking gate on high-severity findings |

## New: build first (bid day)
| Skill | Size | Notes |
|---|---|---|
| grilling | S | The single interviewer; writes decisions.md and glossary.md |
| tender-pack-intake | S-M | `scripts/intake.py`: unzip, de-duplicate, sort, rename, inventory, hash manifest, AI-clause scan, MarkItDown first read, addenda detection on re-run |
| ai-rules-gate | S-M | AI bans and declarations, AI-off mode, AI-use register, SME sign-off log, disclosure drafter; covers generated images too |
| trace-check | S-M | Every sub-ask mapped to a paragraph |
| consistency-sweep | S-M | `scripts/sweep_docx.py`: placeholders, chat residue, comments, tracked changes, metadata, US spellings, limits, fact and figure drift |
| confidence-grade | S | High, Medium or Low per answer |

## New: output quality
bid-visual-qa, client-brand-pack (BRAND.md and VOICE.md), house-docx-template (docxtpl), procurement-act-reference, addendum-tracker, rate-card-check.

## New: data that compounds
evidence-expiry, debrief-ledger, retro (writes lessons.md), competitor-brief (with the expiry radar), pre-tender-signals, bid-calendar.

## New: process and tools
bid-council (decisions only), interview-rehearsal, site-constraints-map, suite-check (Playwright plus axe), safe-install (the twelve checks), verification-gate, premortem, receiving-review, bid-workflow.

## Install
- **Claude Code:** already installed for this repo (`.claude/skills/`); for other projects copy the folders into `~/.claude/skills/` or that project's `.claude/skills/`.
- **Claude app / Cowork:** run `.claude/skills/package.sh`, then upload each zip from `.claude/skills/dist/` under Settings > Capabilities > Skills. For the five upgraded skills, replace your existing copies so the old and new versions don't both trigger.
- Scripts need Python 3 with `python-docx`; the intake first read needs `pip install 'markitdown[all]'` (Docling optional for scans and complex tables).

## Not skills: actions from the report
These are installs, settings or courses, so they are not in this folder. Run **safe-install** before each install.
- **Install:** the Companies House MCP (aicayzer, your own key); draw.io's official MCP and skill; Claude Design (switch on); security-guidance, /security-review and Anthropic's code-review in Claude Code; GitHub Dependabot and secret scanning; Pocock's tdd and handoff; MCP Inspector 0.14.1+; Context7 CLI; commit-commands; the pdf-viewer plugin; a BidSkim free-tier trial.
- **Adapt later:** Softeria ms-365-mcp-server (pilot with IT, read-only); Anthropic legal plugin with a UK playbook (NEC4, JCT, FAC-1); the operations compliance-tracking skill (see evidence-expiry); Cloudflare remote MCP for readii-hub once hosting is authorised; OCDS Kit inside buyer-intel-feeds; claude-code-action.
- **Code, not a skill:** plain-English Ledg3r query tools as read-only tools in readii-hub (the Buyer Intel artifact can't take connectors).
- **Learning:** Procurement Act Knowledge Drops and Anthropic Academy now; APMP Foundation in Q1 2027.
- **Skip:** Spec Kit, BMAD, the full Superpowers plugin, generic RFP skills, and bots on e-tendering portals.

Verify every PPN, threshold and legal point against gov.uk and legislation.gov.uk before using it in a bid.
