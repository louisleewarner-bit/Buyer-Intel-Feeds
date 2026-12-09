---
name: "bid-visual-qa"
description: "Check every figure, table and heading in final bid Word and PDF files: alt text or a decorative flag, colour contrast, smallest font against ITT rules, image DPI, file size against portal limits, figure numbers and benefit-led action captions. Use before bid-completion-check or when asked to 'check the graphics', 'accessibility check the bid' or 'will this upload?'."
---

# Bid visual QA

Word's own Accessibility Checker doesn't flag missing alt text on tables, and portals reject oversized files without warning. This pass catches both, plus the presentation faults evaluators notice.

## Inputs
- Final `.docx` and `.pdf` files, and the separate image files if graphics are uploaded on their own.
- The ITT's rules: minimum font size, page or file limits, permitted formats, portal upload limit (from the tender dataset or compliance matrix).
- The client's BRAND.md (client-brand-pack) for palette and fonts.

## Checks
| Check | Pass when |
|---|---|
| **Alt text** | every picture, chart, SmartArt and table has alt text that says what it shows and why it matters, or is explicitly marked decorative. In `.docx`, read `wp:docPr` `descr`/`title` attributes and `w:tblCaption`/`w:tblDescription`. |
| **Contrast** | text over colour meets WCAG AA: 4.5:1 for body text, 3:1 for large text (18pt, or 14pt bold) and for chart lines and shapes. Compute it from the brand hex values. |
| **Smallest font** | no text, including inside images, labels and table footnotes, below the ITT minimum (often 10 or 11pt). Text in an image is measured at its printed size. |
| **Image DPI** | 150 dpi or more at printed size for photos and diagrams (300 for print-ready); no upscaled blur. |
| **File size** | each file under the portal's limit, with margin. If over, compress images in the docx skill or via Adobe/pdf tools; never drop content. |
| **Figure numbers** | sequential, matching every in-text reference ("see Figure 3"). |
| **Action captions** | each figure has a caption that states a benefit in a full sentence ("Phasing keeps every classroom open throughout the works"), not a label ("Phasing plan"). It matches the storyboard caption from body-of-abel. |
| **Headings and tables** | real heading styles in order (no skipped levels), table header rows marked to repeat, no merged cells used for layout. Tagged PDF with a title when PDFs are exported. |
| **Images and limits** | images don't hide text that counts towards the word limit (text in images usually still counts; check the ITT). |
| **AI images** | every generated or AI-edited image is logged in the AI-use register; none shows a real site, project, person or resident. |

## Output
A table: File / Figure / Check / Status (Pass, Fix, Block) / Fix needed. **Block** items (below the minimum font, over the file limit, a generated image under an AI ban) go to bid-completion-check as blocking. Summarise in two lines.

## Rules
- Fix the source graphic (bid-visuals, draw.io file, brand pack), not a screenshot of it.
- Use the docx and pdf skills to read the files; don't assume from the rendered view.
