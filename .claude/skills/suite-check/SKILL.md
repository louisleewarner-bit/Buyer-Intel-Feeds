---
name: "suite-check"
description: "Automated pre-publish check for each 3 Suite app and other single-file HTML apps: one Playwright smoke script per app plus an axe-core accessibility scan on every change, run in Claude Code and GitHub Actions. Use before republishing an artifact or app, as the verification step in cunning-plan for app changes, or when asked to 'test the app' or 'run suite-check'."
---

# suite-check: Playwright plus axe

Complements artifact-emulator (behaviour inside the artifact runtime) and design:accessibility-review (human judgement). Automated axe scans find roughly half of WCAG issues, so a clean scan is not full accessibility.

## Setup (once per repo, via cunning-plan)
- Dev dependencies: `@playwright/test` and `@axe-core/playwright`. Pin versions. In cloud sessions use the pre-installed Chromium; don't reinstall browsers.
- Folder: `tests/suite-check/<app>.spec.ts`, one file per app.
- Prefer the Playwright CLI and test files over the Playwright MCP for coding agents (more token-efficient). The MCP is not a security boundary.

## Each app's script
```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('<app> loads and works', async ({ page }) => {
  const errors: string[] = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => m.type() === 'error' && errors.push(m.text()));
  await page.goto('file://' + process.cwd() + '/apps/<app>/index.html');
  await expect(page.getByRole('heading', { level: 1 })).toBeVisible();
  // 2-5 steps of the app's core path: fill a field, click, check the result
  expect(errors).toEqual([]);
});

test('<app> has no serious axe violations', async ({ page }) => {
  await page.goto('file://' + process.cwd() + '/apps/<app>/index.html');
  const r = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa']).analyze();
  expect(r.violations.filter(v => ['serious', 'critical'].includes(v.impact ?? ''))).toEqual([]);
});
```
Test **local copies** with test data, an isolated browser profile, and no access to real files or live connectors. Stub any network calls the app makes (e.g. the Buyer Intel Feeds connector) with `page.route`.

## Run
```bash
npx playwright test tests/suite-check --trace off
```
Read the full output. Report: passed / failed per app, each axe violation (rule, impact, element, help link). Failures block republishing until fixed or the user accepts them explicitly.

## GitHub Actions (later)
A workflow on pull requests that runs the same command. Keep it on trusted branches; no secrets needed for local-file tests.

## Rules
- Evidence before "done": paste the pass/fail lines (verification-gate).
- Never point the scripts at Delta, ProContract or any portal.
