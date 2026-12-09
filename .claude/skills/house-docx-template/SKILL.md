---
name: "house-docx-template"
description: "Fill the buyer's own Word return (or a house template) with approved answers using docxtpl Jinja2 tags, so the buyer's or house styles, numbering and headers survive; Excel returns go through the xlsx skill. Use after drafting and the final checks, before bid-completion-check, or when asked to 'put the answers into their form' or 'fill the return'."
---

# House docx template: fill the buyer's return

Bids finish in Word. Pasting answers into the buyer's form by hand breaks styles and loses edits; this fills it from the approved text instead.

## When to use
After the answers are approved (trace-check, mark-scheme, avoid-ai-writing, consistency-sweep) and before bid-completion-check. Run in Claude Code, or in the Claude app only if your org allows pip (docxtpl is LGPL-2.1).

## Workflow
1. **Copy, never edit, the buyer's original.** Work on `<return>_filled.docx` beside it.
2. **Tag the template.** Open the copy and put a Jinja2 tag in each answer box, typed in Word so it carries the box's style: `{{ q1_answer }}`, `{{ company_name }}`, `{{ contract_lead }}`. For repeated rows use `{%tr for p in team %}` ... `{%tr endfor %}`. For rich text (bold, bullets) use `{{r q2_rich }}` with a `RichText` object. If you edit the XML instead, keep each tag inside one run (Word splits text into runs; a split tag won't render).
3. **Build the context** from approved sources only: answer files, the tender and client datasets, the AI declaration. Keep it in `return_context.json` so the fill can be repeated.
4. **Render:**
   ```python
   from docxtpl import DocxTemplate
   import json
   tpl = DocxTemplate("Return_template_tagged.docx")
   tpl.render(json.load(open("return_context.json")), autoescape=True)
   tpl.save("Return_filled.docx")
   ```
   `autoescape=True` keeps `&` and `<` in answers from breaking the document.
5. **Check:** open the output (docx skill: convert to PDF, look at every page). Confirm no `{{` or `{%` left, no overflow beyond fixed boxes, word limits still met, header and footer fields intact. Then run consistency-sweep and bid-visual-qa on the filled file.
6. **Excel returns** (pricing, PSQ workbooks, social value calculators): use the xlsx skill and write only input cells; never overwrite formulas or protected cells.

## Rules
- The buyer's form is the authority: don't change its wording, numbering or protection.
- Fill only approved text; anything unapproved stays `[OPEN]` and blocks the completion check.
- Keep the template, context and output together so a late change is a re-render, not a re-type.
