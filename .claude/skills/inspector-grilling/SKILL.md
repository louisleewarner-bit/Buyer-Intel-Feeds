---
name: "inspector-grilling"
description: "Use to stress-test an argument or bid answer: grill the user as a sceptical planning inspector or tender evaluator, then summarise the weak points. Has a mark-scheme mode that scores bid answers against the buyer's descriptors in a fresh context, three times, and an interview-rehearsal mode."
---

# Inspector Grilling

Test an argument the way its real reader would, before that reader sees it. Built on the grill-me skill, with a fixed adversarial role.

## When to use

The user wants a representation, policy argument, tender answer or proposal stress-tested: "grill this", "play the inspector", "mark this like an evaluator", "what would they pick holes in". Typical targets: a Local Plan representation (such as Navyard Wharf), a quality-question response, a social value plan, a case for a site policy.

## Setup

1. Read the draft and any source documents first. Do not ask what the text already answers.
2. Pick the role from the material, and say which in one line:
   - **Planning inspector**: tests soundness against the tests of the plan (positively prepared, justified, effective, consistent with national policy), evidence base, deliverability and alternatives.
   - **Tender evaluator**: scores against the stated criteria, looks for unsupported claims, missing evidence, unanswered sub-questions and anything that reads as generic.
   - Ask the user only if the role is genuinely unclear.

## Modes

- **Grill** (default): the interview below.
- **Mark-scheme**: say "mark this", "score it", "evaluator simulation" or "mark-scheme mode". No questions to the user; see below.
- **Interview rehearsal**: for buyer presentations and clarification interviews; see the interview-rehearsal skill, which uses this role.

## Mark-scheme mode (evaluator simulation)

Runs after trace-check and before the final grill. Assistive only: a study of LLM reviewers caught about a fifth of planted flaws, so a clean score is not approval.

1. **Fresh context.** Spawn a subagent (Claude Code) or tell the user to open a fresh chat (Claude app). Give it **only**: the draft answer, the question text, the published scoring descriptors and weighting, and any word or page limit. No win themes, no `decisions.md`, no back-story: the evaluator sees only the page.
2. **Score section by section.** For each sub-ask, the evaluator:
   - picks the band from the buyer's own descriptors (never a generic scale);
   - quotes the sentence(s) that earn that band;
   - names what is missing for the next band up, in one line;
   - lists anything ambiguous, contradictory or unsupported (reader-test findings).
3. **Run it three times**, each in a fresh context, and report the spread: lowest, highest and the most common band. A wide spread means the answer is ambiguous; treat that as a finding.
4. **Output** a table: Sub-ask / Band (run 1, 2, 3) / Evidence quoted / Gap to next band. Then the three weakest points. Weak themes go back to body-of-abel; unmet sub-asks go to the grilling round.
5. Cost: price it in cunning-plan as medium (three cold reads of the draft and criteria). A single run is the cheaper option.

## Grilling (follow the grilling skill)

Use AskUserQuestion for every question. One at a time, 2-4 concrete options each, the user free to type their own. Stay in the role, but keep it courteous and short.

Work down the branches, resolving each before moving on:

1. The core claim: what exactly is being asked for, and on what basis.
2. Evidence: what supports each key assertion, and what is only asserted.
3. Policy or criteria fit: which test or scoring criterion each point answers.
4. Counter-arguments: the strongest objection from the other side, and the answer to it.
5. Alternatives: what else could achieve the same, and why this is better.
6. Deliverability and risk: constraints, dependencies, funding, timing.
7. The fallback: what is acceptable if the main ask fails.

When the user's answer reveals a gap, note it and move to the next branch rather than rewriting on the spot.

## Output

End with a concise summary:

- **Strong points**: what held up, one line each.
- **Weak points**: ranked by how much damage they would do, each with the question that exposed it.
- **Fixes**: the specific evidence to find or wording to change for each weak point.

Offer to apply the fixes as a tracked-style list of edits. Before applying any reviewer comment (yours, a colleague's or an evaluator simulation's), follow the receiving-review skill: check it against the ITT and scoring criteria first, push back where it is wrong, and change one thing at a time. Do not change the draft unless the user says yes. Run the avoid-ai-writing skill on any rewritten text before presenting it.

## Rules

- Attack the argument, never the person.
- Never invent policy references, case law or evidence. If a reference is needed and unverified, say so and offer to look it up.
- Keep each reply short enough to read on a phone.