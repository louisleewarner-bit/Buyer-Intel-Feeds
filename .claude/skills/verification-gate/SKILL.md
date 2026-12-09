---
name: "verification-gate"
description: "No claim of done, fixed, passing, complete or compliant until the proving check has been run fresh and its full output read; for bids, every number, accreditation and named person traces to the databank or the pack, or is marked open. The last step of every cunning-plan job. Use before saying work is finished, before submitting, before committing, or when asked 'is it done?'."
---

# Verification gate

Adapted from Superpowers' verification-before-completion, extended for bids.

## The rule
Do not write "done", "fixed", "passing", "complete", "ready to submit", "compliant" or anything equivalent until you have:
1. Named the check that proves it.
2. **Run it fresh, now**, after the last change (not an earlier run, not from memory).
3. Read its **full** output, not the summary line.
4. Quoted the evidence in the reply.

If the check fails or can't be run, say exactly that and stop claiming success.

## Code and tools
| Claim | Proving check |
|---|---|
| tests pass | the test command, full output, zero failures |
| bug fixed | a test or reproduction that failed before and passes now |
| MCP server works | MCP Inspector (0.14.1+, localhost) or a CLI call listing and calling the tool |
| app works | suite-check (Playwright plus axe) |
| builds | the build command with exit code 0 |

## Bids (swap "command" for "source")
| Claim | Proving check |
|---|---|
| every number is right | each number, percentage, date and value traces to a dataset ID, document and page, or is `[OPEN: evidence]` |
| accreditations current | each one matches `accreditations.csv` and is not expired (evidence-expiry) |
| named people are right | each name and role matches `staff.csv` and the team answer |
| all questions answered | trace-check shows no Gap |
| clean files | consistency-sweep shows no High findings |
| ready to submit | bid-completion-check shows no blocking items |

## Output
End the job with:
```
Verified: <check> run <time>, result <quoted line(s)>.
Not verified: <anything that couldn't be checked, and why>.
```
