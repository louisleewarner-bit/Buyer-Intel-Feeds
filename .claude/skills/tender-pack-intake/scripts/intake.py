#!/usr/bin/env python3
"""Tender pack intake: extract, de-duplicate, sort, rename, inventory, hash manifest,
AI-clause scan and optional first read to Markdown. Compares with the previous
manifest to detect addenda.

Usage: python3 -I intake.py <pack.zip|folder> <bid-folder> [--read]
"""
import csv, datetime, hashlib, json, re, shutil, sys, tempfile, zipfile
from pathlib import Path

CATEGORIES = [
    ("06_Addenda_and_Clarifications", r"addend|clarif|amend|errat|q\s?&\s?a|questions?\s?and\s?answers|corrigend|update"),
    ("03_Pricing", r"pric|cost|rate|fee|commercial|schedule\s?of\s?rates|boq|bill\s?of\s?quant|tender\s?sum"),
    ("04_Forms_and_Declarations", r"form|declar|psq|sq\b|selection\s?quest|appendix\s?[a-z]\b.*(form|declar)|certificate|bond|parent|consortium|subcontract|ai\s?use|response\s?template|return"),
    ("05_Contract", r"contract|terms|t\s?&\s?c|conditions|nec\d?|jct|fac-?1|framework\s?agreement|call-?off|z\s?clause|schedule\s?\d"),
    ("02_Specification", r"spec|scope|brief|requirement|employer.?s\s?req|output|statement\s?of\s?work|sow\b"),
    ("01_ITT", r"itt|invitation|instructions|tender\s?doc|rfq|rfp|evaluat|criteria|award|guidance|procurement\s?doc"),
    ("07_Drawings_and_Appendices", r"drawing|dwg|plan|layout|survey|report|appendix|annex|site|photo|map"),
]
AI_PATTERN = re.compile(r"\b(AI|A\.I\.|artificial intelligence|generative|gen-?AI|ChatGPT|Copilot|LLM|large language model|machine learning|PPN\s?0?17)\b", re.I)
TEXT_EXT = {".pdf", ".docx", ".doc", ".xlsx", ".xls", ".pptx", ".txt", ".csv", ".md", ".rtf", ".html", ".htm"}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_extract(zf: zipfile.ZipFile, dest: Path):
    root = dest.resolve()
    for m in zf.infolist():
        target = (dest / m.filename).resolve()
        if root not in target.parents and target != root:
            print(f"  refused unsafe path: {m.filename}")
            continue
        if m.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with zf.open(m) as src, target.open("wb") as out:
            shutil.copyfileobj(src, out)


def extract_all(src: Path, work: Path):
    if src.is_dir():
        shutil.copytree(src, work, dirs_exist_ok=True)
    else:
        with zipfile.ZipFile(src) as zf:
            safe_extract(zf, work)
    # nested zips, a few levels deep
    for _ in range(3):
        nested = [p for p in work.rglob("*.zip")]
        if not nested:
            break
        for z in nested:
            sub = z.with_suffix("")
            sub.mkdir(exist_ok=True)
            try:
                with zipfile.ZipFile(z) as zf:
                    safe_extract(zf, sub)
                z.unlink()
            except zipfile.BadZipFile:
                print(f"  unreadable zip: {z.name}")


def first_text(p: Path, limit=3000) -> str:
    ext = p.suffix.lower()
    try:
        if ext == ".docx":
            import docx
            return "\n".join(par.text for par in docx.Document(p).paragraphs)[:limit]
        if ext in {".txt", ".csv", ".md"}:
            return p.read_text(errors="ignore")[:limit]
    except Exception:
        pass
    return ""


def page_count(p: Path):
    ext = p.suffix.lower()
    try:
        if ext == ".pdf":
            data = p.read_bytes()
            n = len(re.findall(rb"/Type\s*/Page[^s]", data))
            return n or ""
        if ext == ".docx":
            with zipfile.ZipFile(p) as zf:
                xml = zf.read("docProps/app.xml").decode("utf8", "ignore")
                m = re.search(r"<Pages>(\d+)</Pages>", xml)
                return int(m.group(1)) if m else ""
    except Exception:
        return ""
    return ""


def categorise(p: Path) -> str:
    hay = (p.stem + " " + p.parent.name).lower().replace("_", " ").replace("-", " ")
    for cat, pat in CATEGORIES:
        if re.search(pat, hay):
            return cat
    head = first_text(p, 800).lower()
    for cat, pat in CATEGORIES:
        if head and re.search(pat, head):
            return cat
    if p.suffix.lower() in {".dwg", ".dxf", ".jpg", ".jpeg", ".png", ".tif", ".tiff"}:
        return "07_Drawings_and_Appendices"
    return "99_Unsorted"


