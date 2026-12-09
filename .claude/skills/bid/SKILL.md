---
name: "bid"
description: "One command to run a tender end to end. /bid start (with a pack zip) sets up the bid folder and runs intake; /bid next runs the next station; /bid status shows where every live bid stands; /bid check, /bid finish and /bid learn jump to those stations. Keeps bid-status.md so any session can resume. Only runs when the user types /bid."
disable-model-invocation: true
---

# /bid: run the bid line

This skill drives the eleven stations in **bid-workflow**. It doesn't redo any skill's work: it decides which one runs next, calls it, records the result, and stops at the points where Louis decides. Read bid-workflow once at the start of every /bid session.

## Commands
| Typed | Does |
|---|---|
| `/bid start` + a pack zip or folder (and optionally the client) | creates the bid folder, `bid-status.md`, runs stations 1-2, then stops at Qualify |
| `/bid next` | runs the next unfinished station for the current bid, then stops |
| `/bid status` | one line per live bid: station, next action, owner, days to deadline |
| `/bid <station>` (e.g. `/bid check`, `/bid finish`, `/bid learn`) | runs that station, after confirming earlier stations are done or explicitly skipped |
| `/bid addendum` + new download or buyer message | runs addendum-tracker and says which stations need re-running |
| `/bid switch <bid>` | changes the current bid |

With no command, act as `/bid status` if any bid folder exists, otherwise ask for the pack.

## Bid folder
One folder per tender: `<client>_<buyer>_<short-title>/`, holding the pack, `_intake/`, `_dataset/`, and the shared files (`decisions.md`, `story-bible.md`, `plan.md`, `progress.md`, `ai-use-register.csv`, `clarifications.csv`, `lessons.md`). In Claude Code it lives on disk. In the Claude app or Cowork, use a project or connected drive folder, or produce the files as downloads and say so.

## bid-status.md
Created from `templates/bid-status.md` at `/bid start`, and updated after **every** station, so a new session or another person can resume. It records: the tender, client, deadlines, AI mode, current station, a tick per station with date and outputs, open blocking items and the next action. Read it first on every command. Never trust memory over this file.

## Stations, and where /bid stops
Run each with the skills named in bid-workflow. A **stop** means end the turn and wait for Louis.

1. **Find**: skip if the pack is already in hand; note the source.
2. **Intake**: tender-pack-intake, then tender-dataset and compliance-matrix. Plan first with a light cunning-plan if the pack is large.
3. **Qualify**: procurement-act-reference, ai-rules-gate, bid-calendar, tender-triage. Show the Met/Partial/Gap table, AI mode and capacity. **Stop: go or no-go.** A no-go closes the bid with a one-line reason in bid-status.md and a debrief-ledger row (result: withdrawn).
4. **Interview**: bid-kickoff using grilling, writing `decisions.md`. **Stop when the interview ends** (it is itself interactive).
5. **Decide**: only if `decisions.md` has an open item marked high-stakes; offer bid-council or a single pass. Otherwise mark skipped.
6. **Story**: competitor-brief, then body-of-abel (bid tests). **Stop: show themes and the executive summary for approval.**
7. **Approve**: cunning-plan for drafting and visuals. **Stop: approval.**
8. **Draft**: per the approved plan, with confidence-grade and AI-use register entries. Report progress per question; stop only if the plan said so.
9. **Check**: trace-check, inspector-grilling mark-scheme mode, receiving-review on comments, marketing-claims-review, avoid-ai-writing with the client's voice card. **Stop: show the weakest answers and proposed fixes.**
10. **Finish**: house-docx-template, rate-card-check, bid-visual-qa, consistency-sweep, then bid-completion-check with the AI declaration. **Stop: "Ready to submit" or "Not ready: N blocking items".** Louis submits; Claude never submits on a portal.
11. **Learn**: after the result, debrief-ledger then retro (`lessons.md`). Offer interview-rehearsal if a presentation is scheduled.

Throughout: run addendum-tracker whenever a new download or buyer message arrives, and verification-gate before marking any station done.

## Rules
- One station per command unless Louis says "keep going"; then continue until the next stop.
- Mark a station done only with its outputs listed in bid-status.md and the verification-gate line.
- A skipped station is written as skipped, with the reason.
- If a later change (an addendum, a new decision) invalidates an earlier station, reopen it in bid-status.md and say so.
- Keep each reply short enough to read on a phone: what ran, what came out, what's next, any decision needed.
