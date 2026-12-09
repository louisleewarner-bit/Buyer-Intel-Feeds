---
name: "pre-tender-signals"
description: "Scan target buyers' committee papers, capital programmes, procurement pipelines, planned procurement and preliminary market engagement notices for upcoming work, and keep a Fish3r 'signals' lane with what is coming, when, and what the buyer cares about. Extends tender-policy-context. Use monthly for target buyers, or when asked 'what's coming up at <buyer>?'."
---

# Pre-tender signals lane

Work is visible months before the tender: in cabinet and committee papers, capital programmes, procurement forward plans, pipeline notices and market engagement notices. Seeing it early lets you shape the bid story and partners before the clock starts.

## Sources (public only)
- Buyer committee and cabinet papers, forward plans, capital programmes, budget reports, procurement strategy or pipeline documents (via tender-policy-context's methods).
- Find a Tender pipeline, planned procurement and preliminary market engagement notices (Buyer Intel Feeds / Ledg3r).
- The competitor-brief expiry radar (incumbent contracts ending).
- Planning applications for the buyer's own schemes (Planning Data).

## Workflow
1. Keep a target-buyer list per client (from tender-triage's client profiles).
2. For each buyer, monthly: search new papers and notices since the last scan date. Plan the token cost first if the list is long.
3. Log each signal in the signals lane (`signals.csv` or the Fish3r lane): `buyer, signal, source (doc, date, page/item), expected route (framework / open / competitive flexible), est. value, est. tender date, client fit, buyer priorities quoted, next action, status`.
4. Pull the buyer's stated priorities (quotes with source) for body-of-abel's "understanding the client" and hot buttons.
5. Flag market engagement events and deadlines into bid-calendar.

## Rules
- Quote and cite; a forecast tender date is an estimate and says so.
- Signals are not bids: they go through tender-triage when the notice appears.
