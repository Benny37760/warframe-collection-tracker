# Maintenance guide

- This is a dependency-free static site. Keep it usable from GitHub Pages without a build step.
- `data/warframes.json` is generated. Update it with `python scripts/update-data.py`; do not hand-edit it.
- Preserve stored status values (`Not built`, `Built`, `Maxed`) and backward-compatible JSON imports.
- Treat URL bookmarks as public: never add secrets or account data to them.
- After changes, run the updater, `python -m json.tool data/warframes.json >/dev/null`, and test `python -m http.server` in a browser at mobile and desktop widths.
- Data source: WFCD/warframe-items. If its schema changes, update the script and document the migration in the README.
