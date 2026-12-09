---
name: "rate-card-check"
description: "Check pricing schedules against each other and against the quality answers: day rates and grades consistent across every schedule, totals and splits add up, staff named or graded in the methodology and team answers match the priced resource, and rates sit within the buyer's caps. Use before submission, inside bid-completion-check's pricing item, or when asked to 'check the pricing' or 'do the rates tie up?'."
---

# Rate-card check

Pricing and quality are written by different people, and evaluators notice when they disagree. This ties them together. It uses the xlsx skill to read workbooks and never changes the pricing itself.

## Inputs
- Pricing schedules (`.xlsx`), rate cards, fee breakdowns, and any pricing narrative.
- Quality answers that mention staff, grades, hours, resources or programme.
- The staff matrix or team list, and the programme.
- Buyer caps or framework rate limits from the tender dataset.

## Checks
1. **Grades and rates.** Build one table: grade, role, day rate, hourly rate, per schedule. Flag any grade priced differently in two places, hourly and day rates that don't reconcile at the stated hours per day, and rates above any buyer cap.
2. **Arithmetic.** Recompute every total, subtotal, percentage split, discount and VAT line from its inputs. Flag hard-coded totals that don't match their formulas.
3. **Resource vs quality.** For every person or grade named in the quality answers (methodology, team, programme, social value), check they are priced, at a plausible effort for what the answer promises. Flag promises with no priced resource ("a full-time site manager" with 0.5 FTE priced) and priced roles never mentioned in quality answers.
4. **Programme.** Durations and phases in pricing match the programme answer.
5. **Social value figures** priced or costed (apprentices, local spend) match the social value plan.
6. **Format.** Every required cell filled, no text in number cells, no hidden rows or sheets with stale figures, protected cells untouched, file name as the ITT asks.

## Output
A table: Item / Where (file, sheet, cell or answer ref) / Issue / Severity (Block / Fix / Note). Blocks (arithmetic errors, a missing required price, a rate over a cap, a non-compliant format) feed bid-completion-check. Two-line summary first.

## Rules
- Report; don't change prices. Pricing decisions belong to the bid lead and commercial lead.
- Treat the buyer's pricing workbook as authoritative for structure.
