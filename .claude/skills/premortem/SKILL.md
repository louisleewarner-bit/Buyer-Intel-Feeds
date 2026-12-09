---
name: "premortem"
description: "Assume the plan, bid or build has already failed, list the specific reasons why, investigate each (optionally one parallel agent per reason), and revise the plan. Use for big builds or high-value bids when cunning-plan approves it, inside body-of-abel's 'we lost: why?' round, or when the user asks for a premortem."
---

# Premortem

## Cost
Single-pass (default): one context lists and tests the reasons. Parallel: one subagent per failure reason, so token-heavy; cunning-plan prices it as large and offers the single pass as the cheaper option. At most one stress test per level per job: premortem for the plan, council for a decision, reader test for a draft, inspector-grilling for the answer you must defend.

## Workflow
1. **Frame**: "It is <date after deadline/launch>. This <bid lost / build failed>. Why?" Read `plan.md`, `decisions.md`, `story-bible.md` and `lessons.md` first.
2. **List 5-8 specific failure reasons**, not generic ones. Bids: price too high vs the incumbent, a theme with no proof, a non-compliant return, a missed addendum, the AI ban breached by a graphic, a weak named lead, capacity crunch in the final week. Builds: an API limit, a dependency that breaks, an untested path, a security hole, an unclear owner.
3. **Investigate each** (in sequence, or one subagent each): how likely, what evidence points to it now, what early warning would show it, and the cheapest change that prevents it.
4. **Rank** by likelihood × impact.
5. **Revise**: propose specific changes to the plan or story bible. Changes to scope or cost go back through cunning-plan; open facts go to one grilling round.

## Output
Table: Reason / Likelihood / Impact / Evidence now / Prevention / Owner. Then the revised plan items. Add the top reasons to `lessons.md` if they recur.
