# Skill pack audit against Anthropic skill-authoring best practice (December 2026)

Scope: 23 skill folders in the session scratchpad `skillpack/skills/`. Read-only audit. Confidential content (client names, bid passages, library text, artifact IDs) is deliberately not quoted; files and sections are referred to by name only. Token figures use the docs' rule of thumb of about 4 characters per token (bytes / 4), so treat them as estimates. "Local" sources are files in the audited pack (path relative to `skillpack/skills/`).

## Q1. What does Anthropic currently recommend for writing skills?

### Takeaway
Anthropic's guidance is consistent across the platform docs, the Claude Code docs, skill-creator and the engineering posts. Descriptions should be specific and say when to trigger, with the key use case first. SKILL.md should stay under 500 lines and about 5k tokens, with detail split into one-level-deep reference files that are loaded only when needed. Deterministic work belongs in scripts that are run rather than read. Each skill should do one job. Skills should be built and tuned against evals: with-skill against baseline runs, plus trigger tests. In Claude Code, the listing of every skill's description shares a budget of 1% of the context window, so long descriptions crowd out other skills' descriptions.

### Cited Findings
**Structure and size**
- SKILL.md body: "Keep the `SKILL.md` body under 500 lines for optimal performance. Split content into separate files when approaching this limit." — [Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- Loading levels: metadata takes about 100 tokens per skill and is always loaded. Instructions load when the skill triggers and should stay "Under 5k tokens". Resources cost nothing until accessed: "Scripts run through bash, and only their output enters context." — [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- Default assumption: "Claude is already very smart. Only add context Claude doesn't already have… Does this paragraph justify its token cost?" — [Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- "Don't state the obvious… A skill that restates what Claude would do by default adds context without adding value"; "The highest-signal content in any skill is the Gotchas section." — [Lessons from building Claude Code: How we use skills (Jun 2026)](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- "Avoid railroading Claude… State the goal and the constraints, not every step." — [Lessons from building Claude Code](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- Avoid time-sensitive information, or move it to an "old patterns" section; use consistent terminology. — [Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

**Descriptions and triggering**
- `name` is at most 64 characters (lowercase letters, numbers and hyphens). `description` is at most 1,024 characters, written in the third person, and says both what the skill does and when to use it. Claude "uses it to choose the right Skill from potentially 100+ available Skills." — [Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- Claude Code: "the combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing… Put the key use case first." — [Claude Code skills](https://code.claude.com/docs/en/skills)
- Listing budget: "if you have many skills, Claude Code drops some descriptions to fit the listing's character budget, which removes the keywords Claude needs to match your request. The budget scales at 1% of the model's context window… drops descriptions starting with the skills you invoke least." Low-priority skills can be set to `"name-only"` in `skillOverrides`. — [Claude Code skills, troubleshooting](https://code.claude.com/docs/en/skills)
- Triggers too often: "Make the description more specific" or add `disable-model-invocation: true` for manual-only workflows. — [Claude Code skills](https://code.claude.com/docs/en/skills)
- "The description field is not a summary, it's a description of when to trigger this skill." — [Lessons from building Claude Code](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- skill-creator says Claude tends to under-trigger skills, so descriptions should be a little "pushy", and all "when to use" information belongs in the description rather than the body. — [skill-creator SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md)
- Conflict on length: the claude.ai Help Center lists the description limit as "200 characters maximum" — [Creating custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills). The platform docs give 1,024 — [Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview). Several skills in this pack are well over 200 characters and still installed, so the Help Center figure looks stale or unenforced, but it is unverified.

**Progressive disclosure**
- "Keep references one level deep from `SKILL.md`." Nested references may be only partly read (for example with `head -100`). — [Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- Reference files over 100 lines should start with a table of contents ([Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)). skill-creator puts the threshold at 300 lines ([skill-creator](https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md)).
- Domain-split pattern: organise references by domain and offer a grep search so that only the relevant file or section is read. "This keeps token usage low." — [Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- "If certain contexts are mutually exclusive or rarely used together," keeping the paths separate "will reduce the token usage." — [Equipping agents for the real world with Agent Skills (Oct 2025)](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- After auto-compaction, Claude Code re-attaches "the first 5,000 tokens of each" skill, with a combined budget of 25,000 tokens. Older skills can be dropped, so "put the most important instructions near the top of `SKILL.md`." — [Claude Code skills](https://code.claude.com/docs/en/skills)

**Scripts**
- Utility scripts "Are more reliable than generated code; Save tokens; Save time; Ensure consistency". Prefer scripts for deterministic operations, and say whether a script should be run or read. — [Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- "sorting a list via token generation is far more expensive than simply running a sorting algorithm." — [Engineering blog](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
- Plan-validate-execute: write an intermediate plan file, validate it with a script, then apply it. — [Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- "If every test run independently wrote a similar helper script… bundle the script." — [agentskills.io: Evaluating skills](https://agentskills.io/skill-creation/evaluating-skills)
- A rule that must hold every time belongs in a hook, not the skill text. — [Claude Code skills](https://code.claude.com/docs/en/skills)

**Scope and overlap**
- "The best skills fit cleanly into one [category]; the ones that try to do too much straddle several and confuse the agent." — [Lessons from building Claude Code](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- "Multiple focused skills compose better than one large skill." — [Creating custom skills](https://support.claude.com/en/articles/12512198-creating-custom-skills)
- Skills can compose by name: "You can just reference other skills by name, and the model will invoke them if they are installed." — [Lessons from building Claude Code](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)
- Descriptions that are "too broad" cause false triggers, and ones that are "too narrow" never fire. — [Improving skill-creator (Mar 2026)](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills)
- I found no official Anthropic rule on merging overlapping skills. Third-party guides advise merging duplicates or splitting and sharpening descriptions — [coworkstrategy.com](https://coworkstrategy.com/guides/claude-skills-conflict/).

**Evals**
- Build evaluations before extensive documentation. Use three scenarios, a baseline without the skill, minimal instructions, then iterate. — [Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- Format: `evals/evals.json` with `prompt`, `expected_output`, `files` and `assertions`. "Start with 2-3 test cases." Run each case with and without the skill (or against the old version) in a clean context. Record tokens and duration. Grade into `grading.json` with evidence, and aggregate into `benchmark.json` with a delta for pass rate, time and tokens. — [agentskills.io](https://agentskills.io/skill-creation/evaluating-skills)
- Trigger tuning: about 20 queries (8–10 should trigger, 8–10 should not, including near-miss negatives), a 60/40 train/test split, and up to 5 iterations. — [skill-creator](https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md)
- skill-creator's benchmark mode tracks pass rate, elapsed time and token usage. Blind A/B comparators judge two versions. Description optimisation "improved triggering on 5 out of 6 public skills". If the base model passes without the skill, the skill may be obsolete. — [Improving skill-creator](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills)
- "Keep the skill lean. Fewer, better instructions often outperform exhaustive rules." Prefer explaining why over ALWAYS/NEVER directives. — [agentskills.io](https://agentskills.io/skill-creation/evaluating-skills); skill-creator calls all-caps MUSTs "a yellow flag" ([skill-creator](https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md)).

### Inferences
- The main cost levers for this pack follow from the guidance. Every session pays for the description listing, which also decides which skills can trigger at all. Each invocation pays for SKILL.md plus any "read first" references. Turns spent generating code that a script could run cost tokens and add risk.
- With hundreds of plugin skills installed in this account, the 1% listing budget is under pressure. Long descriptions in this pack (see Q2) both cost tokens and raise the chance that other pack skills lose their descriptions.

### Gaps
- I found no official per-surface figure for claude.ai's own skill-listing budget. The 1% figure is for Claude Code.
- The 200 versus 1,024 character conflict for claude.ai descriptions is unresolved.
- I found no official guidance on handling overlapping skills beyond "make descriptions specific", "one workflow per skill" and "compose by name".

## Q2. Inventory: size, bundled files and dependencies of each skill

### Takeaway
The pack has about 170 KB of SKILL.md text (about 42k tokens if all were loaded) and about 10,200 characters of descriptions (about 2.5k tokens in every session's listing). Most bundled content is in three places: the tender-response-resource library (308 KB, about 77k tokens), mark-of-cain's references (196 KB, of which 165 KB is a vendored copy of the upstream AI-writing catalogue), and avoid-ai-writing's 32 KB SKILL.md. Twelve bundled files that SKILL.md bodies point to are missing from the snapshot. No skill has evals.

### Cited Findings
Sizes are from `wc` on the local files. "desc" is the description length in characters. "~tok" is the SKILL.md size / 4.

| Skill | SKILL.md words / bytes / lines | desc | ~tok | References, scripts, assets | Depends on (by name) |
|---|---|---|---|---|---|
| avoid-ai-writing | 4,800 / 32,393 / 310 | 411 | 8.1k | none present; body requires `references/patterns.md` "in full" plus `scripts/check-style.js`, `scripts/normalize-quotes.js` and `examples/*` (all MISSING) | — (called by 6 others) |
| bid-completion-check | 431 / 2,782 / 35 | 192 | 0.7k | none | avoid-ai-writing, docx |
| bid-kickoff | 495 / 3,010 / 53 | 145 | 0.8k | none | grill-me, cunning-plan, tender-triage, avoid-ai-writing |
| bid-marketing-visuals | 470 / 2,870 / 41 | 166 | 0.7k | none | cunning-plan, frontend-design, bid-visuals, avoid-ai-writing |
| bid-visuals | 1,215 / 7,553 / 89 | 676 | 1.9k | 6 refs (12 KB), `render.py` (39 KB), `brand_check.py`, 8 JSON assets | tender-dataset, docx |
| body-of-abel | 1,346 / 8,359 / 82 | 991 | 2.1k | story-shapes (7.6 KB), 5 form files (31 KB), bid-story-library (24 KB), 2 templates (6 KB); links to mark-of-cain's `references/voice.md` across skills | grill-me, cunning-plan, tender-response-resource, creative-writing-partner, mark-of-cain |
| buyer-intel-feeds | 755 / 5,075 / 43 | 608 | 1.3k | `update.py` (22 KB) | (three-suite) |
| compliance-matrix | 633 / 4,630 / 55 | 273 | 1.2k | `assets/…Template.xlsx` and `scripts/fill_matrix.py` (both MISSING) | tender-dataset, "psq" (not in pack), xlsx |
| cunning-plan | 745 / 4,300 / 62 | 136 | 1.1k | none | — |
| deep-research | 2,037 / 13,132 / 146 | 570 | 3.3k | 2 refs (10 KB) | — |
| grill-me | 296 / 1,887 / 24 | 195 | 0.5k | none | — |
| inspector-grilling | 476 / 2,895 / 51 | 149 | 0.7k | none | grill-me, avoid-ai-writing |
| mark-of-cain | 1,786 / 10,741 / 98 | 785 | 2.7k | voice (10.6 KB), tells (14.5 KB), forms (6 KB), upstream-patterns (165 KB), `scan.py` (14 KB) | avoid-ai-writing, creative-writing-partner, creative-project-designer |
| marketing-claims-review | 731 / 4,645 / 58 | 201 | 1.2k | none | — |
| site-logistics-plan | 951 / 5,598 / 62 | 195 | 1.4k | none (no scripts despite a code-heavy workflow) | bid-visuals, deep-research, avoid-ai-writing |
| social-value-plan | 443 / 2,827 / 38 | 136 | 0.7k | none | — |
| submission-harvest | 880 / 5,434 / 52 | 632 | 1.4k | anonymise.md, `harvest_export.py` | tender-response-resource, skill-creator |
| tender-dataset | 505 / 3,352 / 39 | 192 | 0.8k | none | xlsx |
| tender-policy-context | 2,122 / 13,306 / 160 | 703 | 3.3k | schema (6 KB), where-to-look (9 KB) | tender-dataset, xlsx |
| tender-prompt-maker | 1,048 / 6,870 / 114 | 780 | 1.7k | `references/prompt-template.md`, `extraction-checklist.md`, `source-starters.md` and `scripts/extract_pack.py` (all MISSING) | tender-dataset, compliance-matrix, "psq", grill-me, deep-research, avoid-ai-writing |
| tender-response-resource | 1,752 / 11,418 / 102 | 959 | 2.9k | 12 category files, 15.5–37.6 KB each (308 KB total, 2,300–5,550 words and 24–63 headings each) | social-value-plan, inspector-grilling, compliance-matrix, tender-dataset |
| tender-triage | 833 / 5,296 / 61 | 399 | 1.3k | clients.md (1.3 KB) | (reads three-suite apps directly) |
| three-suite | 983 / 6,854 / 76 | 675 | 1.7k | 4 scripts (33 KB) | buyer-intel-feeds |

- Source for every row: local files under `skillpack/skills/*` (sizes from `wc -c`, `wc -w` and `wc -l`; missing files found by checking every `references/`, `scripts/`, `assets/` and `examples/` path named in each SKILL.md against the folder).
- No skill has an `evals/` directory (local: `ls */evals` returns nothing).
- Every SKILL.md is under 500 lines. The longest is avoid-ai-writing at 310 lines, but at about 8.1k tokens it is over the docs' guide of "under 5k tokens" for level 2 — [Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview). tender-policy-context (about 3.3k) and deep-research (about 3.3k) are within it.
- Four descriptions are within 100 characters of the 1,024 cap or over 750 characters: body-of-abel 991, tender-response-resource 959, mark-of-cain 785 and tender-prompt-maker 780 (local).
- Observation from the live session listing in this environment: only a minority of this pack's skills were shown with a description. tender-triage, bid-kickoff, three-suite, buyer-intel-feeds, compliance-matrix, tender-dataset and others appeared name-only. This matches the documented behaviour of dropping the descriptions of least-invoked skills when the listing overflows — [Claude Code skills](https://code.claude.com/docs/en/skills).

### Inferences
- The name-only listing is the most important reliability finding. Without a description, a skill such as tender-triage can only be reached by `/name` or by another skill naming it, and its trigger phrases do nothing. Shorter descriptions across the pack, and turning off unused plugin skills, would free budget.
- Missing files mean three skills (avoid-ai-writing, compliance-matrix, tender-prompt-maker) cannot follow their own first steps as packaged. Either the snapshot is incomplete or the installed copies are broken. This needs checking against the installed versions.

### Gaps
- I could not tell whether the missing files exist in the installed (synced) copies. The audit covered the scratchpad snapshot only.
- The exact listing budget on claude.ai and Cowork is unknown.

## Q3. Problems found: overlap, mis-triggering, conditional loading, script candidates, stale items

### Takeaway
There are five clusters of overlap, each with conflicting instructions: anti-AI editing, bid narrative and kickoff, social value, the 3 Suite operations, and the tender dataset contract. There are two very large always-read loads: avoid-ai-writing's catalogue and the tender-response-resource category files. Several workflows regenerate code each run (docx checklists, georeferencing, pack extraction) where a bundled script belongs. There are stale or missing file references in three skills.

### Cited Findings
**A. Anti-AI editing: avoid-ai-writing vs mark-of-cain vs tender-response-resource**
- avoid-ai-writing's body says to read `references/patterns.md` "in full" before any audit or rewrite, "for quick passes as well as full audits" (local: avoid-ai-writing/SKILL.md, reference-loading block). mark-of-cain vendors the same upstream catalogue as `references/upstream-patterns.md` at 165 KB, which is about 41k tokens (local). If the installed patterns.md is the same size, one avoid-ai-writing pass costs about 8k (SKILL.md) plus about 41k (patterns), roughly 49k tokens.
- Version drift: avoid-ai-writing's frontmatter is version 3.37.0, while mark-of-cain's vendored catalogue comment says v3.41.0 (local). Two copies of one catalogue at different versions.
- avoid-ai-writing is named "as standard" over drafts by bid-kickoff, bid-completion-check, bid-marketing-visuals, inspector-grilling, site-logistics-plan and tender-prompt-maker (local). But tender-response-resource says its bid voice "overrides plain-style or anti-AI-writing guidance from other skills" and requires vocabulary and capitalised terms that a generic AI-isms pass would flag (local: tender-response-resource "The voice"). So bid answers get contradictory instructions, plus a pass that may cost about 49k tokens.
- mark-of-cain has its own deterministic `scan.py`. avoid-ai-writing refers to `scripts/check-style.js` and `normalize-quotes.js`, which are not present (local).
- Best-practice basis: prefer scripts for deterministic checks ([Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)). Load mutually exclusive content separately ([Engineering blog](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)). Level-2 content should stay under 5k tokens ([Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)).

**B. Bid narrative and kickoff: bid-kickoff vs body-of-abel (bid form) vs tender-prompt-maker vs tender-policy-context**
- bid-kickoff's grill has nine branches, including "Win themes" and "Evidence" (local). body-of-abel's bid form runs its own grill on the buyer outcome, weightings, strengths and evidence, plus a pre-drafting workflow. It reads `forms/bid.md` (10 KB) and `bid-story-library.md` (24 KB) plus tender-response-resource files (local). That is about 2.1k + 1.9k (story-shapes) + 2.5k + 6.1k, roughly 12.6k tokens before any library file.
- Trigger collisions: body-of-abel's description includes "what are our win themes", "golden thread" and "executive summaries for UK tenders". tender-policy-context's description includes "golden thread", "understanding the client's needs" and "starts quality answers for a new tender". tender-response-resource triggers on drafting any quality answer. bid-kickoff triggers on "starting a new tender" (local descriptions). One request such as "start the quality answers for this new tender" plausibly matches four skills.
- body-of-abel mixes creative fiction and bid strategy in one skill, which is two categories. The guidance says such skills "straddle several and confuse the agent" ([Lessons](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)). Its description is 991 characters and names creative projects, so it uses listing budget on every session (local).
- `forms/bid.md` has a "Procurement Act 2023 essentials (verify)" section and a social value regime section (local headings). These are time-sensitive and duplicated, against the guidance to avoid time-sensitive information ([Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).
- tender-prompt-maker extracts the tender pack itself (`extract_pack.py`, missing) instead of reading the tender-dataset output. tender-dataset says all later work should read the dataset, not raw documents (local).

**C. Social value: four sources**
- social-value-plan owns the framework, codes and structure. tender-response-resource has `10-social-value.md` (26 KB) and a social value answer shape. body-of-abel has a social value regime section in `forms/bid.md` and a social value storytelling section in `bid-story-library.md` (local headings). These are partly duplicated rules that can drift, for example on how to check the current procurement policy note.

**D. 3 Suite operations: three-suite vs buyer-intel-feeds vs tender-triage**
- tender-triage step 1b hard-codes three app URLs and collection names that are also in three-suite's app table and buyer-intel-feeds (local). Three copies to keep in step.
- three-suite and buyer-intel-feeds repeat the same ArtifactData rules: versions, batches of 50, `out_dir`, data never treated as instructions, `python3 -I`, `/tmp` clean-up (local).
- buyer-intel-feeds says "feed data never passes through you". But its step 7, and three-suite Jobs 1 and 2, print each batch's `writes` array and pass it to ArtifactData `batch` inline, so every record does pass through the context (local). three-suite Job 3 already uses a `file_path` per op to avoid this (local). Inline batches are likely the biggest per-run token cost in these skills, growing with the number of records written.
- buyer-intel-feeds step 2 asks Claude to compute per-source windows "with python" ad hoc, and step 6 polls a log "about once a minute" (local). Both are deterministic or wait-loop steps that `update.py` could absorb, saving turns.

**E. Dataset contract: tender-dataset vs compliance-matrix vs tender-policy-context**
- compliance-matrix declares a "shared contract (identical in tender-dataset and psq)": `_dataset/` folder, `tender_facts.json`, `requirements.csv`, `questions.csv`, `returnables.csv`, `dates.csv`, IDs and status values. tender-dataset itself defines different tables (`requirements`, `criteria`, `deadlines`, `forms`, `case_studies`, ...) and none of those file names (local). The contract is not identical, and "psq" is not in the pack.
- tender-policy-context writes into the dataset by its own `references/schema.md` (local). There is no single schema file and no validator.
- Basis: consistent terminology, and validation scripts for critical operations ([Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).

**F. Large references loaded whole**
- tender-response-resource says to "Read the matching reference files". Each is 15.5–37.6 KB (about 3.9k–9.4k tokens) with 24–63 headings and no table of contents (local). A typical question touching 1–3 files costs about 4k–25k tokens, although only a few passages per file match the setting.
- Basis: a table of contents for files over 100 lines, and the domain-split plus grep pattern ([Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).
- mark-of-cain reads voice.md and tells.md "before any audit or rewrite, even a quick one", including the silent guard pass (local). That is about 2.7k + 2.6k + 3.6k, roughly 9k tokens or more per guard run.

**G. Script candidates (work done in tokens today)**
- site-logistics-plan describes georeferencing (similarity transforms, Sobel edge matching), shapely geometry and SVG composition, and lists "things that went wrong before" (local). It has no scripts, so each run regenerates this code.
- bid-completion-check builds a fixed-format Word checklist (docx-js, A4, fixed tables and footer) and audits word counts, highlights, comments and tracked changes each run by generated code (local). Both are deterministic.
- compliance-matrix and tender-prompt-maker already depend on scripts, but the scripts are missing (local).
- tender-triage's buyer lookup (name normalisation over shard files) could be a script that prints only counts and medians. This would also keep confidential intel out of context (local).
- Basis: "Prefer scripts for deterministic operations"; scripts "Save tokens" ([Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)). "deciding what to do next rather than reconstructing boilerplate" ([Lessons](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)).

**H. Wrapper skills restating other skills**
- bid-kickoff, inspector-grilling and bid-marketing-visuals restate grill-me's question rules (one at a time, 2–4 options, AskUserQuestion) and cunning-plan's plan format and closing line (local). The duplication is small (about 150–300 tokens each), but it creates drift. Composing by name is the documented pattern ([Lessons](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)).

**I. Stale or fragile items**
- Missing bundled files in avoid-ai-writing (5 paths), compliance-matrix (2) and tender-prompt-maker (4) (local).
- body-of-abel links to `references/voice.md`, which lives in mark-of-cain. This is a cross-skill relative path that only resolves if both skills sit side by side (local). Best practice keeps references one level deep within the skill ([Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).
- "psq" is referenced by compliance-matrix and tender-prompt-maker but is not in the pack (local).
- tender-response-resource has dated wording ("Passages added in December 2026…") (local), which will go stale.
- avoid-ai-writing's frontmatter carries `version`, `license` and `compatibility` keys meant for other agent tools (local). They are harmless but add nothing for Claude.
- Descriptions name the user and the firm in about 12 skills (local). That is fine for personal use, but the person's name adds no trigger value.

**J. Descriptions likely to mis-trigger or under-trigger**
- Too long: body-of-abel 991, tender-response-resource 959, mark-of-cain 785, tender-prompt-maker 780, tender-policy-context 703, bid-visuals 676, three-suite 675, submission-harvest 632, buyer-intel-feeds 608 (local). Together these come to 6,809 characters, about 67% of the pack's listing text.
- Too thin to trigger reliably: bid-completion-check, tender-dataset and site-logistics-plan have no "Use when…" clause or user trigger phrases (local). The guidance asks for both what and when ([Best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).
- Overly broad: tender-policy-context fires when Louis "starts quality answers for a new tender, even if he never says 'policy'" (local). This collides with tender-response-resource and bid-kickoff.

### Inferences
- The anti-AI cluster is both the largest token cost and a quality conflict for bid text. Resolving it gives the biggest combined gain.
- Most of the pack's remaining token cost is in-flight (reading references, generating code, inline batch payloads) rather than SKILL.md size. Scripts and indexes will save more than trimming prose.

### Gaps
- The token costs are estimates from byte counts. None are measured, because no evals exist. skill-creator's benchmark mode would measure them ([Improving skill-creator](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills)).
- The real size of avoid-ai-writing's installed `references/patterns.md` is unknown. The 41k-token figure assumes it matches the vendored upstream copy.
- I did not open the scripts' internals (update.py, render.py and others) beyond their sizes, so script quality and error handling were not audited.

## Q4. Ranked recommendations per skill, with savings or gains

### Takeaway
In order of payoff: (1) replace the full avoid-ai-writing pass on bid and creative text with script-first checks and a single catalogue copy; (2) index the tender-response-resource library so only matching passages are read; (3) shorten the long descriptions and repair the overlaps so the bid skills regain listing space and stop colliding; (4) restore the missing scripts and templates; (5) script the deterministic workflows; (6) add 2–3 evals and a trigger set per high-use skill.

### Cited Findings
Ranked list. Savings are estimates from byte counts at about 4 characters per token. Each item cites its best-practice basis.

1. **avoid-ai-writing: split, script, de-duplicate** (largest saving).
   - Change: make the catalogue conditional. Read only the P0/P1 tier section by default and the full patterns.md only in detect or audit mode. Move the editing contract to a reference file, leaving a short summary at the top. Restore `check-style.js` and `normalize-quotes.js`, or port mark-of-cain's `scan.py` approach so mechanical tells are found by code.
   - Keep one catalogue copy. mark-of-cain should point to avoid-ai-writing's copy, or the reverse, and the two versions (3.37 and 3.41) need reconciling.
   - Saving: about 49k down to about 3–8k tokens per pass (about 85–90%). It is called by 6 skills, so the saving repeats. SKILL.md drops to about 2–3k tokens, under the 5k guide and safe through compaction's 5k re-attach ([Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview); [Claude Code skills](https://code.claude.com/docs/en/skills); [Best practices: scripts](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).
   - Reliability: in the six bid skills, replace "run avoid-ai-writing" with "run tender-response-resource's tidy check". This is a small lint script for the house tidying rules (dashes, listed intensifiers, "ensure", trailing fragments), so bid text no longer gets two conflicting rule sets.
   - Mark-of-Cain already owns creative text. Narrow avoid-ai-writing's description to non-fiction and non-bid prose, so the three editors have clear ownership.

2. **tender-response-resource: index and grep instead of whole-file reads.**
   - Change: add a table of contents to each category file (all are over 100 lines). Add `references/index.csv` (passage id, category, sub-topic, setting, source type, tense, word count) and `scripts/find_passages.py --topic --setting --source-type`, which prints only the matching passages.
   - Saving: about 4k–25k down to about 2k–5k tokens per question (about 60–80%) ([Best practices: domain organisation, grep, TOC](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).
   - Trim the description from 959 to about 350 characters, keeping the topic keywords and the "not for" clause (−600 characters of listing).
   - Add the tidy-check script from item 1. Remove the dated "December 2026" wording.
   - Update submission-harvest's step 5 to regenerate the index (`build_index.py`) so the library and the index stay in sync.

3. **Descriptions across the pack: trim, lead with the use case, add "when" where missing.**
   - Change: cap at about 300–400 characters each, using `when_to_use` only if needed. Drop personal and project names and example lists that do not aid matching. Add trigger phrases to bid-completion-check ("what's outstanding", "mid-bid check", "submission check"), tender-dataset and site-logistics-plan.
   - Saving: the 9 long descriptions go from 6,809 to about 3,150 characters (about −3.6k characters, roughly 0.9k tokens per session).
   - Reliability: this frees listing budget so name-only skills (tender-triage, bid-kickoff, three-suite and others) get their descriptions back. Consider `skillOverrides: "name-only"` for rarely used plugin skills ([Claude Code skills: descriptions cut short](https://code.claude.com/docs/en/skills); [Best practices: descriptions](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).

4. **body-of-abel: split out the bid form.**
   - Change: move `forms/bid.md` and `bid-story-library.md` to a bid skill. Either fold them into bid-kickoff as "Phase 1b: themes and golden thread", with the story library as a conditional reference, or create a separate `bid-narrative` skill. body-of-abel becomes creative-only, and its description drops the bid triggers.
   - Remove the Procurement Act and social value sections from `forms/bid.md`. Point to tender-policy-context and social-value-plan instead.
   - Replace the cross-skill `references/voice.md` link with "use mark-of-cain's voice file via that skill", or copy a short excerpt.
   - Saving: description 991 → about 350 characters. Creative runs no longer carry bid triggers. Bid runs load one owner's references (about 8–9k tokens) instead of two grills.
   - Reliability: removes the four-way "win themes / golden thread" collision ([Lessons: one category per skill](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/); [Engineering blog: separate mutually exclusive contexts](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)).

5. **bid-kickoff as the single bid entry point; thin the wrappers.**
   - Change: bid-kickoff orchestrates, by name, tender-triage (if not screened), then tender-dataset, then tender-policy-context, then grill and themes, then a cunning-plan plan. Keep only its domain-specific branch list and drop the restated grill-me and cunning-plan mechanics. Do the same in inspector-grilling and bid-marketing-visuals.
   - Narrow tender-policy-context's description to policy, strategy and local-plan research. Remove "starts quality answers for a new tender".
   - Saving: about 150–300 tokens per wrapper. The main gain is fewer misroutes and no drift between copies ([Lessons: compose skills by name](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)).

6. **compliance-matrix and tender-prompt-maker: restore the missing files.**
   - Change: re-bundle `assets/…Template.xlsx` and `scripts/fill_matrix.py`, and the 3 references plus `extract_pack.py`. Until restored, both skills fail at step 1 or step 3.
   - tender-prompt-maker: when a tender dataset exists, read it instead of re-extracting the pack. Remove or replace the "psq" references.
   - Reliability: high, because the skills are currently non-functional as packaged. Saving: re-extraction of a pack is avoided when a dataset exists (pack-size dependent, roughly 10–15k tokens per 20-page PDF by cunning-plan's own rule of thumb) ([Best practices: scripts, avoid assuming tools](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).

7. **tender-dataset: own one schema and validator.**
   - Change: add `references/schema.md` as the single dataset contract (file names, IDs, status values), merging compliance-matrix's "shared contract" and tender-policy-context's tables. Add `scripts/validate_dataset.py`. Consumers link to the skill by name and run the validator.
   - Reliability: removes the current mismatch, where compliance-matrix expects files tender-dataset never writes ([Best practices: consistent terminology; validation loops; plan-validate-execute](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).

8. **three-suite + buyer-intel-feeds: merge, de-duplicate rules, keep payloads out of context.**
   - Change: make buyer-intel-feeds "Job 5: Ledg3r update" inside three-suite, with its procedure in `references/ledg3r-update.md`, loaded only for that job. Keep the shared ArtifactData rules once. Hold app URLs in one `references/apps.md` (or `config.json`) that tender-triage reads too.
   - Switch every batch write to per-op `file_path` (as Job 3 already does) so records never pass through the context.
   - Move the inbox-window calculation and the log-polling loop into `update.py` (for example `--inbox-dir` and a foreground `--wait` with progress lines).
   - Saving: one fewer listing entry (−608 characters). Write payloads leave the context, which is likely the largest per-run cost and scales with records. That is an estimate; measure it with a benchmark. There are also fewer polling turns.
   - Reliability: matches the stated "feed data never passes through you" rule ([Best practices: scripts, intermediate files](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices); [Lessons: config.json for setup](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/)).

9. **tender-triage: script the buyer lookup.**
   - Change: add `scripts/buyer_lookup.py`, which normalises buyer names and prints award count, median and largest value and the top winners only. Read the app URLs from the shared apps file (item 8).
   - Saving: the shard files are not read into context. Confidential intel stays in files ([Best practices: run, not read](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).

10. **site-logistics-plan: bundle the code it keeps regenerating.**
    - Change: add `scripts/georef.py` (similarity fit, edge matching, overlay check, saving the transform constants), `scripts/geometry.py` (shapely yard and crane radii) and `scripts/compose.py` (layer order, halo labels, key and times panel, PNG/PDF and grey proof). Reuse bid-visuals' brand tokens and rasterise path. The "went wrong before" list becomes script checks.
    - Saving: likely tens of thousands of tokens and several turns per figure, because code is no longer regenerated. This is not measured. Consistency improves ([Best practices: utility scripts; "Solve, don't defer"](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices); [agentskills.io: bundle repeated work](https://agentskills.io/skill-creation/evaluating-skills)).

11. **bid-completion-check: script the audit and the Word output.**
    - Change: add `scripts/audit_folder.py` (word and page counts, highlight colours, comments and tracked changes, placeholders, as JSON) and `scripts/build_checklist.js`, which takes items JSON and produces the fixed-format docx. Claude then only judges status and owners.
    - Saving: avoids regenerating the docx code each run (about 2–5k tokens of code plus fix-up turns). Gives a consistent layout ([Best practices: low-freedom scripts for fragile, consistent output](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).

12. **mark-of-cain: make the guard pass light.**
    - Change: in guard mode, run `scan.py` and read only tells.md P0/P1. Read voice.md only for the check, voice and clean modes.
    - Saving: about 9k down to about 4k tokens per guard run. Guard runs on every creative draft, so this adds up ([Best practices: conditional details](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).

13. **tender-policy-context: move rare paths to references.**
    - Change: move "Reusing a profile", the step 7 flag list and the step 8 output details into `references/` (they are needed only at the end or on reruns). Add a `scripts/build_policy_sheets.py` that writes the xlsx sheets from JSON per the schema.
    - Saving: SKILL.md about 3.3k → about 1.8k tokens, and less xlsx code generation ([Engineering blog: rarely used content separate](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)).

14. **social-value-plan: become the single owner of social value rules.**
    - Change: tender-response-resource's social value answer shape and body-of-abel and bid narrative point to it by name. Remove the duplicated regime sections elsewhere.
    - Reliability: one place to update when the procurement policy note changes ([Best practices: avoid time-sensitive info and duplication](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)).

15. **Add evals (all high-use skills, in priority order: tender-response-resource, tender-triage, bid-kickoff, avoid-ai-writing/mark-of-cain, compliance-matrix, three-suite).**
    - Change: add `evals/evals.json` with 2–3 anonymised synthetic prompts each, with assertions. Examples: "word count within limit", "no dash punctuation", "gaps list present", "no invented client facts", "VERIFY OK printed".
    - Add a 16–20 query trigger set covering near-miss pairs: triage vs kickoff, policy-context vs response-resource, mark-of-cain vs avoid-ai-writing, three-suite vs buyer-intel-feeds.
    - Run skill-creator's benchmark to measure the token savings estimated above and to check whether any skill is now redundant against baseline.
    - Gain: the savings above become measured, not estimated, and description tuning has evidence. Anthropic reports improved triggering on 5 of 6 skills after optimisation ([agentskills.io: evals](https://agentskills.io/skill-creation/evaluating-skills); [skill-creator](https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md); [Improving skill-creator](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills)).
    - Confidentiality: eval fixtures must be synthetic or anonymised, never real bid passages.

16. **Minor hygiene.**
    - Remove non-Claude frontmatter keys from avoid-ai-writing (`compatibility`).
    - Put the most important rules in the first 5k tokens of every SKILL.md (compaction keeps only that).
    - Consider `disable-model-invocation: true` for manual-only operational jobs if they mis-trigger, and use scheduled tasks for routine runs ([Claude Code skills](https://code.claude.com/docs/en/skills)).
    - Low priority: grill-me, cunning-plan, marketing-claims-review, social-value-plan, deep-research and submission-harvest are already lean or well-structured. Only description trims apply. submission-harvest also needs the index regeneration noted in item 2.

### Inferences
- Rough combined effect on a typical bid answer session (kickoff, policy, answer drafting, tidy pass): about 70–100k tokens today (avoid-ai-writing about 49k, library files about 10–25k, body-of-abel bid refs about 13k, policy about 7k). After items 1–5 and 13, about 25–35k. That is roughly a 60–70% reduction, but it is an estimate to confirm with item 15's benchmark.
- Reliability gains come mainly from removing the conflicting anti-AI instruction on bid text, restoring the missing scripts and templates, unifying the dataset schema, and getting descriptions back into the listing.

### Gaps
- None of the savings is measured. The per-session estimate assumes the installed avoid-ai-writing patterns file is the same size as the vendored upstream copy.
- I could not verify whether the installed (synced) versions include the files missing from this snapshot. Check before acting on item 6 and the script-restore part of item 1.
- The effect of the claude.ai listing budget on these skills was inferred from one session's listing and the Claude Code docs. claude.ai's own budget mechanism is undocumented in the sources found.
