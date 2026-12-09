#!/usr/bin/env python3
"""Read-only consistency and leftover-text sweep for final bid .docx files.

Usage: python3 -I sweep_docx.py <folder> [--limits limits.csv] [--facts facts.csv] [--out sweep.csv]
"""
import csv, re, sys, zipfile
from collections import defaultdict
from pathlib import Path

try:
    import docx
    from docx.enum.text import WD_COLOR_INDEX
except ImportError:
    sys.exit("python-docx needed: pip install python-docx")

PLACEHOLDER = re.compile(r"\[\s*\]|\[[A-Z][A-Z0-9 _/&-]{2,}\]|\[(?:TBC|TBA|TBD|OPEN|CONFIRM|INSERT|NAME|X+|\?+)[^\]]*\]|\bX{3,}\b|<\s*insert[^>]*>|\binsert (?:name|figure|date|here)\b|lorem ipsum|\bTBC\b|\?\?\?", re.I)
RESIDUE = re.compile(r"\bas an ai\b|\bas a language model\b|here(?:'s| is) (?:a|an|the) (?:draft|revised|updated|response|answer)|\bcertainly[!,]|\bi hope this helps\b|\bword count\s*[:=]|\blet me know if\b|\bsure[!,] here\b|\bin this response,? i\b|\bfeel free to\b", re.I)
US = {"organize": "organise", "organization": "organisation", "center": "centre", "color": "colour", "analyze": "analyse",
      "catalog": "catalogue", "fulfill": "fulfil", "modeling": "modelling", "labor": "labour", "behavior": "behaviour",
      "favor": "favour", "honor": "honour", "license ": "licence ", "defense": "defence", "program ": "programme ",
      "utilize": "utilise", "prioritize": "prioritise", "minimize": "minimise", "maximize": "maximise", "recognize": "recognise",
      "realize": "realise", "optimize": "optimise", "traveled": "travelled", "enrollment": "enrolment"}
FIGURE = re.compile(r"(£\s?\d[\d,]*(?:\.\d+)?\s?(?:k|m|million|bn)?|\d+(?:\.\d+)?\s?%|\b\d+\s+(?:years?|apprentices?|staff|employees|people|jobs|homes|units|weeks|days)\b)", re.I)

findings = []


def add(f, where, sev, check, text):
    findings.append({"file": f, "where": where, "severity": sev, "check": check, "text": text[:240]})


def blocks(d):
    """Yield (location, paragraph) for body, tables, headers and footers."""
    for i, p in enumerate(d.paragraphs, 1):
        yield f"para {i}", p
    for t, table in enumerate(d.tables, 1):
        for r, row in enumerate(table.rows, 1):
            for c, cell in enumerate(row.cells, 1):
                for p in cell.paragraphs:
                    yield f"table {t} r{r}c{c}", p
    for s, sec in enumerate(d.sections, 1):
        for part, name in ((sec.header, "header"), (sec.footer, "footer")):
            for p in part.paragraphs:
                yield f"{name} s{s}", p


