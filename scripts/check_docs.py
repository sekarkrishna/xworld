"""
Check the Phase 2 documentation before a PR is merged or the site deployed.

    python scripts/check_docs.py

Fails (exit 1) when:
  - a notebook page is missing a front-matter key, or its notebook number repeats;
  - a page's ipynb file doesn't exist, or a notebooks_phase_2/NN_*.ipynb has no page;
  - a Phase 2 finding heading isn't written as "### P2-F<n> — <claim>";
  - finding numbers across Phase 2 don't run P2-F1, P2-F2, ... without gaps or repeats;
  - a page's `findings: [first, last]` doesn't match the headings on that page.
Phase 1 (notebooks/) is an archive and is not checked.

It also prints the next free finding number, for writing the next notebook.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_docs import FINDING_RE, PHASE2_CODE, REQUIRED_KEYS, ROOT, phase2_pages  # noqa: E402


def main() -> int:
    errors = []
    pages = phase2_pages()
    seen_numbers = {}

    for p in pages:
        name = p["path"].relative_to(ROOT)
        meta = p["meta"]
        for key in REQUIRED_KEYS:
            if key not in meta:
                errors.append(f"{name}: front matter is missing '{key}'")

        n = meta.get("notebook")
        if isinstance(n, int):
            if n in seen_numbers:
                errors.append(f"{name}: notebook {n} is also used by {seen_numbers[n]}")
            seen_numbers[n] = name
        elif "notebook" in meta:
            errors.append(f"{name}: 'notebook' should be a number, got {n!r}")

        ipynb = meta.get("ipynb")
        if ipynb and not (ROOT / ipynb).exists():
            errors.append(f"{name}: ipynb '{ipynb}' does not exist")

        for line in p["body"].splitlines():
            if re.match(r"^#{1,6}\s*(P2-)?F\d", line) and not FINDING_RE.match(line):
                errors.append(
                    f"{name}: finding heading should be '### P2-F<n> — <claim>': {line.strip()}"
                )

        nums = [num for num, _ in p["findings"]]
        declared = meta.get("findings")
        if nums:
            if not (isinstance(declared, list) and len(declared) == 2):
                errors.append(f"{name}: front matter 'findings' should be [first, last]")
            elif declared != [min(nums), max(nums)]:
                errors.append(
                    f"{name}: front matter says findings {declared}, "
                    f"headings give [{min(nums)}, {max(nums)}]"
                )
        elif declared not in (None, [], "none"):
            errors.append(f"{name}: front matter lists findings {declared} but the page has none")

    documented = {(ROOT / p["meta"]["ipynb"]).resolve() for p in pages if p["meta"].get("ipynb")}
    for nb in sorted(PHASE2_CODE.glob("[0-9][0-9]_*.ipynb")):
        if nb.resolve() not in documented:
            errors.append(f"{nb.relative_to(ROOT)} has no page in docs/phase_2/notebooks/")

    all_nums = sorted(num for p in pages for num, _ in p["findings"])
    if all_nums:
        if len(all_nums) != len(set(all_nums)):
            dupes = sorted({x for x in all_nums if all_nums.count(x) > 1})
            errors.append(f"finding numbers used more than once: {dupes}")
        expected = list(range(1, max(all_nums) + 1))
        missing = sorted(set(expected) - set(all_nums))
        if missing:
            errors.append(f"finding numbers missing: {missing}")

    next_free = (max(all_nums) + 1) if all_nums else 1
    if errors:
        print("Docs check FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"Docs check passed: {len(pages)} Phase 2 pages, {len(all_nums)} findings.")
    print(f"Next free finding number: P2-F{next_free}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
