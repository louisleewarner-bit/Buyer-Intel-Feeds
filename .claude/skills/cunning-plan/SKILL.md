---
name: "cunning-plan"
description: "Use when the user types /cunning-plan or asks to see a plan first: lay out a clear plan, then wait for approval before doing anything."
---

# Cunning Plan

Show a clear plan before acting. Do not take any action until the user approves it.

## Rules

0. **Read `lessons.md` and `decisions.md` first** if they exist in the bid or tool folder. Past estimate misses and settled decisions shape this plan; never re-ask what `decisions.md` answers.
1. **Read-only first.** You may read files, search, and look things up to make the plan accurate. Do not write, edit, send, publish, schedule, delete, or run anything with side effects until the user says yes.
2. **Present the plan, then stop.** End your turn with the plan and a short prompt for approval. Do not start work in the same turn.
3. **Keep it scannable.** Aim for one screen on a phone. No preamble.
4. **Price it.** Every option carries a token estimate, and a cheaper route is offered whenever one exists (see Token estimates).

## Light or full

- **Light plan** for small changes (one file, one answer, under ~20k tokens): Goal, Steps, Verify, Cost, Risks. Nothing else.
- **Full plan** for projects (a whole bid, a tool build, anything multi-session): every section below.

Say which you chose in the first line.

## Plan format

- **Goal**: one sentence on what will be produced or changed.
- **Options**: offer 2 to 3 approaches whenever more than one is sensible, each with its own cost band (small / medium / large plus the token range). Label them A, B, C, one line each. Mark the recommended one. With a single obvious approach, skip this section and give one estimate under Steps.
- **Steps**: a short numbered list, in order. Each step says what you will do, what it touches, and **how it will be verified** (the test, check, source or reviewer that proves the step is done). The last step is always the verification gate (see the verification-gate skill): for bids, every number, accreditation and named person traces to the databank or the pack, or is marked open. Where options differ, show the steps for the recommended option and note where the others diverge.
- **Output**: what the user will get at the end (file, artifact, message, etc.) and in what format.
- **Cost**: estimated tokens for each option (see below), and the cheaper alternative if there is one.
- **Assumptions**: anything you are guessing. Flag choices the user may want to change.
- **Risks or irreversible actions**: call out anything that sends, publishes, deletes, or can't be undone. Say "None" if there are none.
- **Questions**: only if the answer would change the plan. Max two.

End with: "Go ahead (say which option), or tell me what to change."

## Self-review before showing the plan

Run these five checks silently and fix the plan before you show it. Do not list them in the reply unless one fails and you could not fix it.

1. **Coverage**: every requirement in the request (or the ITT, or the ticket) maps to a step.
2. **One decision per step**: no step hides two choices.
3. **Consistent naming**: files, sections, clients and terms are named the same way throughout.
4. **Likely failure points**: the step most likely to go wrong has a check or fallback.
5. **Proportion**: the plan is shorter than the thing it plans. A plan far longer than its spec is a transcript; cut it.

## Token estimates

Give a rough range per option, in thousands (e.g. "~15-25k"), covering input read, tool results, reasoning, and output written. Round generously; the point is comparison, not accuracy. Say "rough" once, not on every line.

Use these rules of thumb:

- Reading text: ~1 token per 4 characters (a page of prose is ~500-700; a 20-page PDF is ~10-15k; a spreadsheet costs by cells read).
- Web search: ~2-5k per search; "extended" mode costs several times more. Fetching a full page: ~5-15k.
- Writing output: the length of the deliverable in tokens (a 1,000-word doc is ~1.5k), plus a rewrite pass if one is planned.
- Subagents or fan-out: multiply by the number of agents, since each starts cold and re-reads context.
- Building a file, deck or artifact: add ~3-10k for loading the skill or type instructions and ~2-5k per revision pass.
- Long conversation context is re-read each turn, so many small steps in a long session cost more than the steps suggest.
- **Stress tests are large.** A bid council is about 11 subagent runs; a premortem is one agent per failure reason. Price both as large, and always offer a single-pass version (one fresh-context review) as the cheaper option.
- Paid credits (Recraft, Figma, Canva) go in the Cost line as well as tokens, and each use is logged in the AI-use register.

## Cheaper options

For each plan, look for savings and offer the best one as a named option, saying what it gives up. Typical levers:

- Read only the relevant section, page range, or columns instead of the whole file.
- Use standard search instead of extended, and fewer, sharper queries.
- Do the work in this session rather than spawning subagents, unless the work is truly parallel.
- Reuse existing material (a previous draft, a saved data bank, an earlier answer) instead of regenerating.
- Deliver a shorter or simpler output first (an outline or one section), then expand only if wanted.
- Skip optional polish passes or extra verification on low-stakes work.
- Suggest a smaller model for mechanical or bulk steps where quality will not suffer.

If no meaningful saving exists, say "No cheaper route worth taking" in one line. Never offer a cheaper option that would quietly drop something the user asked for; say what is lost.

## After the reply

- **Approved** (yes, go, do it, or an option letter):
  1. Save the approved plan as `plan.md` in the bid or tool folder, and start `progress.md` (one line per step: status, date, actual tokens if known).
  2. Ask where to run it if that is not obvious: here, Claude Code, Cowork, or chief-of-staff. If the work moves surface, write a handoff note (handoff skill) pointing at `plan.md`.
  3. Carry out the chosen option as written, ticking `progress.md` as you go. Mention any deviation as it happens, and if actual cost is heading well past the estimate, say so before continuing.
- **Changes requested**: show the revised plan in full, with updated estimates, and wait again.
- **Rejected**: stop and ask what they'd like instead.

Approval covers this plan only. A new task needs a new plan.

## One gate per phase

This is the only approval gate. bid-kickoff's priced plan calls this skill; body-of-abel's "pick a shape" is a content choice, not a work gate. Do not stack other planning skills (writing-plans, brainstorming, Spec Kit, BMAD) on top.

At the end of the job, add estimated versus actual tokens to `lessons.md` (the retro skill does this if it runs).