---
name: "evidence-expiry"
description: "Keep the answer library and evidence bank fresh: owner, last-reviewed and expiry dates on every passage, CV, case study, certificate, policy and insurance (ISO, CHAS, Constructionline, PI, PL, EL); a monthly sweep; duplicate and outdated content detection; and a warning before psq or drafting uses anything expired. Use monthly, before a bid starts, or when asked 'what's expiring?' or 'clean up the library'."
---

# Library health and evidence expiry

The most common complaint about answer libraries is stale and duplicated content. Freshness is cheap to track and expensive to get wrong in a bid.

## The register
Add these fields to every item in the client dataset (`evidence.csv`, `staff.csv`, `accreditations.csv`, `policies.csv`) and to each passage in tender-response-resource's library:

`owner, last_verified, review_by, expires (certificates, insurance, policies), status (current / due / expired / retired)`

Default review periods (change per client): case studies and outcomes 3 years from completion; CVs 12 months; policies at their stated review date or 12 months; passages 12 months; certificates and insurance at their expiry date.

## Monthly sweep
1. Plan it with cunning-plan before any bulk edit (light plan).
2. List items **expired**, **expiring within 60 days**, and **review overdue**, grouped by owner.
3. Certificates and insurance (ISO 9001/14001/45001, CHAS, Constructionline, SafeContractor, Cyber Essentials, PI, PL, EL cover levels): show expiry date and the renewal owner. Under-cover against a typical tender requirement (e.g. PI level) is flagged.
4. **Duplicates and drift**: passages that say nearly the same thing (keep the best, retire the rest, record which replaced which); passages whose facts contradict the dataset (headcount, turnover, accreditation names).
5. Output: one table per owner (Item / Type / Status / Date / Action), plus a two-line summary. Optionally a calendar reminder per renewal.

## Warnings in use
- psq and drafting skills check status before using an item. **Expired** certificates or insurance are never used as current; the answer says "renewal in progress, expected <date>" only if the client confirms it.
- **Due** items are used with an `[CONFIRM: still current?]` marker; confidence-grade counts them as stale.

## Rules
- Retire, don't delete: past bids may cite an item.
- The owner, not Claude, confirms an item is still true.
