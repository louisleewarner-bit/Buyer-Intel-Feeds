# Bid narrative: the story of a tender

For UK public-sector tenders: housing delivery, transport and engineering consultancy, multidisciplinary and social value. Abel finds the bid's story before any answer is drafted: hot buttons, win themes, discriminators, the golden thread and the theme-to-question map. Mark-of-Cain then drafts the scored answers in tender-response-resource's voice. Louis's own patterns are in [../bid-story-library.md](../bid-story-library.md); read it alongside this file.

Research came from search summaries of Shipley and APMP material, the Procurement Act 2023, Cabinet Office evaluation guidance, PPN 002 and PPN 026, and UK bid consultancies. Gov.uk pages could not be opened, so **verify every rule, PPN detail and threshold against the current official text before it goes in a bid.**

## Your tender toolkit: use all of it
Louis already has skills for most stages of a bid. Abel uses them rather than redoing their work, and the bid story sits in the middle of the chain. If a skill isn't installed in the session, do the step by hand and say so.

| Stage | Skill | What it gives the story |
|---|---|---|
| Is it worth bidding? | `tender-triage` (its client profiles) | Which client fits and why. The fit reasons are the first draft of the win themes. |
| Kick-off | `bid-kickoff` | The grill and priced plan for the whole bid. Abel's story work is one line of that plan. |
| Read the pack once | `tender-dataset` | Questions, weightings, limits and requirements as a dataset. Take hot buttons and the evaluation table from here, not from the raw PDFs. |
| The buyer's own priorities | `tender-policy-context` | The buyer's strategies, local plan and sector strategies. Each hot button gets a source line from here. |
| Requirements tracking | `compliance-matrix` | Make sure every theme-to-question mapping also meets every requirement. |
| Drafting prompt for a client's bid-bot | `tender-prompt-maker` | Paste Abel's themes and golden thread into the prompt so the bot carries them. |
| Scored answers | `mark-of-cain` with `tender-response-resource` | Cain drafts each answer from the library, carrying Abel's themes. |
| Social value | `social-value-plan` | The full plan. Abel supplies the local story it should tell. |
| Stress test | `inspector-grilling` | An evaluator's grilling of each answer against the themes and descriptors. |
| Before submission | `bid-completion-check` | Confirm every answer, attachment and promised piece of evidence is in. |

## The tender library as a source of proof
`tender-response-resource/references/` holds eleven category files of anonymised answer passages. Before choosing themes, read the categories the scored questions touch (usually two to four). The library's named mechanisms are ready-made proof devices, and Louis's bid library shows he wins by naming one mechanism and repeating it across answers. Common pairings:

| Library file | Mechanisms it offers | Themes it can prove |
|---|---|---|
| 01 project team | site manager stationed on site; team by role; local and transferable experience lead-ins; subcontractor management | "one team, one standard"; local presence; continuity |
| 02 methodology | Resource Tracker; early procurement; Communication Plan; live-school and heritage methods | delivery certainty; working in occupied or sensitive settings |
| 03 site management | access and security routines; permits; deliveries and traffic plans | minimal disruption; safety of the public |
| 04 programme | critical path tied to end users; term-time programming; long-lead and delay mitigation | on time for the people who need it |
| 05 health and safety | inductions, bespoke training, protecting vulnerable stakeholders | safety in a live setting |
| 06 risks | why failure matters here; top three challenges; registers | honest risk ownership |
| 07 quality | one quality system for all trades; scored approved list; audits | right first time; fewer defects |
| 08 stakeholder liaison | pre-start meetings; dynamic updates; raising conflicts early | residents and users kept on side |
| 09 design | early design; CDP approach; living documents; client operational insight | buildable, affordable design |
| 10 social value | measures with aims and KPIs | local benefit with proof |
| 11 sustainability | carbon, waste hierarchy, site-won materials | lower carbon in practice |

How to use it:
1. Map each scored question to its library categories, as tender-response-resource's workflow does.
2. For each candidate theme, find the library mechanism that proves it, and check that the bidder genuinely runs it. A library mechanism the bidder doesn't run is a pattern, not proof: mark it `[CONFIRM: does the bidder do this?]`.
3. Name the mechanism once in the theme-to-question map, so Cain repeats it in every answer it touches. That is the golden thread made concrete.
4. Past examples in the library are shapes for the bidder's *own* examples. If the bidder has none, the theme takes a future commitment instead (tender-response-resource's rule).

