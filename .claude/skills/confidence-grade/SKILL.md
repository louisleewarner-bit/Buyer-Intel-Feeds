---
name: "confidence-grade"
description: "Grade each drafted bid answer High, Medium or Low by how much of it is backed by the client's own sources, how old that evidence is, and how many gaps remain open. Use inside readii-draft, Draft3r or tender-response-resource drafting passes, and when asked 'how solid is this answer?' or 'which answers need work first?'."
---

# Confidence grade per answer

A first draft looks finished whether or not it is true. This grade says how far to trust each one, so the weakest go to the grilling round first.

## Inputs
- The draft answer.
- The client dataset (`evidence.csv`, `staff.csv`, `accreditations.csv`, `policies.csv`) and the tender dataset.
- The evidence register (with last-verified and expiry dates) if evidence-expiry is in use.

## Method
1. **List the claims.** Every factual sentence about the bidder: numbers, named people, accreditations, case studies, methods "we use", outcomes achieved. Ignore pure commitments ("we will ...") but note them.
2. **Source each claim:** dataset ID, document and page, or "client said, <date>". No source = unsupported.
3. **Age each source:** older than 3 years for case studies and outcomes, past its expiry for certificates and insurance, or past its last-verified date for CVs = stale.
4. **Count open markers:** `[OPEN]`, `[CONFIRM]`, placeholders.
5. **Grade:**

| Grade | Rule |
|---|---|
| **High** | at least 80% of claims sourced, no stale evidence on a scored point, no open markers |
| **Medium** | 50-79% sourced, or one stale item, or one or two open markers |
| **Low** | under 50% sourced, or any expired certificate or insurance, or three or more open markers, or any claim that contradicts a source |

6. **Output** one line per answer at the top of the draft and in the drafting log:
   `Confidence: Medium (9 of 14 claims sourced; CS-004 is from 2021; 1 open marker)`
   then a short list of the unsupported claims.

## Then
- **Low** answers go to the grilling round first (one numbered round, recommended answers).
- Medium answers get their gaps listed for the bid lead.
- The grade goes in the AI-use register's notes column for that answer.

## Rules
- Never raise a grade by deleting the open marker; supply the evidence or keep the marker.
- The grade measures sourcing, not writing quality.
