---
name: "retro"
description: "Run a short retrospective after a submission or a tool build and write lessons.md: estimated versus actual tokens, questions asked twice, evaluator or reviewer feedback, what slowed the work, and ranked fixes. grilling, body-of-abel and cunning-plan read lessons.md first next time. Use after submitting a bid, after a debrief, after finishing a build, or when asked for a 'retro' or 'what did we learn?'."
---

# Retro: write lessons.md

A learning loop only works if the next plan reads it. This writes the lessons in one place, in a shape the planning skills read first.

## Sources (read, don't ask)
- `plan.md` and `progress.md` (cunning-plan): estimated vs actual tokens and steps that overran.
- `decisions.md` (grilling): questions asked, proposals overturned.
- This conversation or session log: questions asked twice, rework, tool failures.
- Debrief-ledger entry or assessment summary, inspector-grilling mark-scheme results, reviewer comments.
- For builds: test failures, review findings, verification gaps.

## Write lessons.md
Keep one file per bid folder and one per tool repo, plus a shared `lessons.md` at the bid library root for lessons that apply to every bid. Append; don't rewrite history.

```
## <date> <bid or build name>  (<won / lost / submitted / shipped>)
Tokens: estimated <x>k, actual <y>k (<+/-%>). Biggest overrun: <step, why>.
Asked twice: <question> -> next time read <file> first.
Feedback: <buyer reason or reviewer point, quoted>.
Lessons (ranked by impact):
1. <rule for next time, one line>  [applies to: grilling / body-of-abel / cunning-plan / drafting / build]
2. ...
Retire: <any old lesson this replaces>
```

## Rules
- Each lesson is a rule someone can follow, not a feeling ("read the pricing schedule before the team answer", not "pricing was hard").
- At most five lessons per retro; rank by severity (lost marks or broken builds first).
- Nothing personal about colleagues; lessons are about process.
- Finish with one line naming the top lesson. If the work moves to a new session, the handoff note points at lessons.md.
