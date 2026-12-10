#!/usr/bin/env python3
"""File the PDFs left at the root of the repository into a theme.

For each PDF it reads the arXiv ID printed on page 1 (or takes --arxiv), fetches the title,
first author and first submission year from the arXiv API, renames the file to
"<Surname> - <Year>_<Title>.pdf", moves it into the theme folder and appends an entry with
an empty summary to data/bibliography.json. With --download it first fetches the PDFs from
arXiv to the root, then files them the same way. Whenever it changes the bibliography it runs
scripts/build.py, so the local view links to the new PDFs. It does not write summaries: fill
them in, then run scripts/build.py and scripts/check_metadata.py.

--fetch-missing works on papers already in the bibliography: every paper with an arXiv ID
and no local PDF is downloaded into its theme folder, named from its own entry, and its
"file" field is set.

Needs `pdftotext` (poppler-utils) and network access to export.arxiv.org.

Usage:
  python3 scripts/add_papers.py                       # list root PDFs and what would be added
  python3 scripts/add_papers.py --theme 03 A.pdf B.pdf  # file them into theme 03
  python3 scripts/add_papers.py --theme 09 A.pdf --arxiv 2609.14739 --author Franzone
  python3 scripts/add_papers.py --theme 03 --download 2401.14640 https://arxiv.org/abs/2404.10774
  python3 scripts/add_papers.py --fetch-missing          # PDFs of papers that only have an arXiv link
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "bibliography.json")
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV_ID = r"(\d{4}\.\d{4,5})"
USER_AGENT = "bibliography-add-papers/1.0"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def save_json(data):
    open(DATA, "w", encoding="utf-8").write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def fetch_pdf(arxiv_id):
    time.sleep(3)  # arXiv asks automated clients for a few seconds between requests
    pdf = fetch(f"https://arxiv.org/pdf/{arxiv_id}")
    if not pdf.startswith(b"%PDF"):
        raise SystemExit(f"arXiv {arxiv_id}: the download is not a PDF")
    return pdf


def rebuild():
    """Regenerate README, themes/ and the local view (links to the local PDFs)."""
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build.py")], check=True)


def fetch_missing(data):
    """Download the PDF of every paper with an arXiv ID and no local file, and record it."""
    missing = [p for p in data["papers"]
               if p.get("arxiv") and not (p.get("file") and os.path.exists(os.path.join(ROOT, p["file"])))]
    for i, p in enumerate(missing, 1):
        theme = data["themes"][p["theme"]]["name"]
        rel = p.get("file") or f"{p['theme']} - {theme}/{p['first_author']} - {p['year']}_{file_title(p['title'])}.pdf"
        os.makedirs(os.path.dirname(os.path.join(ROOT, rel)), exist_ok=True)
        open(os.path.join(ROOT, rel), "wb").write(fetch_pdf(p["arxiv"]))
        p["file"] = rel
        save_json(data)
        print(f"[{i}/{len(missing)}] {rel}")
    print(f"{len(missing)} PDF(s) downloaded." if missing else "Every paper with an arXiv ID has its PDF.")
    if missing:
        rebuild()


def download(ref):
    """Save the PDF of an arXiv ID or URL at the root as "arXiv-<id>.pdf"; return (file name, ID)."""
    found = re.search(ARXIV_ID, ref)
    if not found:
        raise SystemExit(f"{ref}: not an arXiv ID or URL")
    arxiv_id = found.group(1)
    pdf = fetch_pdf(arxiv_id)
    name = f"arXiv-{arxiv_id}.pdf"
    open(os.path.join(ROOT, name), "wb").write(pdf)
    return name, arxiv_id


def first_page(path):
    try:
        return subprocess.run(["pdftotext", "-l", "1", path, "-"], capture_output=True, text=True).stdout
    except FileNotFoundError:
        raise SystemExit("pdftotext not found: install poppler-utils")


def arxiv_metadata(arxiv_id):
    url = f"https://export.arxiv.org/api/query?id_list={arxiv_id}"
    entry = ET.fromstring(fetch(url)).find(f"{ATOM}entry")
    if entry is None or entry.find(f"{ATOM}title") is None:
        raise SystemExit(f"arXiv {arxiv_id}: not found")
    title = " ".join(entry.find(f"{ATOM}title").text.split())
    author = entry.find(f"{ATOM}author/{ATOM}name").text.strip()
    return title, author.split()[-1]


def file_title(title):
    """Title as used in file names: "A: B?" -> "A - B", no characters invalid in paths."""
    title = re.sub(r"\s*[:?]\s+", " - ", title)
    return re.sub(r'[\\/:*?"<>|]', "", title).strip()


def describe(path, arxiv_id, author):
    """Metadata of one root PDF, or an error message."""
    if not arxiv_id:
        found = re.findall(r"arXiv:\s?" + ARXIV_ID, first_page(path))
        if not found:
            return None, "no arXiv ID on page 1: pass --arxiv"
        arxiv_id = found[0]
    title, surname = arxiv_metadata(arxiv_id)
    return {"arxiv": arxiv_id, "title": title, "first_author": author or surname,
            "year": 2000 + int(arxiv_id[:2])}, None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdfs", nargs="*", help="PDFs at the root (default: all of them, listed only)")
    ap.add_argument("--theme", help="theme number, e.g. 03; without it nothing is changed")
    ap.add_argument("--arxiv", help="arXiv ID, when a single PDF is given and page 1 does not print it")
    ap.add_argument("--author", help="first author's surname, when a single PDF is given (e.g. 'del Rio Chanona')")
    ap.add_argument("--download", nargs="+", metavar="ID_OR_URL",
                    help="arXiv IDs or URLs to download and file (needs --theme)")
    ap.add_argument("--fetch-missing", action="store_true",
                    help="download the PDF of every paper that has an arXiv ID but no local file")
    args = ap.parse_args()

    data = json.load(open(DATA, encoding="utf-8"))
    if args.fetch_missing:
        if args.pdfs or args.theme or args.download or args.arxiv or args.author:
            ap.error("--fetch-missing takes no other argument")
        return fetch_missing(data)
    if args.theme and args.theme not in data["themes"]:
        ap.error(f"unknown theme {args.theme}: " + ", ".join(sorted(data["themes"])))
    if args.download and not args.theme:
        ap.error("--download needs --theme")
    folder = f"{args.theme} - {data['themes'][args.theme]['name']}" if args.theme else None
    known = {p.get("arxiv") for p in data["papers"]}

    items = [(pdf, args.arxiv) for pdf in args.pdfs]
    for ref in args.download or []:
        found = re.search(ARXIV_ID, ref)
        if found and found.group(1) in known:
            print(f"- {ref}: arXiv {found.group(1)} already in the bibliography, not downloaded")
            continue
        items.append(download(ref))
    if not args.pdfs and not args.download:
        items = [(f, None) for f in sorted(os.listdir(ROOT)) if f.lower().endswith(".pdf")]
    if (args.arxiv or args.author) and len(items) != 1:
        ap.error("--arxiv and --author apply to a single PDF")
    if not items:
        print("No PDF at the root." if not args.download else "Nothing to download.")
        return

    added = 0
    for pdf, arxiv_id in items:
        src = os.path.join(ROOT, os.path.basename(pdf))
        if not os.path.exists(src):
            print(f"- {pdf}: not found at the root")
            continue
        meta, error = describe(src, arxiv_id, args.author)
        if error or meta["arxiv"] in known:
            print(f"- {pdf}: " + (error or f"arXiv {meta['arxiv']} already in the bibliography"))
            continue
        name = f"{meta['first_author']} - {meta['year']}_{file_title(meta['title'])}.pdf"
        print(f"- {pdf}\n    {meta['first_author']} ({meta['year']}) {meta['title']} [arXiv {meta['arxiv']}]")
        if not folder:
            continue
        rel = f"{folder}/{name}"
        if os.path.exists(os.path.join(ROOT, rel)):
            print(f"    skipped: {rel} already exists")
            continue
        os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
        os.rename(src, os.path.join(ROOT, rel))
        data["papers"].append({"theme": args.theme, **meta, "doi": None, "url": None, "summary": "", "file": rel})
        known.add(meta["arxiv"])
        added += 1
        print(f"    -> {rel}")

    if added:
        save_json(data)
        rebuild()
        print(f"{added} paper(s) added to theme {args.theme} with an empty summary: write the summaries, "
              "then run scripts/build.py again and scripts/check_metadata.py.")
    elif not folder:
        print("Nothing changed: pass --theme NN and the PDFs to file them.")


if __name__ == "__main__":
    sys.exit(main())
