---
name: "competitor-brief"
description: "Produce a one-page competitor brief for a bid, and an expiry radar of incumbent contracts, from data already held: Ledg3r award and contract data, Find a Tender and Contracts Finder notices, Companies House facts, the debrief ledger and BidSkim if trialled. Use in triage and before body-of-abel sets discriminators, or when asked 'who are we up against?' or 'what's coming up for renewal?'."
---

# Competitor brief and expiry radar

Discriminators only mean something against named rivals. This gives body-of-abel the rivals, from facts you already hold.

## Sources
- **Ledg3r / Buyer Intel Feeds**: awards and contracts by buyer, CPV and supplier (Find a Tender OCDS and Contracts Finder; the Buyer Intel Feeds connector fetches only those and Planning Data URLs).
- **Debrief ledger**: who beat us before, their scores where known.
- **Companies House** (via the Companies House MCP with your own API key, if installed): size, accounts, officers, charges, insolvency. Facts only.
- **BidSkim** (if trialled): who else bid on similar jobs, frameworks and renewals. Note that searches there show your pipeline to the vendor.
- Clarification logs (addendum-tracker) for hints about rivals' concerns.

## The brief (one page per bid)
1. **Incumbent**: who holds the current contract, start and end dates, value, extensions used, and any published performance notices.
2. **Likely rivals** (three to five): recent wins with this buyer or similar buyers, framework places, size and financial standing, known strengths, known weaknesses (only from evidence: published scores, performance notices, our debriefs).
3. **For each rival**, the one thing they will lead on and the evidence for it.
4. **Implications**: where we discriminate (feeds body-of-abel's discriminator grid), what to ghost without naming anyone, and whether incumbency makes this a no-go.
5. Every line carries its source. Unknown is written as unknown.

## Expiry radar
Across target buyers, list contracts ending in the next 6 to 24 months: buyer, title, incumbent, end date, value, whether extensions remain, and likely retender timing. Feed pre-tender-signals and bid-calendar.

## Rules
- Facts and sources only; no speculation presented as fact, and never disparage a rival in a bid.
- Don't scrape portals that bar it; use public notices and data you hold.
