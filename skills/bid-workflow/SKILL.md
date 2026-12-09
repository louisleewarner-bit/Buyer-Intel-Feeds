---
name: "bid-workflow"
description: "The map of the whole bid and tool-build chain: which skill runs at each step from find to learn, the clash rules (one interviewer, one approval gate, one file set), and which files each skill reads and writes. Use when starting a bid or build and unsure what comes next, when skills seem to overlap, or when asked 'what's the process?' or 'where are we in the bid?'."
---

# Bid and build workflow: ask once, approve once

## Bids
1. **Find**: Fish3r and tender-triage (plus pre-tender-signals, competitor-brief expiry radar, BidSkim if trialled).
2. **Intake**: "download all" by hand, then **tender-pack-intake** (also flags AI clauses). cunning-plan prices the run.
3. **Qualify**: tender-dataset, compliance-matrix, the UK contract playbook (legal review-contract), **procurement-act-reference**, then Readii G/NG with a Met/Partial/Gap table, the **ai-rules-gate** and **bid-calendar** capacity.
4. **Interview**: bid-kickoff runs **grilling** (the only interviewer), which writes `decisions.md` and `glossary.md`.
5. **Decide (optional)**: **bid-council** on open, high-stakes items in `decisions.md`.
6. **Story**: tender-policy-context, **competitor-brief** and Companies House facts feed **body-of-abel**: tested themes, frames, a graphics list and the executive summary, saved as `story-bible.md`.
7. **Approve**: **cunning-plan**, the single gate for drafting and visuals, with costs (including credits), self-review, and `plan.md` saved.
8. **Draft**: readii-draft, Draft3r or tender-response-resource, with **confidence-grade** and **ai-rules-gate** register entries; visuals in bid-visuals, draw.io or Claude Design using **client-brand-pack**.
9. **Check**: **trace-check**, **inspector-grilling** mark-scheme mode (fresh context), **verification-gate**, marketing-claims-review, inspector-grilling, **receiving-review** on comments, then avoid-ai-writing with the client voice card.
10. **Finish**: **house-docx-template** fills the buyer's return; **rate-card-check**, **bid-visual-qa** and **consistency-sweep**; then **bid-completion-check** with the AI-use declaration; submit. **addendum-tracker** runs throughout.
11. **Learn**: **debrief-ledger** and **retro** write `lessons.md`, read at steps 4, 6 and 7 next time. **evidence-expiry** runs monthly. **interview-rehearsal** if there is a presentation stage.

## Tool builds (body-of-abel has no role here)
1. /grill-me in decision-log mode for multi-session builds.
2. **premortem** for big builds only.
3. to-spec and to-tickets into GitHub issues (once the company repo is set up).
4. **cunning-plan** per ticket: self-review, one approval, plan saved.
5. tdd, with Context7 for current docs; engineering:debug when stuck.
6. **verification-gate**, with MCP Inspector, **suite-check** or tests as the evidence.
7. /security-review, Anthropic's code-review, then **receiving-review**.
8. commit-commands to open the PR; Dependabot and secret scanning stay on.
9. **retro**, then handoff.
Before any third-party install: **safe-install**.

## Clash rules
- **One interviewer**: only grilling (and /grill-me on top of it) asks open questions. Every other skill reads `decisions.md` first; new questions go in one numbered round with recommended answers.
- **One approval gate per phase**: cunning-plan's. bid-kickoff's priced plan calls it; body-of-abel's "pick a shape" is a content choice, not a work gate. Don't install writing-plans, brainstorming, Spec Kit, cc-sdd or BMAD.
- **Trigger hygiene**: /grill-me is user-typed only; never install a skill both as a plugin and from skills.sh.
- **One stress test per level, at most one per job**: premortem for the plan, council for a decision, reader test for a draft, inspector-grilling for the answer you must defend.
- **One file set per bid or tool folder**: `decisions.md` and `glossary.md` (grilling), `story-bible.md` (body-of-abel), `plan.md` and `progress.md` (cunning-plan), `lessons.md` (retro), `ai-use-register.csv` (ai-rules-gate), `clarifications.csv` (addendum-tracker), `_intake/` (tender-pack-intake).
- **Cost transparency**: a council is about 11 subagent runs and a premortem one per failure reason, so cunning-plan prices them as large and offers single-pass versions.
