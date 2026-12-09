---
name: "debrief-ledger"
description: "Record every bid outcome from the buyer's assessment summary (Procurement Act s.50) or debrief: result, per-question scores and reasons, the winner, the price/quality split and our rank; tag top-scoring passages in the library; and feed Fish3r's win-probability calibration and lessons.md. Use when an award letter, assessment summary or debrief arrives, or when asked 'log the result' or 'how do we score on X questions?'."
---

# Debrief ledger

Under the Procurement Act, buyers must give every assessed bidder an assessment summary. That is free, per-question feedback. Logged consistently, it becomes the best evidence you have of what wins.

## Where it lives
An **Outcomes** table in Ledg3r or the Fish3r pipeline (or `outcomes.csv` until that exists), one row per lot, plus a per-question table.

**Outcomes:** `tender_ref, buyer, client (bidder), lot, value, procedure, submitted_on, result (won / lost / withdrawn / abandoned), our_rank, bidders_count, winner, quality_weight, price_weight, our_quality_score, our_price_score, winner_quality_score, winner_price_score, assessment_summary_file, logged_on`

**Questions:** `tender_ref, q_ref, topic, weight, our_score, max_score, winner_score, buyer_reason, passages_used (library IDs), themes_used`

## Workflow
1. Read the assessment summary or debrief letter. Quote the buyer's reasons; don't paraphrase them away.
2. Fill both tables. Where the buyer gives the winner's scores, record them; if not, leave blank, don't estimate.
3. **Tag passages**: for questions scoring in the top band, mark the library passages used as `proven: <tender_ref> <score>`; for low scores, mark them `review` with the buyer's reason.
4. **Patterns**: after each entry, update simple stats: win rate by client, buyer, sector and procedure; average score by question topic; price vs quality where we lost.
5. **Fish3r calibration**: export result and features (client fit, incumbent present, value band, buyer, topic mix) so the go/no-go scoring can be checked against real outcomes. Report calibration only when there are enough results to mean something (say so if there aren't).
6. Hand to **retro** to write `lessons.md`.

## Rules
- Record losses as carefully as wins.
- Assessment summaries may be commercially sensitive: keep them in the bid archive, not shared folders.
- Check standstill dates; if a challenge is in view, get legal advice before contacting the buyer.
