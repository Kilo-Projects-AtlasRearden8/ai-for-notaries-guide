# Notary Public Beginner Manual

A beginner-friendly, plain-English guide for notary publics covering journal entries, notarial certificate wording, ID checks, and client explanations. Includes printable cheat sheets and a static HTML site.

Published by **Asdale Dynamics, LLC**. Education only &mdash; not legal advice.

## What's inside

- `docs/` &mdash; Markdown beginner manual:
  - `01-introduction.md` &mdash; welcome, scope, and how to use the manual
  - `02-journal-entries.md` &mdash; keeping your notary journal, step by step
  - `03-certificate-wording.md` &mdash; acknowledgments, jurats, oaths, loose certificates
  - `04-id-checks.md` &mdash; verifying signer identification
  - `05-client-explanations.md` &mdash; explaining notarization to clients
- `static/` &mdash; static HTML site (printable cheat sheets included)
- `tests/` &mdash; automated tests that run offline

## Usage

Open the HTML site locally:

```bash
# Open the home page in your default browser
open static/index.html

# Or, if you prefer a command-line viewer on Linux
xdg-open static/index.html
```

Read the Markdown docs:

```bash
# View the introduction
cat docs/01-introduction.md

# View all docs
cat docs/*.md
```

Print a cheat sheet from the HTML site:

```bash
# Open the cheat sheets page and print from your browser (Ctrl+P / Cmd+P)
open static/cheat-sheets.html
```

Run the automated tests:

```bash
# Run pytest (no network required)
python3 -m pytest tests/ -v

# Or run all test files directly
python3 -m pytest
```

Serve the HTML site with a local web server:

```bash
# Python 3 built-in server (no install needed)
python3 -m http.server 8000 --directory static

# Then visit http://localhost:8000 in your browser
```

## About Asdale Dynamics, LLC

This guide is published by Asdale Dynamics, LLC, an Indiana LLC founded by Dylan Asdale, a registered nurse turned AI author. Asdale Dynamics, LLC focuses on beginner-friendly education, books, and practical tools written plainly, like a friend would explain them. Learn more at dylanasdale.github.io.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See `LICENSE`.

## Education only &mdash; not legal advice

This manual is educational information, not legal advice. Notary laws vary by state. Always follow your state's notary public handbook and consult an attorney when needed.
