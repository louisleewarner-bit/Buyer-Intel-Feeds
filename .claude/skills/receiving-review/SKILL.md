---
name: "receiving-review"
description: "Handle review comments properly, on code (after code-review or security-review) or on bid answers (after inspector-grilling, a colleague or the evaluator simulation): verify each point against reality, the ITT and scoring criteria before acting, push back with reasons where it's wrong, and change one thing at a time. Use whenever review feedback arrives and before rewriting."
---

# Receiving review

Adapted from Superpowers' receiving-code-review. Reviews are inputs to check, not orders.

## For each comment
1. **Restate** it in one line so it's clear what is claimed.
2. **Verify** against reality before agreeing:
   - Code: read the code, run the test or reproduce the issue.
   - Bids: check the ITT question, scoring descriptors, word limit, the dataset and `decisions.md`. Does the change earn marks, fix a compliance issue, or only change taste?
3. **Decide**: Accept / Accept with change / Push back / Needs owner's decision. Push back plainly with the evidence ("the descriptor asks for X, which P3 covers; adding Y would push us over the limit"). No performative agreement.
4. **Apply accepted changes one at a time**, re-checking after each (tests, word count, trace-check row). Don't batch rewrites that hide which change broke what.
5. **Conflicting reviewers**: the buyer's criteria win for bids; the spec and tests win for code. If neither settles it, it's a decision for the owner in one grilling round.

## Output
A table: Comment / Verdict / Evidence / Change made. Then the verification-gate line for the changes.
