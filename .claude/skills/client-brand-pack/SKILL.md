---
name: "client-brand-pack"
description: "Build and keep one BRAND.md and one voice card per client (for example WR-AP, NRP, LDA Design, Zed Pods, Volterra, or the user's own firm), stored with the client card, so bid-visuals, bid-marketing-visuals, Claude Design, theme-factory and avoid-ai-writing all use the same palette, type and voice. Use when setting up a client, when a bid starts for a client without one, or when asked for 'brand rules' or 'their voice'."
---

# Client brand packs and voice cards

Set up each client once, then reuse. Two plain-text files per client, stored with the client card (the Fish3r client folder or equivalent):

- `BRAND.md`: how their documents look.
- `VOICE.md`: how their documents sound.

## Build BRAND.md
1. **Read before asking.** The client's own Word, PowerPoint and Excel templates, a recent submission, their website. Claude Design can import a design system from DOCX, PPTX or XLSX if it is switched on; use what it extracts.
2. Fill `templates/BRAND.md`: logo files and clear space, palette as hex (primary, secondary, accents, text, background), the font for headings and body with Word-safe fallbacks, table style, chart style (series colour order, gridlines), icon style, photo rules, page furniture (header, footer, cover).
3. **Contrast-check** every text and background pair (WCAG AA: 4.5:1 body, 3:1 large text and graphics). Mark failing pairs "never use together".
4. Ask only what is missing, in one grilling round (recommended answers first). Gaps stay `[OPEN]`.
5. Save it. theme-factory can read it as a custom theme; bid-visuals and bid-marketing-visuals read it before any graphic.

## Build VOICE.md (the voice card)
1. Read three to five documents the client wrote themselves (not ones you drafted), plus any brand voice guidance they have.
2. Fill the card: **We are / We are not** (three pairs), sentence length and register, person (we / the company name), terms they always use and terms they never use (their glossary), spelling conventions, how they describe their own method, and two short sample paragraphs in their voice.
3. avoid-ai-writing reads VOICE.md on every drafting pass for that client and checks drafts against it.

## Rules
- Never copy a client's trademarks or brand to anything other than their own bids.
- Review both files yearly or when the client rebrands; date them.
- These are internal working files, not for submission.
