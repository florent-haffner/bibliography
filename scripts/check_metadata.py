#!/usr/bin/env python3
"""Check data/bibliography.json against the local PDFs.

Reports papers with no summary, no online link (arXiv, DOI or URL), an arXiv ID printed in the
PDF that differs from the recorded one, a year that differs from the first arXiv
submission, and a first author that does not appear on the first page.
Needs `pdftotext` (poppler-utils). Usage: python3 scripts/check_metadata.py
"""
import json
import os
import re
import subprocess
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPERS = json.load(open(os.path.join(ROOT, "data", "bibliography.json"), encoding="utf-8"))["papers"]
COLLECTIVE = ("team", "ai", "project", "edps")


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def first_page(path):
    try:
        return subprocess.run(["pdftotext", "-l", "1", path, "-"], capture_output=True, text=True).stdout
    except FileNotFoundError:
        raise SystemExit("pdftotext not found: install poppler-utils")


issues = 0
for p in PAPERS:
    label = f"{p['first_author']} ({p['year']}) {p['title'][:60]}"
    problems = []
    if not (p.get("arxiv") or p.get("doi") or p.get("url")):
        problems.append("no online link")
    if not (p.get("summary") or "").strip():
        problems.append("no summary")
    if p.get("arxiv") and p["year"] != 2000 + int(p["arxiv"][:2]):
        problems.append(f"year {p['year']} != first arXiv submission {2000 + int(p['arxiv'][:2])}")
    path = os.path.join(ROOT, p.get("file") or "")
    if p.get("file") and os.path.exists(path):
        text = first_page(path)
        found = re.findall(r"arXiv:\s?(\d{4}\.\d{4,5})", text)
        if found and p.get("arxiv") and p["arxiv"] not in found:
            problems.append(f"PDF says arXiv {found[0]}, data says {p['arxiv']}")
        surname = norm(p["first_author"].split()[-1])
        if not any(w in norm(p["first_author"]) for w in COLLECTIVE) and surname not in norm(text[:4000]):
            problems.append("first author not found on page 1")
    elif p.get("file"):
        problems.append("PDF not found locally")
    if problems:
        issues += 1
        print(f"- {label}: " + "; ".join(problems))
print(f"{len(PAPERS)} papers checked, {issues} with issues.")
