---
name: "trace-check"
description: "Map every sub-requirement of a tender question and its scoring criteria to the paragraph that answers it, and flag gaps, overruns, structure mismatches and win themes that don't land. Use after drafting and before inspector-grilling's mark-scheme mode, or when asked 'have we answered everything?', 'trace this answer' or 'where do we answer X?'."
---

# Trace-check: requirement to paragraph

Evaluators score what they can find on the page. This skill proves that every ask is answered, where, and in the buyer's order.

## Inputs
- The question text, sub-parts, scoring descriptors, weighting and word or page limit: from the tender dataset (`questions.csv`, `requirements.csv`) or the ITT.
- The draft answer (`.docx` or text).
- The win themes and theme-to-question map from body-of-abel's `story-bible.md`, if one exists.
- `decisions.md`, so known gaps are not re-asked.

## Workflow
1. **Split the question into sub-asks.** Break each question and its descriptors into atomic asks: every verb ("describe", "demonstrate", "provide an example", "explain how you will measure") and every listed item is its own row. Keep the buyer's numbering and order. Top-band descriptor words ("robust", "evidenced", "innovative", "specific to this contract") are asks too.
2. **Number the draft's paragraphs** (P1, P2 ... include table rows and captions).
3. **Map** each sub-ask to the paragraph(s) that answer it and judge each:
   - **Met**: answered directly, with proof.
   - **Partial**: mentioned but no proof, no specifics, or buried.
   - **Gap**: not answered.
4. **Structure**: does the answer follow the buyer's order and headings? A mismatch costs evaluators time; flag it.
5. **Overrun**: word, character or page count against the limit, including tables and text boxes.
6. **Themes**: for each theme mapped to this question, quote the sentence where it lands, or flag "theme not landed". Every scored question should carry at least one theme, and every theme should land in at least two questions across the bid.
7. **Write the trace table** (also the "Answered where" column for the compliance matrix):

| Sub-ask | Source (Q ref, descriptor) | Answered where | Status | Fix |
|---|---|---|---|---|

8. **Summary**: counts of Met / Partial / Gap, the overrun, themes not landed, and the three most valuable fixes. Unmet items that need a fact go to one grilling round; fixes that are drafting go back to the drafter.

## Rules
- Quote the buyer's words for each sub-ask; don't paraphrase the requirement away.
- Don't rewrite the answer here; list fixes.
- A sub-ask "met" by a claim with no proof is Partial.
