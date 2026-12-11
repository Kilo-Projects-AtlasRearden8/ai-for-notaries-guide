"""Automated tests for the Notary Public Beginner Manual.

These tests run offline and verify:
- Required Markdown docs exist
- Combined word count across docs meets the 3000-word minimum
- LICENSE contains the exact Asdale Dynamics copyright line
- README has a Usage section with copy-paste commands
- Asdale Dynamics, LLC is credited in the README
- HTML static site files exist
- HTML local links resolve to existing files
- No stub / TODO / placeholder markers in docs or HTML
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
STATIC_DIR = ROOT / "static"
README_PATH = ROOT / "README.md"
LICENSE_PATH = ROOT / "LICENSE"

MARKDOWN_DOCS = [
    "01-introduction.md",
    "02-journal-entries.md",
    "03-certificate-wording.md",
    "04-id-checks.md",
    "05-client-explanations.md",
]

HTML_PAGES = [
    "index.html",
    "journal.html",
    "certificates.html",
    "id-checks.html",
    "client-explanations.html",
    "cheat-sheets.html",
]

STUB_MARKERS = ["TODO", "FIXME", "XXX", "placeholder", "lorem ipsum", "stub"]


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _word_count(text: str) -> int:
    return len(re.findall(r"\S+", text))


class TestMarkdownDocsExist:
    @pytest.mark.parametrize("doc", MARKDOWN_DOCS)
    def test_doc_exists(self, doc):
        assert (DOCS_DIR / doc).is_file(), f"Missing doc: {doc}"

    def test_at_least_three_doc_files(self):
        md_files = list(DOCS_DIR.glob("*.md"))
        assert len(md_files) >= 3, f"Expected >= 3 markdown docs, found {len(md_files)}"


class TestWordCount:
    def test_combined_word_count_meets_minimum(self):
        total = 0
        for doc in MARKDOWN_DOCS:
            total += _word_count(_read(DOCS_DIR / doc))
        assert total >= 3000, f"Combined doc word count {total} is below 3000"

    def test_each_doc_is_substantive(self):
        for doc in MARKDOWN_DOCS:
            count = _word_count(_read(DOCS_DIR / doc))
            assert count >= 400, f"Doc {doc} is too short ({count} words)"


class TestLicense:
    def test_license_exists(self):
        assert LICENSE_PATH.is_file(), "LICENSE file is missing"

    def test_license_has_exact_copyright_line(self):
        text = _read(LICENSE_PATH)
        assert "Copyright (c) 2026 Asdale Dynamics, LLC" in text, (
            "LICENSE missing exact copyright line"
        )


class TestReadme:
    def test_readme_exists(self):
        assert README_PATH.is_file(), "README.md is missing"

    def test_readme_has_usage_section(self):
        text = _read(README_PATH)
        assert re.search(r"##?\s*Usage", text, re.IGNORECASE), (
            "README missing a Usage section"
        )

    def test_readme_has_copy_paste_commands(self):
        text = _read(README_PATH)
        code_blocks = re.findall(r"```\w*\n(.*?)```", text, re.DOTALL)
        assert len(code_blocks) >= 1, "README missing copy-paste command blocks"

    def test_readme_credits_asdale_dynamics(self):
        text = _read(README_PATH)
        assert "Asdale Dynamics, LLC" in text, "README does not credit Asdale Dynamics, LLC"


class TestHtmlSite:
    @pytest.mark.parametrize("page", HTML_PAGES)
    def test_html_page_exists(self, page):
        assert (STATIC_DIR / page).is_file(), f"Missing HTML page: {page}"

    @pytest.mark.parametrize("page", HTML_PAGES)
    def test_css_linked(self, page):
        text = _read(STATIC_DIR / page)
        assert 'href="style.css"' in text, f"{page} does not link style.css"

    def test_local_links_resolve(self):
        html_files = {p.name: p for p in STATIC_DIR.glob("*.html")}
        for page_name, page_path in html_files.items():
            text = _read(page_path)
            for href in re.findall(r'href="([^"]+\.html)"', text):
                target = STATIC_DIR / href
                assert target.is_file(), f"Broken link in {page_name}: {href}"


class TestNoStubs:
    def test_no_stub_markers_in_docs(self):
        for doc in DOCS_DIR.glob("*.md"):
            text = _read(doc).lower()
            for marker in STUB_MARKERS:
                assert marker not in text, f"Stub marker '{marker}' found in {doc.name}"

    def test_no_stub_markers_in_html(self):
        for page in STATIC_DIR.glob("*.html"):
            text = _read(page).lower()
            for marker in STUB_MARKERS:
                assert marker not in text, f"Stub marker '{marker}' found in {page.name}"