def textbox_text(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf8", "ignore")
    boxes = re.findall(r"<w:txbxContent>(.*?)</w:txbxContent>", xml, re.S)
    return " ".join(re.sub(r"<[^>]+>", " ", b) for b in boxes)


def xml_checks(path, name):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        doc = z.read("word/document.xml").decode("utf8", "ignore")
        if "word/comments.xml" in names:
            n = z.read("word/comments.xml").decode("utf8", "ignore").count("<w:comment ")
            if n:
                add(name, "comments", "High", "comments left in", f"{n} comment(s)")
        ins, dele = len(re.findall(r"<w:ins\b", doc)), len(re.findall(r"<w:del\b", doc))
        if ins or dele:
            add(name, "body", "High", "tracked changes", f"{ins} insertion(s), {dele} deletion(s)")
        pages = None
        if "docProps/app.xml" in names:
            app = z.read("docProps/app.xml").decode("utf8", "ignore")
            m = re.search(r"<Pages>(\d+)</Pages>", app)
            pages = int(m.group(1)) if m else None
            m = re.search(r"<Company>([^<]+)</Company>", app)
            if m:
                add(name, "metadata", "Medium", "metadata: company", m.group(1))
            m = re.search(r"<Template>([^<]+)</Template>", app)
            if m and m.group(1).lower() not in {"normal.dotm", "normal"}:
                add(name, "metadata", "Medium", "metadata: template", m.group(1))
    return pages


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    folder = Path(args[0])
    opt = lambda k: args[args.index(k) + 1] if k in args else None
    limits, facts = {}, []
    if opt("--limits"):
        for r in csv.DictReader(open(opt("--limits"), encoding="utf8")):
            limits[r["file"].strip()] = r
    if opt("--facts"):
        for r in csv.DictReader(open(opt("--facts"), encoding="utf8")):
            variants = [v.strip() for v in (r.get("variants") or "").split("|") if v.strip()]
            facts.append((r["key"], r["value"], variants))
    figures = defaultdict(lambda: defaultdict(set))  # label -> value -> files

    files = sorted(p for p in folder.rglob("*.docx") if not p.name.startswith("~$"))
    for path in files:
        name = str(path.relative_to(folder))
        d = docx.Document(path)
        cp = d.core_properties
        for field in ("author", "last_modified_by", "title", "comments", "subject", "keywords"):
            v = getattr(cp, field, None)
            if v:
                add(name, "metadata", "Medium", f"metadata: {field}", str(v))
        words = chars = 0
        for where, p in blocks(d):
            t = p.text
            if not t.strip():
                continue
            words += len(t.split()); chars += len(t)
            for m in PLACEHOLDER.finditer(t):
                add(name, where, "High", "placeholder", t)
            if RESIDUE.search(t):
                add(name, where, "High", "prompt/chat residue", t)
            for run in p.runs:
                if run.font.highlight_color not in (None, WD_COLOR_INDEX.AUTO) and run.text.strip():
                    add(name, where, "High", f"highlighted text ({run.font.highlight_color})", run.text)
            low = t.lower()
            for us, uk in US.items():
                if re.search(r"\b" + re.escape(us.strip()) + (r"s?\b" if not us.endswith(" ") else r"\s"), low):
                    add(name, where, "Low", f"US spelling: {us.strip()} -> {uk.strip()}", t)
            if "  " in t:
                add(name, where, "Low", "double space", t)
            if "—" in t:
                add(name, where, "Low", "em dash (check house style)", t)
            for key, value, variants in facts:
                for v in variants:
                    if re.search(r"\b" + re.escape(v) + r"\b", t, re.I):
                        add(name, where, "High", f"fact drift: {key} should be '{value}'", t)
            for m in FIGURE.finditer(t):
                unit = re.sub(r"[\d.,£%\s]+", " ", m.group(0)).strip().lower().rstrip("s")
                if unit and unit not in {"k", "m", "million", "bn"}:
                    key = unit  # counted things: "12 apprentices" vs "10 apprentices"
                else:  # money and percentages: key on the nearest words before them
                    ctx = " ".join(re.findall(r"[a-z]{4,}", low[max(0, m.start() - 40):m.start()])[-2:])
                    key = f"{'%' if '%' in m.group(0) else '£'} | {ctx}"
                figures[key][m.group(0).strip()].add(name)
        tb = textbox_text(path)
        words += len(tb.split()); chars += len(tb)
        if tb.strip() and PLACEHOLDER.search(tb):
            add(name, "text box", "High", "placeholder in text box", tb)
        pages = xml_checks(path, name)
        lim = limits.get(path.name) or limits.get(name)
        if lim:
            for key, actual in (("words", words), ("chars", chars), ("pages", pages)):
                cap = (lim.get(key) or "").strip()
                if cap and actual is not None and actual > int(cap):
                    add(name, "whole file", "High", f"over {key} limit", f"{actual} > {cap} (tables and text boxes included)")
        print(f"{name}: {words} words, {chars} chars, {pages if pages else '?'} pages (Word's saved count)")

    for label, vals in figures.items():
        if len(vals) > 1 and len({f for fs in vals.values() for f in fs}) > 1:
            add("(across files)", label, "Medium", "figure differs between files",
                "; ".join(f"{v} in {', '.join(sorted(fs))}" for v, fs in vals.items()))

    out = Path(opt("--out") or "sweep.csv")
    with out.open("w", newline="", encoding="utf8") as fh:
        w = csv.DictWriter(fh, fieldnames=["file", "where", "severity", "check", "text"])
        w.writeheader(); w.writerows(sorted(findings, key=lambda r: ("High", "Medium", "Low").index(r["severity"])))
    counts = defaultdict(int)
    for r in findings:
        counts[r["severity"]] += 1
    print(f"High {counts['High']}  Medium {counts['Medium']}  Low {counts['Low']}  -> {out}")
    if counts["High"]:
        print("NOT READY: High findings block submission.")


if __name__ == "__main__":
    main()