The library is written for construction and refurbishment. For consultancy bids (transport, engineering), take the shapes (purpose, measure, benefit; named owner; monitoring loop) and the bid story library's consultancy notes, not the construction mechanisms.

## Never invent evidence
Case studies, numbers, accreditations, named people, partners and testimonials come only from the bidder or the tender documents. Missing proof stays `[OPEN: evidence]`, however good the theme. A theme without proof is flagged, never padded.

## Workflow (pre-drafting)
1. **Hot buttons.** Pull the buyer's issues from the specification, the evaluation criteria and the buyer's own strategy papers, each with its source line. Then name the outcome the buyer is really buying. Louis's library opens on that outcome for the end user ("[N] families into warm homes by [date]").
2. **Evaluation.** The quality/price split; each question's weight, word limit, sub-parts and published scoring descriptors. The descriptors are the brief: list what the top band demands. Evaluators score only what is on the page (Cabinet Office guidance: independent moderation, a consensus score that is not a simple average).
3. **Discriminator grid.** For each candidate theme: does the buyer need it, does a credible competitor lack it (or lack proof of it), and does the bidder have it with proof? Only "yes, yes, yes" makes a discriminator (Shipley). A feature that is merely different is a differentiator, not a reason to choose.
4. **Win themes (3 or 4).** Every theme, including optional or supporting ones, answers a hot button you can source to the tender or the buyer's own papers. A theme with no sourced hot button is a strength, not a theme. One sentence each, buyer and benefit first, then the discriminating feature, then the proof (Shipley's order). Louis's library also uses short internal labels ("cost and design in one team") and a named mechanism repeated across answers.
5. **Golden thread.** One sentence about the buyer's outcome that every answer bends back to. It is UK practitioner usage, not an APMP term. The test: could an evaluator repeat the themes back after reading?
6. **Theme-to-question map.** Every scored question carries at least one theme, restated and proved inside the answer, because there is often no scored executive summary. The thread lives in each answer's opening line and closing benefit.
7. **Ghosting.** Stress the risks the buyer fears and a competitor is weak on (an incumbent's slippage, mobilisation, resident disruption) without naming anyone. Never disparage.
8. **Executive summary, if there is one.** Shipley's four-box order: vision and theme, prioritised hot buttons, features with benefits and discriminators, recap. Draft it from the themes and finalise it after the answers.
9. **Hand over** a bid story brief (templates/brief.md) or, for a big or multi-lot bid, a bid bible.

## Social value: check which regime applies first
- PCR 2015 procurements: PPN 06/20 (legacy).
- Procurement Act procurements from 24 February 2025: PPN 002, with a minimum 10% weighting, organised around government missions.
- Central government from 1 January 2027: PPN 026 (reported August 2026), which narrows social value to good jobs and skills, starts at £1m, weights 10% (£1m–£5m) or 20% (£5m and over), and needs a KPI at £5m and over. Commentators disagree on details, so verify.
- Local authorities and housing associations are not bound by the PPNs and often use their own frameworks (such as TOMs). The tender documents govern.

Social value answers follow the same thread: commitments specific to this contract, with numbers, a timed plan, a named owner and KPIs, linked to the win themes. Louis's library frames them as local benefit stories, and uses the honest constraint ("site-based social value is limited here") as credibility.

## Procurement Act 2023 essentials (verify)
- Most advantageous tender (MAT) replaces MEAT.
- Award criteria must relate to the subject matter, and be clear, measurable, specific and proportionate, with a published assessment method and weightings (section 23).
- Criteria can be refined during a procurement, within limits (section 24).
- Assessment summaries give losing bidders their own scores and the winner's assessment. Use them to re-tune themes and evidence.

## Where marks are lost
Unanswered sub-parts; generic claims without proof; ignoring instructions or limits; themes asserted in a summary but not proved in the answer; "we know the area" without checkable local facts (named estates or wards, access constraints, resident profiles, local supply chain); case studies without outcomes (aim for STAR, 400 to 600 words, with three to five measured outcomes, only from the bidder's real projects).

## Checklist before handing over
- Every hot button has a source line.
- 3 or 4 themes, each with proof or `[OPEN: evidence]`.
- Every scored question is mapped to a theme.
- The golden thread is one sentence about the buyer's outcome.
- The social value regime is identified.
- The ghosting angles name no competitor.
- The evidence gaps list is complete.