def to_markdown(p: Path, out_dir: Path):
    out = out_dir / (p.name + ".md")
    err = ""
    try:
        from markitdown import MarkItDown
        res = MarkItDown().convert(str(p))  # local file only, never a URL
        out.write_text(res.text_content or "", encoding="utf8")
        return "" if (res.text_content or "").strip() else "empty text: scanned? try Docling/OCR"
    except ImportError:
        err = "markitdown not installed: pip install 'markitdown[all]'"
    except Exception as e:
        msg = str(e)
        err = ("markitdown extra missing: pip install 'markitdown[all]'" if "MissingDependency" in msg
               else f"no text ({type(e).__name__}): scanned or protected? try Docling/OCR")
    fallback = first_text(p, 10**7)  # plain-text fallback for docx/txt
    if fallback.strip():
        out.write_text(fallback, encoding="utf8")
        return err + " (plain-text fallback used)"
    return err


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, bid = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    do_read = "--read" in sys.argv
    today = datetime.datetime.now().strftime("%Y-%m-%d_%H%M")
    intake = bid / "_intake"
    intake.mkdir(parents=True, exist_ok=True)
    pack = bid / "pack"
    if pack.exists() and any(pack.iterdir()):
        archive = intake / "previous" / f"pack-before-{today}"
        archive.parent.mkdir(exist_ok=True)
        shutil.move(str(pack), str(archive))
        print(f"Previous sorted pack kept at {archive}")
    pack.mkdir(exist_ok=True)

    prev = {}
    manifests = sorted(intake.glob("manifest-*.json"))
    if manifests:
        prev = json.loads(manifests[-1].read_text())

    work = Path(tempfile.mkdtemp(prefix="intake-"))
    extract_all(src, work)

    seen, rows, dupes, ai_hits, manifest = {}, [], [], [], {}
    for f in sorted(p for p in work.rglob("*") if p.is_file()):
        if f.name.startswith(".") or f.name.lower() in {"thumbs.db", "desktop.ini"}:
            continue
        digest = sha256(f)
        if digest in seen:
            dupes.append((f.name, seen[digest]))
            manifest[str(f.relative_to(work))] = digest
            continue
        cat = categorise(f)
        n = sum(1 for r in rows if r["category"] == cat) + 1
        new_name = f"{n:02d}_{cat.split('_', 1)[1]}_{re.sub(r'[^A-Za-z0-9._-]+', '-', f.stem)[:60]}{f.suffix.lower()}"
        dest_dir = pack / cat
        dest_dir.mkdir(exist_ok=True)
        dest = dest_dir / new_name
        shutil.copy2(f, dest)
        seen[digest] = new_name
        orig = str(f.relative_to(work))
        old = prev.get(orig)
        status = "new" if prev and old is None else ("changed" if old and old != digest else ("unchanged" if old else "first intake"))
        manifest[orig] = digest
        rows.append({"new_name": f"{cat}/{new_name}", "original_name": orig, "category": cat,
                     "type": f.suffix.lower().lstrip("."), "size_kb": round(f.stat().st_size / 1024, 1),
                     "pages": page_count(f), "sha256": digest, "status": status, "read_note": ""})
        text = first_text(f, 10**7)
        for i, line in enumerate(text.splitlines(), 1):
            if AI_PATTERN.search(line):
                ai_hits.append({"file": f"{cat}/{new_name}", "line": i, "text": line.strip()[:300]})

    for orig in set(prev) - set(manifest):
        rows.append({"new_name": "", "original_name": orig, "category": "", "type": "", "size_kb": "",
                     "pages": "", "sha256": prev[orig], "status": "removed", "read_note": ""})

    if do_read:
        md_dir = intake / "markdown"
        md_dir.mkdir(exist_ok=True)
        for r in rows:
            if r["status"] == "removed" or ("." + r["type"]) not in TEXT_EXT:
                continue
            p = pack / r["new_name"]
            r["read_note"] = to_markdown(p, md_dir)
            mdp = md_dir / (p.name + ".md")
            if mdp.exists():
                for i, line in enumerate(mdp.read_text(errors="ignore").splitlines(), 1):
                    if AI_PATTERN.search(line) and not any(h["file"] == r["new_name"] and h["text"].lstrip("# ") == line.strip().lstrip("# ")[:300] for h in ai_hits):
                        ai_hits.append({"file": r["new_name"] + " (md)", "line": i, "text": line.strip()[:300]})

    with (intake / f"inventory-{today}.csv").open("w", newline="", encoding="utf8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()) if rows else ["new_name"])
        w.writeheader(); w.writerows(rows)
    (intake / f"manifest-{today}.json").write_text(json.dumps(manifest, indent=1))
    with (intake / "ai-clauses.csv").open("w", newline="", encoding="utf8") as fh:
        w = csv.DictWriter(fh, fieldnames=["file", "line", "text"]); w.writeheader(); w.writerows(ai_hits)
    shutil.rmtree(work, ignore_errors=True)

    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    print(f"Files: {len(rows)}  Duplicates skipped: {len(dupes)}  AI-clause lines: {len(ai_hits)}")
    print("Status:", ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    by_cat = {}
    for r in rows:
        if r["category"]:
            by_cat[r["category"]] = by_cat.get(r["category"], 0) + 1
    for k in sorted(by_cat):
        print(f"  {k}: {by_cat[k]}")
    for r in rows:
        if r["status"] in {"new", "changed", "removed"} and prev:
            print(f"  ADDENDUM? {r['status'].upper()}: {r['original_name']}")
    print(f"Written to {intake}")


if __name__ == "__main__":
    main()
