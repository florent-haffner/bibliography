#!/usr/bin/env python3
"""Generate the bibliography notes from data/bibliography.json.

Two views are written in one run:
  * public  -> README.md and themes/*.md : online links only (arXiv, DOI, URL).
  * local   -> "Summary - NN - <theme>.md" and "Index - local.md" at the root:
               a link to the local PDF when the file exists, plus the online links.
The local view is git-ignored, so PDFs never need to be published.

Usage: python3 scripts/build.py
"""
import json
import os
import re
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "data", "bibliography.json"), encoding="utf-8"))
THEMES, PAPERS = DATA["themes"], DATA["papers"]


def slug(num, name):
    return f"{num}-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def online_links(p):
    links = []
    if p.get("arxiv"):
        links.append(f"[arXiv](https://arxiv.org/abs/{p['arxiv']})")
    if p.get("doi"):
        links.append(f"[DOI](https://doi.org/{p['doi']})")
    if p.get("url"):
        links.append(f"[Link]({p['url']})")
    return links


def links(p, local):
    out = []
    if local and p.get("file") and os.path.exists(os.path.join(ROOT, p["file"])):
        out.append(f"[PDF]({quote(p['file'])})")
    out += online_links(p)
    return " · ".join(out) or "n/a"


def anchors(papers):
    """Stable in-page ids such as "shinn-2023", with a suffix when two papers share one."""
    seen, out = {}, []
    for p in papers:
        base = re.sub(r"[^a-z0-9]+", "-", f"{p['first_author']} {p['year']}".lower()).strip("-")
        seen[base] = seen.get(base, 0) + 1
        out.append(base if seen[base] == 1 else f"{base}-{seen[base]}")
    return out


def theme_page(num, theme, papers, local):
    years = [p["year"] for p in papers]
    lines = [
        f"# {num}. {theme['name']}", "",
        f"> {len(papers)} papers · {min(years)} to {max(years)}", "",
        "## Overview", "", theme["overview"], "",
        "## Key takeaways", "",
    ]
    lines += [f"- {t}" for t in theme["takeaways"]]
    ids = anchors(papers)
    lines += ["", "## Papers", "", "Click a title to read its summary.", "",
              "| Year | First author | Title | Links |", "|---|---|---|---|"]
    for p, a in zip(papers, ids):
        lines.append(f"| {p['year']} | {p['first_author']} | [{p['title']}](#{a}) | {links(p, local)} |")
    lines += ["", "## Summaries", ""]
    for p, a in zip(papers, ids):
        lines += [
            f'<a id="{a}"></a>', "",
            f"### {p['first_author']} ({p['year']}): {p['title']}", "",
            f"**Links:** {links(p, local)}", "",
            p["summary"], "",
            "[↑ Back to the list](#papers)", "",
            "---", "",
        ]
    lines += ["## See also", ""] + see_also(theme["see_also"], local) + [""]
    return "\n".join(lines)


def theme_path(num, local):
    """Path of a theme page, relative to the other pages of the same view."""
    name = THEMES[num]["name"]
    return quote(f"Summary - {num} - {name}.md") if local else f"{slug(num, name)}.md"


def see_also(text, local):
    """Turn "05, 11 (AutoMedPrompt)" into one linked line per related theme."""
    out = []
    for num, note in re.findall(r"(\d{2})(?: \(([^)]*)\))?", text):
        line = f"- [{num}. {THEMES[num]['name']}]({theme_path(num, local)})"
        out.append(f"{line}: {note}" if note else line)
    return out


def index_page(rows, local):
    total = sum(r[2] for r in rows)
    lines = [
        "# Bibliography" if not local else "# Bibliography (local view)", "",
        f"An annotated reading list on large language models, retrieval-augmented generation, "
        f"agents, evaluation and legal AI: {total} papers in {len(rows)} themes. "
        "Each theme has an overview, key takeaways, a table of papers and a short summary of each paper.", "",
        "| # | Theme | Papers |", "|---|---|---|",
    ]
    lines += [f"| {n} | [{name}]({quote(path)}) | {c} |" for n, name, c, path in rows]
    if not local:
        lines += [
            "", "## How it works", "",
            "All metadata (authors, years, links, summaries) lives in `data/bibliography.json`. "
            "`python3 scripts/build.py` regenerates this README and the `themes/` pages. "
            "Run locally next to the PDFs, it also writes a local view whose tables link to the PDF when it is present "
            "and to arXiv or the DOI otherwise. PDFs are not part of this repository.", "",
            "`python3 scripts/add_papers.py --theme NN file.pdf ...` files PDFs dropped at the root: it reads the "
            "arXiv ID on page 1, takes the title, first author and year from arXiv, renames and moves the PDF into "
            "the theme folder, adds an entry whose summary is left to write and runs `build.py`. Without `--theme` "
            "it only lists what it would add. `--download` takes arXiv IDs or URLs instead of local files, and `--fetch-missing` "
            "downloads the PDF of every paper that has an arXiv ID but no local copy.", "",
            "`python3 scripts/check_metadata.py` reads the PDFs (it needs `pdftotext` from poppler) and lists papers "
            "with no online link, a year that differs from the first arXiv submission, or a first author that does "
            "not appear on page 1.", "",
            "Years are the year of first publication (first arXiv submission when there is one).", "",
            "## License", "",
            "The notes, summaries, metadata and scripts in this repository are dedicated to the public domain "
            "under [CC0 1.0](LICENSE). The papers themselves belong to their authors and publishers: this "
            "repository contains no PDF, only links to the original sources (arXiv, DOI or official page).", "",
        ]
    return "\n".join(lines) + "\n"


def main():
    os.makedirs(os.path.join(ROOT, "themes"), exist_ok=True)
    pub_rows, loc_rows = [], []
    for num, theme in sorted(THEMES.items()):
        papers = sorted((p for p in PAPERS if p["theme"] == num), key=lambda p: (p["year"], p["first_author"]))
        pub = f"themes/{slug(num, theme['name'])}.md"
        loc = f"Summary - {num} - {theme['name']}.md"
        open(os.path.join(ROOT, pub), "w", encoding="utf-8").write(theme_page(num, theme, papers, False))
        open(os.path.join(ROOT, loc), "w", encoding="utf-8").write(theme_page(num, theme, papers, True))
        pub_rows.append((num, theme["name"], len(papers), pub))
        loc_rows.append((num, theme["name"], len(papers), loc))
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write(index_page(pub_rows, False))
    open(os.path.join(ROOT, "Index - local.md"), "w", encoding="utf-8").write(index_page(loc_rows, True))
    print(f"{len(PAPERS)} papers, {len(THEMES)} themes: README.md, themes/, local summaries written.")


if __name__ == "__main__":
    main()
