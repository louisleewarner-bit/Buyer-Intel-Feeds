---
name: "bid-council"
description: "Optional decision council for open, high-stakes bid choices recorded in decisions.md (a borderline go/no-go, which lot, which partner, price position): five bid personas answer in parallel, review each other anonymously, and a chair decides with reasons. Never used for draft review. Use only when the user asks for 'the council' or cunning-plan approves it for a named decision."
---

# Bid council (decisions only)

A multi-persona council found no more flaws in drafts than a single review in the one study available, so this is for **decisions**, not draft review. It costs about 11 subagent runs: cunning-plan prices it as large and offers a single fresh-context review as the cheaper option.

## Inputs
- The decision, stated as a question with 2-4 options, from `decisions.md` (open items).
- The facts: tender dataset summary, competitor brief, capacity (bid-calendar), AI mode, client fit. The council never asks the user questions; if a fact is missing it says so.

## Personas
1. **Evaluator**: scores against the published criteria; what wins marks.
2. **Incumbent**: how the current holder will bid and where we are exposed.
3. **Buyer's commercial lead**: price, risk, contract terms, value for money.
4. **End user**: residents, staff or service users who live with the result.
5. **Social value officer**: local benefit, measurability, policy fit.

## Run (Claude Code, parallel subagents)
1. **Answer** (5 runs, parallel): each persona gets the same brief and returns: recommended option, top three reasons, the biggest risk, confidence (low/medium/high). 200 words max.
2. **Review** (5 runs, parallel): each persona sees the other four answers, **anonymised and shuffled** (A-D), and ranks them with one line each on what's strongest and what's wrong.
3. **Chair** (1 run): reads everything, decides, and writes: the decision, the reasons, the dissent worth keeping, the conditions that would change the decision.

In the Claude app without subagents, run the personas in sequence in fresh chats or offer the single-pass alternative.

## Output
Append to `decisions.md` as a numbered decision with "Source: council, <date>" and the dissent. Two-line summary in chat. The bid lead can overrule; record it if they do.

## Rules
- Personas are generic roles; never impersonate a real named person.
- No invented facts; missing facts are named.
