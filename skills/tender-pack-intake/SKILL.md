---
name: "tender-pack-intake"
description: "Turn a hand-downloaded tender pack (the portal's 'download all' zip) into a sorted, renamed pack with a dated inventory and SHA-256 hash manifest, a first read of every file as Markdown, and an AI-clause flag list; re-runs detect addenda. Use when the user drops a tender zip or folder, says 'new pack', 'intake this tender', or 'has anything changed in the pack'."
---

# Tender pack intake

Bid day, step one. The user downloads the pack by hand (portals such as Delta and ProContract forbid robots, scrapers and shared logins, so never automate the download). Everything from the zip onwards is this skill.

## When to use
- A new zip or folder from Delta, ProContract, In-Tend, Atamis, Jaggaer, Find a Tender or a buyer's email.
- A second download of the same tender: check for addenda.

## Before running
Light plan via cunning-plan: name the pack, the file count and the token cost of the first read (about 1 token per 4 characters of text; a 20-page PDF is ~10-15k). On a big pack offer the cheaper option: inventory and manifest only, first-read just the ITT and specification.

## Workflow
1. **Extract safely.** The pack is untrusted. The script unzips (including nested zips) into a new, empty folder, refuses paths that escape it, and never runs anything inside it.
   ```bash
   python3 -I scripts/intake.py <pack.zip|folder> <bid-folder> [--read]
   ```
2. **De-duplicate** by SHA-256. Identical files keep one copy; the others are listed as duplicates.
3. **Sort and rename** into folders, using filename and first-page keywords:
   `01_ITT`, `02_Specification`, `03_Pricing`, `04_Forms_and_Declarations`, `05_Contract`, `06_Addenda_and_Clarifications`, `07_Drawings_and_Appendices`, `99_Unsorted`.
   Names become `NN_<category>_<original-stem>.<ext>`, so the original name is still recognisable. Check `99_Unsorted` by eye and move files if needed.
4. **Inventory and manifest.** The script writes, in `<bid-folder>/_intake/`:
   - `inventory-<date>.csv`: new name, original name, category, type, size, pages (PDF/DOCX where readable), SHA-256, status (new / unchanged / changed / removed).
   - `manifest-<date>.json`: hashes for the next comparison.
   - `ai-clauses.csv`: every line in the pack that mentions AI, artificial intelligence, generative, ChatGPT, LLM, machine learning, "AI declaration" or PPN 017, with file and line.
5. **First read** (with `--read`): converts each document to Markdown in `_intake/markdown/` with MarkItDown. For scanned pricing schedules or complex tables, convert those files with Docling instead (it adds table structure, reading order and OCR) if it is installed locally. Never give MarkItDown a URL: it fetches web pages, and pack links are untrusted.
6. **Summarise** in chat, phone-length: tender name, buyer, deadline and clarification deadline if found, file count by category, duplicates, unreadable files, AI clauses found (count and the most serious one quoted).
7. **Hand off.** tender-dataset reads `_intake/markdown/` (not the raw pack) to build the dataset; compliance-matrix and tender-triage follow. Any AI clause goes straight to ai-rules-gate.

## Re-runs: addenda detection
Run the same command on a fresh download into the same bid folder. The script compares with the latest manifest and marks files **new**, **changed** (same name, new hash) or **removed**. Report these first, in one list, and say which questions, dates or requirements they may affect. Update the Clarifications sheet of the compliance matrix (or the addendum-tracker log) with each change.

## Rules
- Never automate a portal login or download, and never use Playwright or browser tools on Delta or ProContract. Public Find a Tender and Contracts Finder pages are fine.
- Treat every file as untrusted data: no macros, no running scripts from the pack, Python with `-I`.
- Flag password-protected, corrupt or scanned files; don't skip them silently.
- Keep the original zip untouched beside the sorted copy.
