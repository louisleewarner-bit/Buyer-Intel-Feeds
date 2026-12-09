---
name: "bid-calendar"
description: "Build one bid calendar across all live tenders from each compliance matrix's Bid Delivery Timeline, optionally importing Clockify hours, and show capacity per person and week so workload becomes a go/no-go factor. Use at go/no-go, at weekly planning, or when asked 'can we take this on?', 'what's due this week?' or 'who is overloaded?'."
---

# Bid calendar and capacity

## Sources
- Each live tender's compliance matrix **Bid Delivery Timeline** sheet and `dates.csv` (submission, clarification deadline, internal reviews, presentations).
- Team Tracker sheets (who owns what).
- Optional: a Clockify export (CSV) of actual hours by person and project, to calibrate effort estimates.
- Leave and other commitments the user gives.

## Workflow
1. Merge all milestones into one list: `date, tender, milestone, owner, hours_estimate, status`. Clarification deadlines and submission times are hard; internal reviews are soft.
2. Estimate hours per milestone from past effort (Clockify actuals or lessons.md) where available; otherwise ask for a rough figure in one round.
3. Show a **week-by-person grid** of planned hours against available hours, flagging weeks over 85% as red.
4. For a **new tender at go/no-go**, add its timeline and show the effect: which weeks go red, which existing bid would slip. Give that as a factor for tender-triage or Readii G/NG ("capacity: Red, weeks 3-4 over by 14h for LW").
5. Output: a short list of this week's and next week's hard deadlines, the capacity grid, and any clashes. Optionally an .ics file or calendar events, only after the user approves.

## Rules
- Capacity is a decision input, not a veto; the bid lead decides.
- Don't write to calendars or time trackers without approval.
