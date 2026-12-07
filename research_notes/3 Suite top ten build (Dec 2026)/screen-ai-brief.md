# Added to the Fish3r wave 2 build (approved: "go with recs", option A)

Screen all with AI, on the Find tab, next to Screen all (see screenAllHTML / screenAllNew, screenLead, aiFill, aiFit, explain, explainPrompt, exKey in the page).

1. Button "Screen all with AI (n)": new notices visible in Find (same filter as findVisibleNew) PLUS already screened tenders missing AI fill, AI fit or Explain. Only shown when SAMPLE is available.
2. Confirm line before start: "N tenders, about M Claude calls, a few minutes. Uses your Claude usage." Cap 20 tenders per batch (say how many are left for next time).
3. Per tender, deadline order (soonest first, no deadline last): screenLead (quiet) -> AI fill on the quick model, run headless against that tender without touching the open Screen form state -> AI fit sending only clients the rules do not rule out -> Explain for each client whose verdict is Go or Review. Skip any step already done for unchanged inputs.
4. Save Explain read-outs with the tender (additive field, e.g. tender.explains[clientId] = {at, text, truncated, inputsHash}) so they survive reload; client card shows saved read-out with date and Refresh; mark "Written before the tender details changed" when the inputs hash differs. Manual Explain also saves.
5. Progress list per tender with step states; Stop; Resume after reload (queue saved in localStorage per viewer, try/catch). Rate limited: wait and retry once, then mark the step "redo later". Hide AI states (HIDE_AI codes) stop the batch.
6. End summary table: tender, each client verdict and score, AI fit disagreeing with rules flagged, deadlines within 7 days flagged, "notice only, no pack read" flagged. Links to open each tender.
7. Privacy: one client's card only in calls about that client; fit call only gets clients not ruled out.
8. Bid/no-bid note (wave 2 feature 1) is derived from the saved Explain read-out (verdict + reasons + next steps) with no separate Claude call; the "Write bid/no-bid note" button runs Explain for that client if none is saved. Keep the unsupported-figure check on it.
9. UI text plain British English, no em dashes. All model text via esc/mdLite. Tests with made-up data: batch order, cap, skip done steps, resume, stop, rate limit, saved read-out after reload, stale marker, two clients kept apart, no console errors.
