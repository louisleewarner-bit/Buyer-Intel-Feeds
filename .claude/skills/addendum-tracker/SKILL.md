---
name: "addendum-tracker"
description: "Track addenda, clarification answers and buyer notices for a live tender: compare new documents and emails with the intake inventory, log each change, and update the Clarifications sheet and affected requirements, questions and dates. Use when a buyer issues a clarification log or addendum, when the user re-downloads the pack, or asks 'what's changed?'."
---

# Addendum and clarification tracker

Late changes lose bids: a moved deadline, a new form, a changed word limit. This keeps one log per tender and pushes each change to where it matters.

## Sources
1. **Re-downloaded pack**: run tender-pack-intake again into the same bid folder; its new / changed / removed list is the first source.
2. **Buyer messages**: portal messages and emails, pasted in or read through a mailbox connector. If a local Outlook MCP is used to save attachments (e.g. Softeria ms-365-mcp-server, piloted with IT), it runs read-only, with a mail-only tool allowlist and the company's own Entra app, and cunning-plan approves each mailbox read.
3. **Clarification logs** published by the buyer (often a spreadsheet of all bidders' questions and answers).

## Workflow
1. For each new item, record a row in `clarifications.csv` in the bid folder (and in the compliance matrix's Clarifications sheet):
   `ref, date_received, source, type (addendum / clarification answer / notice), summary, quote, affects (requirement / question / date / form / price / limit), affected_ids, action, owner, status`
2. **Quote** the buyer's exact words. Summaries lose detail.
3. **Find the impact** in the tender dataset: which requirement IDs, question refs, dates or returnables change. Update `dates.csv` and the compliance matrix rows, and mark the old values superseded (don't delete them).
4. **Flag urgent ones** first: deadline changes, new or changed forms, changed word or page limits, new pass/fail items, changed evaluation weightings, and any new AI rule (send that to ai-rules-gate).
5. **Our own questions**: log the clarification questions we sent, with date and wording, and match answers when they arrive. Check the clarification deadline in `dates.csv` and warn three working days before it.
6. Summarise in chat: what changed, what it affects, who must act, by when.

## Rules
- The buyer's latest written word wins; note which document supersedes which.
- Never read a mailbox without an approved plan; never forward bid documents outside the team.
- Clarification answers published to all bidders may reveal rivals' concerns; note them for competitor-brief.
