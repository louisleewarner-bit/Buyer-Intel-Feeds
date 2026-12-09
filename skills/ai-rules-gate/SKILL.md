---
name: "ai-rules-gate"
description: "Find every AI rule in a tender (bans, declarations, disclosure questions, PPN 017 questions), set the bid's AI mode (allowed, declare, or AI-off), keep the AI-use register and SME sign-off log for every answer and generated graphic, and draft the AI disclosure or declaration answers from the register. Use at qualification (go/no-go), whenever drafting starts, and at submission; also when asked 'can we use AI on this bid?' or 'draft the AI declaration'."
---

# AI-rules gate, AI-use register and disclosure drafter

Buyers are starting to ask about AI. Under PPN 017, central government buyers may ask up to three optional, unscored questions about AI use; it does not ban AI. Some local authorities collect AI declarations (Wokingham since August 2025), and some ITTs ban AI-generated responses outright (the CRCS Framework 2027 ITT run by Haringey through the London Construction Programme did). PPN 017 also tells buyers they can test claims through site visits and presentations. **Verify the current PPN text on gov.uk before quoting it in a bid.**

This skill records what AI did on each answer and who checked it. That record is your quality control and your evidence for the declaration.

## 1. Gate (at qualification, before cunning-plan)
1. Read `_intake/ai-clauses.csv` from tender-pack-intake, or search the tender dataset and pack for: AI, artificial intelligence, generative, ChatGPT, Copilot, LLM, machine learning, automated, "own work", declaration, PPN 017.
2. Classify each hit and quote it with file and clause:
   - **Ban**: AI-generated content prohibited (any wording that bars generated text, images or translation).
   - **Declare**: a declaration form, disclosure question or PPN 017 question.
   - **Test**: presentation, interview or site visit used to verify claims.
   - **Silent**: nothing found (say "nothing found", never "allowed").
3. Set the **AI mode** for the bid and write it at the top of `decisions.md`:
   - **AI-off**: any ban. Drafting skills (readii-draft, Draft3r, Mark-of-Cain, tender-prompt-maker) and image generators must not draft or generate scored content. Allowed only if the ban's wording allows it, and only after the bid lead confirms: spelling and grammar checks, reading the pack, compliance tracking, and the sweeps. State the exact wording the decision rests on. If the wording is unclear, raise a clarification question to the buyer; don't guess.
   - **Declare**: AI may assist; every use is logged and the declaration is drafted from the log.
   - **Allowed (logged)**: silent tenders. Log anyway; buyers can still ask at presentation.
4. Feed go/no-go: an AI ban the team can't meet in the time available, or a presentation that tests claims the team can't defend, is a no-go factor. Add the AI mode as a row in the Met/Partial/Gap table.

## 2. AI-use register (during drafting)
One row per answer section **and** per generated or AI-edited graphic, in `ai-use-register.csv` in the bid folder (template: `templates/ai-use-register.csv`):

`answer_ref, tool, version_or_model, purpose, sources_given, output_used, human_checker, checked_on, sme_signoff, notes`

- **purpose**: research, outline, first draft, edit, translation, image, summary of pack.
- **sources_given**: the dataset IDs or documents the tool was given (no client data to tools the client hasn't approved).
- **output_used**: none / partly / mostly.
- **human_checker** and **checked_on** are mandatory before the answer leaves draft.
- **sme_signoff**: the named subject expert who confirmed the technical content is true for this bid (the SME sign-off log). Blank means not signed off.

Generated images count as AI use even when every word is human-written, so a generated image can breach an ITT ban on its own. Never generate "photos" of real sites, projects, staff or residents.

## 3. Disclosure and declaration drafting (at submission)
1. Read the buyer's exact question or form. Answer what is asked, no more.
2. Draft from the register only: tools used, for what, the human review process, and who signed off. Never claim "no AI was used" unless the register shows none for every answer and graphic.
3. For PPN 017-style questions, answer each separately, factually and briefly.
4. Run the draft through avoid-ai-writing, then give it to the bid lead to approve. The declaration is signed by the authorised person, not by Claude.
5. bid-completion-check confirms the declaration is present and matches the register.

## Rules
- A ban beats convenience. If in doubt, AI-off and a clarification question.
- The register is evidence. Keep it accurate even when it is unflattering.
- Store the register with the submission; it is your answer if the buyer asks later.
