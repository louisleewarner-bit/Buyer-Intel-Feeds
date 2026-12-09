---
name: "consistency-sweep"
description: "Sweep final bid Word files for leftover text and drift before submission: placeholders, prompts and AI chat residue, comments, tracked changes, hidden metadata, US spellings, word/character/page-limit breaches, and names, team, numbers, dates and social value figures that disagree across answers, PSQ and pricing. Use after avoid-ai-writing and inside bid-completion-check, or when asked to 'sweep', 'clean up' or 'check consistency'."
---

# Consistency and leftover-text sweep

The drift between answers you fill every week (PSQ, quality answers, pricing, social value) is where bids lose marks or fail compliance. This sweep finds it mechanically, then you judge each finding.

## When to use
- The final pass on Word files, after avoid-ai-writing and before bid-completion-check (which calls this skill).
- Any time someone asks "is everything consistent?" across a set of answers.

## Inputs
- The folder of final `.docx` answers (and PSQ export, pricing narrative, social value plan if in Word).
- **Limits** (optional `limits.csv`: `file,words,chars,pages`), taken from the compliance matrix or tender dataset. Include tables and text boxes: they count.
- **Canonical facts** (optional `facts.csv`: `key,value,variants`), from the tender dataset and client dataset, e.g. `company_name,WR-AP Ltd,WRAP Ltd|W R A P`, `contract_lead,Jane Smith,J Smith|Janet Smith`, `apprentices,12,`. Every variant found is flagged as drift.

## Run
```bash
python3 -I scripts/sweep_docx.py <answers-folder> [--limits limits.csv] [--facts facts.csv] [--out sweep.csv]
```
It reads the files only; it never edits them.

## What it checks
| Severity | Check |
|---|---|
| **High (blocks submission)** | placeholders: `[ ]`, `[TBC]`, `XXX`, `<insert>`, `[OPEN`, `[CONFIRM`, `lorem`, highlighted text; prompt or chat residue ("as an AI", "here is a draft", "certainly!", "word count:", "I hope this helps"); comments; tracked insertions or deletions; over a word, character or page limit; a canonical-fact variant |
| **Medium** | document metadata (author, last modified by, company, title, comments) that names the wrong firm, a person, or a template; figures (£, %, years, staff numbers, dates) that differ between files for the same label |
| **Low** | US spellings (organize, program as a noun, center, color, license as a noun, analyze, catalog, fulfill, modeling); double spaces; em dashes if the house style bans them |

## Then judge
1. Read `sweep.csv` (file, location, severity, check, text). Group by check.
2. For every **drift** finding, decide which value is right from the dataset or the pack, never by majority vote. If no source settles it, it is a fact to choose: ask in one numbered round (grilling rules), recommended answer first.
3. Fix with tracked changes off. Strip metadata in Word (File > Info > Check for Issues > Inspect Document) or with the docx skill.
4. Re-run until there are no High findings. Report the count by severity in two lines.

## Rules
- Never "fix" a number without a source; mark `[OPEN: evidence]` and say so.
- British English throughout unless the buyer's own documents use US spelling for a defined term.
- The sweep is a second pair of eyes, not approval. Word's own Accessibility Checker doesn't flag missing table alt text, so visuals go to bid-visual-qa.
