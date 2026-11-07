# Warframe Collection Tracker

A dependency-free checklist for Warframe variants, designed for GitHub Pages. Progress stays in the browser (local storage plus a first-party cookie), can be exported/imported as JSON, or carried in a bookmarkable URL.

## Data updates

The catalog is generated from [WFCD/warframe-items](https://github.com/WFCD/warframe-items), an actively maintained community dataset based on Warframe game data. A weekly GitHub Action runs:

```sh
python scripts/update-data.py
```

The generated snapshot keeps the site fast and available without a runtime API dependency. WFCD's [warframe-drop-data](https://github.com/WFCD/warframe-drop-data) is also maintained and useful if detailed drop tables are added later.

## Local preview

```sh
python -m http.server 8000
```

Open <http://localhost:8000>. See `AGENTS.md` for the short maintenance contract.

## Privacy

There is no account sync or server-side storage. Bookmark links contain the non-default collection statuses in their URL, so treat those links as shareable data.

This is an independent fan project and is not affiliated with Digital Extremes.
