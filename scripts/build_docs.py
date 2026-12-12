"""
Prepare docs/ for MkDocs. Run before every build:

    python scripts/build_docs.py
    mkdocs build -f mkdocs.gen.yml      # or: mkdocs serve -f mkdocs.gen.yml

What it does (all outputs are generated and git-ignored):
  1. Copies the Phase 1 archive pages (notebooks/*.md and PAPER.md) into
     docs/phase_1/ unchanged. Notebooks, data and scratch files are not copied.
  2. Reads the Phase 2 notebook pages in docs/phase_2/notebooks/*.md
     (front matter + "### P2-F<n> — <claim>" headings) and writes:
       docs/phase_2/findings.md       the findings list
       docs/_generated/*.md           status lines used on Home, Phase 2 and the archive page
  3. Writes mkdocs.gen.yml: mkdocs.yml plus the generated nav.
"""
import re
import shutil
from datetime import datetime
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PHASE1_SRC = ROOT / "notebooks"
PHASE1_DST = DOCS / "phase_1"
PHASE2_PAGES = DOCS / "phase_2" / "notebooks"
PHASE2_CODE = ROOT / "notebooks_phase_2"
GENERATED = DOCS / "_generated"

FINDING_RE = re.compile(r"^### P2-F(\d+) — (.+?)\s*$")
REQUIRED_KEYS = ["notebook", "title", "date", "ipynb", "findings", "status"]


# ---------------------------------------------------------------- Phase 2 pages

