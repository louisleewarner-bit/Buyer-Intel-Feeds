---
name: "grill-me"
description: "User-typed wrapper: /grill-me interviews the user relentlessly about a plan, bid or design using the grilling skill, and writes decisions.md. Only runs when the user types /grill-me."
disable-model-invocation: true
---

# /grill-me

Run the **grilling** skill on whatever the user has shared or named, and follow it exactly: read first, ask "why" first if the purpose is missing, one outcome-changing question at a time with AskUserQuestion, playback every few rounds, end by writing `decisions.md`.

## Modes

- **Default**: a single sitting. Writes `decisions.md`.
- **Decision-log mode**: say "/grill-me log", or it switches on by itself for multi-session bids and tool builds. Also keeps `glossary.md` and numbered decisions.

## Why this is a wrapper

Only the user can start this one (`disable-model-invocation: true`). Skills such as bid-kickoff and inspector-grilling call **grilling** underneath, so the two never both fire on the word "grill".

## Credit

Based on the grill-me skill by RobMitt (https://github.com/RobMitt/grill-me-skill) and the grilling pattern in Matt Pocock's skills; rules adapted, not copied.
