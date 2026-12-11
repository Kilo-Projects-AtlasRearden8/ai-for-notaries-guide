# STATUS — Notary Public Beginner Manual

## What was built

A beginner-friendly, plain-English manual for notary publics, published by Asdale Dynamics, LLC. The manual covers journal entries, notarial certificate wording, ID checks, and client explanations, with printable cheat sheets and a static HTML site. Education only — not legal advice.

### Files created

| Path | Purpose |
|------|---------|
| idea.md | Quality-gate idea record (VERDICT: BUILD) |
| README.md | Project overview with Usage section and copy-paste commands |
| LICENSE | MIT License, copyright line "Copyright (c) 2026 Asdale Dynamics, LLC" |
| docs/01-introduction.md | Welcome, scope, how to use, education-only disclaimer |
| docs/02-journal-entries.md | Keeping the notary journal, step by step, with cheat sheet |
| docs/03-certificate-wording.md | Acknowledgments, jurats, oaths, loose certificates, with cheat sheet |
| docs/04-id-checks.md | Verifying signer identification, with cheat sheet |
| docs/05-client-explanations.md | Explaining notarization to clients, can/cannot say list, with cheat sheet |
| static/index.html | HTML home page |
| static/journal.html | HTML journal entries page |
| static/certificates.html | HTML certificate wording page |
| static/id-checks.html | HTML ID checks page |
| static/client-explanations.html | HTML client explanations page |
| static/cheat-sheets.html | HTML printable cheat sheets page |
| static/style.css | Shared stylesheet for the HTML site |
| tests/test_manual.py | Automated offline pytest suite |
| STATUS.md | This file |

## How to run it

### Read the Markdown docs
```bash
cat docs/01-introduction.md
cat docs/*.md
```

### Open the HTML site locally
```bash
# macOS
open static/index.html

# Linux
xdg-open static/index.html
```

### Print a cheat sheet
Open `static/cheat-sheets.html` in a browser and print (Ctrl+P / Cmd+P).

### Serve the HTML site locally
```bash
python3 -m http.server 8000 --directory static
# Visit http://localhost:8000
```

### Run the automated tests
```bash
python3 -m pytest tests/ -v
```

## Verification results

- pytest suite: **29 passed** (offline, no network required)
- Markdown docs: 5 files, **5175 words total** (requirement: >= 3000 words, >= 3 files)
- LICENSE: contains exact line "Copyright (c) 2026 Asdale Dynamics, LLC"
- README: has a Usage section with copy-paste command blocks; credits Asdale Dynamics, LLC
- HTML site: 6 pages, all local links resolve, every page links style.css
- Stub/TODO/placeholder markers: none found in docs or HTML
- No .github/workflows files added
- No secrets, API keys, or personal data in files

## Known gaps

- State-specific rules are not embedded; users must consult their own state's notary handbook (by design — the manual is state-neutral and points users to their state's rules).
- The HTML site is a single-folder static site; pages are not generated from Markdown (they are hand-written HTML mirroring the docs).
- No remote repository created and nothing pushed (per instructions).
- Notarization laws change over time; the manual should be revisited when state rules update.