def read_page(path: Path):
    """Return (front_matter: dict, body: str) for a Phase 2 notebook page."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, flags=re.DOTALL)
    if not m:
        return {}, text
    return (yaml.safe_load(m.group(1)) or {}), m.group(2)


def phase2_pages():
    """All Phase 2 notebook pages, ordered by notebook number."""
    pages = []
    for path in sorted(PHASE2_PAGES.glob("*.md")):
        meta, body = read_page(path)
        findings = [
            (int(m.group(1)), m.group(2))
            for line in body.splitlines()
            if (m := FINDING_RE.match(line))
        ]
        pages.append({"path": path, "meta": meta, "body": body, "findings": findings})
    pages.sort(key=lambda p: (p["meta"].get("notebook") or 0, p["path"].name))
    return pages


def page_label(meta: dict, path: Path) -> str:
    n = meta.get("notebook")
    title = meta.get("title", path.stem)
    return f"nb{int(n):02d} — {title}" if isinstance(n, int) else title


# ---------------------------------------------------------------- Phase 1 archive

def session_label(path: Path) -> str:
    """'summary_30MAR2026_nb20.md' -> '30 Mar 2026 (nb20)' (same as Phase 1's nav)."""
    stem = path.stem[len("summary_"):]
    m = re.match(r"(\d{1,2})([A-Z]{3})(\d{4})(.*)", stem)
    if not m:
        return stem
    day, mon, year, extra = m.groups()
    try:
        label = datetime.strptime(f"{day}{mon}{year}", "%d%b%Y").strftime("%-d %b %Y")
    except ValueError:
        label = f"{day} {mon} {year}"
    return label + (f" ({extra.lstrip('_')})" if extra else "")


def session_sort_key(path: Path):
    stem = path.stem[len("summary_"):]
    m = re.match(r"(\d{1,2})([A-Z]{3})(\d{4})(.*)", stem)
    if not m:
        return (datetime.min, "")
    day, mon, year, extra = m.groups()
    try:
        return (datetime.strptime(f"{day}{mon}{year}", "%d%b%Y"), extra)
    except ValueError:
        return (datetime.min, extra)


def copy_phase1():
    if PHASE1_DST.exists():
        shutil.rmtree(PHASE1_DST)
    PHASE1_DST.mkdir(parents=True)
    for src in PHASE1_SRC.glob("*.md"):
        shutil.copy2(src, PHASE1_DST / src.name)
    shutil.copy2(ROOT / "PAPER.md", PHASE1_DST / "PAPER.md")
    sessions = sorted(PHASE1_DST.glob("summary_*.md"), key=session_sort_key, reverse=True)
    return sessions


def phase1_counts():
    notebooks = {p.name.split("_")[0] for p in PHASE1_SRC.glob("[0-9][0-9]_*.ipynb")}
    text = (PHASE1_SRC / "FINDINGS.md").read_text(encoding="utf-8")
    findings = set(re.findall(r"^### (?:F|Finding )(\d+)\b", text, flags=re.MULTILINE))
    return len(notebooks), len(findings)


# ---------------------------------------------------------------- generated pages

def write_findings(pages):
    lines = [
        "# Phase 2 findings",
        "",
        "Generated from the notebook pages; do not edit by hand. "
        "Each finding's full text is on its notebook's page.",
        "",
    ]
    rows = [(n, claim, p) for p in pages for (n, claim) in p["findings"]]
    if not rows:
        lines.append("*No Phase 2 findings yet.*")
    else:
        lines += ["| Finding | Claim | Notebook |", "|---|---|---|"]
        for n, claim, p in sorted(rows, key=lambda r: r[0]):
            rel = f"notebooks/{p['path'].name}"
            nb = p["meta"].get("notebook")
            nb_label = f"nb{int(nb):02d}" if isinstance(nb, int) else p["path"].stem
            claim_cell = claim.replace("|", "\\|")
            lines.append(f"| P2-F{n} | {claim_cell} | [{nb_label}]({rel}) |")
    (DOCS / "phase_2" / "findings.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_status(pages):
    """Status snippets. Links are relative, so each including page gets its own copy:
    status.md for docs/index.md, phase2_status.md for docs/phase_2/index.md."""
    GENERATED.mkdir(parents=True, exist_ok=True)
    n_findings = sum(len(p["findings"]) for p in pages)
    done = [p for p in pages if p["meta"].get("status") == "complete"]

    def phase2_line(link_prefix: str) -> str:
        if not pages:
            return "**Phase 2:** not started yet."
        last = pages[-1]
        return (
            f"**Phase 2:** {len(done)} notebook{'s' if len(done) != 1 else ''} complete, "
            f"{n_findings} finding{'s' if n_findings != 1 else ''}. "
            f"Latest: [{page_label(last['meta'], last['path'])}]"
            f"({link_prefix}notebooks/{last['path'].name}) "
            f"({last['meta'].get('date', '')}, {last['meta'].get('status', '')})."
        )

    p1_nb, p1_f = phase1_counts()
    phase1 = f"**Phase 1 (archive):** {p1_nb} notebooks, {p1_f} findings, March–May 2026."
    (GENERATED / "status.md").write_text(
        f"{phase2_line('phase_2/')}\n\n{phase1}\n", encoding="utf-8")
    (GENERATED / "phase2_status.md").write_text(f"{phase2_line('')}\n", encoding="utf-8")
    (GENERATED / "phase1_status.md").write_text(f"{phase1}\n", encoding="utf-8")


def write_config(pages, sessions):
    nav = [{"Home": "index.md"}]

    phase2 = [
        {"Overview": "phase_2/index.md"},
        {"Next question": "phase_2/next.md"},
        {"Findings": "phase_2/findings.md"},
    ]
    if pages:
        phase2.append({
            "Notebooks": [
                {page_label(p["meta"], p["path"]): f"phase_2/notebooks/{p['path'].name}"}
                for p in reversed(pages)
            ]
        })
    phase2.append({"Decisions": "phase_2/decisions.md"})
    nav.append({"Phase 2": phase2})

    nav.append({"Phase 1 (archive)": [
        {"About this archive": "phase_1_about.md"},
        {"Phase 1 home": "phase_1/index.md"},
        {"Paper": "phase_1/PAPER.md"},
        {"Findings": "phase_1/FINDINGS.md"},
        {"Milestones": "phase_1/MILESTONES.md"},
        {"Experiments": "phase_1/EXPERIMENTS.md"},
        {"Decisions": "phase_1/DECISIONS.md"},
        {"Sessions": [{session_label(s): f"phase_1/{s.name}"} for s in sessions]},
    ]})

    config = "# Generated by scripts/build_docs.py; do not edit or commit.\n"
    config += "INHERIT: mkdocs.yml\n"
    config += yaml.safe_dump({"nav": nav}, sort_keys=False, allow_unicode=True)
    (ROOT / "mkdocs.gen.yml").write_text(config, encoding="utf-8")


def main():
    sessions = copy_phase1()
    pages = phase2_pages()
    write_findings(pages)
    write_status(pages)
    write_config(pages, sessions)
    n_findings = sum(len(p["findings"]) for p in pages)
    print(f"Phase 1 archive: {len(sessions)} sessions copied to docs/phase_1/")
    print(f"Phase 2: {len(pages)} notebook pages, {n_findings} findings")
    print("Wrote mkdocs.gen.yml")


if __name__ == "__main__":
    main()
