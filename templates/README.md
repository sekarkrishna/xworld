# Documenting a Phase 2 notebook

The website (git.sekrad.org/xworld) is built only from `docs/`. Notebooks and data live in `notebooks_phase_2/` and are not published; each notebook page links to the notebook on GitHub.

## Steps

1. Pick the question from `docs/phase_2/next.md`. Branch `p2-nbNN-short-name`.
2. Copy `templates/notebook_skeleton.ipynb` to `notebooks_phase_2/NN_short_name.ipynb` and `templates/notebook_page.md` to `docs/phase_2/notebooks/nbNN.md`.
3. Write the question and predictions on the page **before running**.
4. Run the notebook. Save figures for the site to `docs/phase_2/assets/nbNN/`.
5. Write results and findings on the page. `python scripts/check_docs.py` prints the next free finding number.
6. If a method choice changed, add an entry to `docs/phase_2/decisions.md`. If the direction changed, update `docs/phase_2/index.md`.
7. Put the next question in `docs/phase_2/next.md`.
8. Check and preview:

   ```
   python scripts/build_docs.py
   python scripts/check_docs.py
   mkdocs build --strict -f mkdocs.gen.yml      # or: mkdocs serve -f mkdocs.gen.yml
   ```

9. Open the PR, titled `P2 nbNN — <title>; P2-Fa–Fb`. The body gives the question, predictions confirmed x/y, findings one line each, and the next question.

## A notebook PR contains

- the notebook,
- its page,
- its figures,
- `next.md`,
- `decisions.md` or `phase_2/index.md`, only if they changed.

Counts, the findings list, the status line and the menu are generated on every build. Don't edit them by hand.

## Rules

- A finding's full text is written once, on its notebook page. The notebook's last cell only points to it.
- Finding headings are exactly `### P2-F<n> — <claim> — <verdict>`.
- Phase 1 (`notebooks/`) is an archive. It is published as it is and not edited.
