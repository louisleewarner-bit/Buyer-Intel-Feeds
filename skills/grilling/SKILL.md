---
name: "grilling"
description: "The interview primitive behind /grill-me, bid-kickoff and inspector-grilling: ask only outcome-changing questions, one at a time, and write decisions.md (plus glossary.md in decision-log mode). Use when another skill needs the user interviewed about a plan, bid or build."
---

# Grilling

The single interviewer in the toolset. Other skills call this one rather than asking their own open questions, so the user is asked once and later skills read the answers from disk.

## Before the first question

1. **Read what exists.** `decisions.md`, `glossary.md`, `lessons.md`, the tender pack or dataset, the repo, the brief. Never ask what a file already answers.
2. **Ask "why" first** when the purpose isn't stated. One question: what outcome is this for? Everything else depends on it.
3. **Sort the remaining unknowns into two piles:**
   - **Questions**: the answer would change the outcome, and nothing on disk answers it.
   - **Proposals**: you can make a sensible call yourself. State these as "I propose X; say if not", never as questions.

## Asking

- Use AskUserQuestion for every question. If it isn't available, ask in plain text: one question, 2-4 options lettered A-D, and an invitation to answer in their own words.
- One question at a time. 2-4 concrete options, most likely first, recommended one marked.
- Walk the decision tree branch by branch, resolving dependencies in order.
- If the codebase or files can answer it, look rather than ask.
- Stop when every outcome-changing branch is resolved, or the user says stop.

## Playback

Every three or four answers, play back 200 to 300 words in two labelled parts:

- **You said**: decisions the user made, in their words.
- **I propose**: the calls you made on their behalf, each one easy to overturn.

Carry on only after they confirm or correct.

## Decision-log mode

Switch on for multi-session work (a multi-lot bid, a tool build over several days), or when the user asks. In this mode also:

- Keep `glossary.md`: each project term, acronym or client label with a one-line definition, added as it comes up.
- Number decisions (D-01, D-02 ...) and record the reason and any rejected option.
- On a later session, read both files first and ask only about what changed.

## Output: decisions.md

Always end by writing or updating `decisions.md` in the bid or tool folder:

```
# Decisions: <project>
Updated: <date>

## Purpose
<one sentence>

## Decisions
- D-01 <decision>. Why: <reason>. Rejected: <option>. Source: user | proposal accepted
...

## Proposals not yet confirmed
- <proposal>

## Open
- [OPEN] <question that blocks work, and who can answer it>
```

Then give a five-line summary in chat and stop. Later skills (body-of-abel, cunning-plan, bid-council, trace-check) read this file first and put any new question into one numbered round with recommended answers, never a fresh interview.

## Rules

- Ask nothing whose answer would not change what happens next.
- Never invent facts about the client, buyer or evidence. A gap becomes `[OPEN]`.
- Keep each message short enough to read on a phone.
