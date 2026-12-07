"""CITATION files are read by R, not parsed line by line.

Fixtures are real CITATION files the old line parser got wrong (years like
"2009Importing ArrayExpress ...", missing DOIs).
"""

from pathlib import Path

import pytest

pytest.importorskip("rpy2")
from main import citations_from_entries, get_citations  # noqa: E402

FIXTURES = Path(__file__).parent / "fixtures"


def test_citeentry_style_file():
    assert get_citations(str(FIXTURES / "ArrayExpress")) == [
        {"title": "Importing ArrayExpress datasets into R/Bioconductor",
         "journal": "Bioinformatics", "year": "2009"}
    ]


def test_doi_and_clean_year():
    [pub] = get_citations(str(FIXTURES / "DMRcaller"))
    assert pub["doi"] == "10.1093/nar/gky602"
    assert pub["year"] == "2018"


def test_several_entries_with_paste_and_line_breaks():
    pubs = get_citations(str(FIXTURES / "BASiCS"))
    assert [p["year"] for p in pubs] == ["2015", "2016", "2018"]
    assert all("\n" not in p["title"] and "\t" not in p["title"] for p in pubs)


def test_package_without_citation(tmp_path):
    assert get_citations(str(tmp_path)) is None


def test_unreadable_citation_gives_no_publications(tmp_path):
    (tmp_path / "inst").mkdir()
    (tmp_path / "inst" / "CITATION").write_text("citEntry(entry = ")
    assert get_citations(str(tmp_path)) == []


def test_only_articles_or_entries_with_doi_are_kept():
    entries = [
        {"bibtype": "manual", "title": "R package", "year": "2020"},
        {"bibtype": "inproceedings", "title": "Talk", "doi": "10.1/x", "year": "2021"},
        {"bibtype": "article", "title": "Paper", "year": "c(2019)"},
    ]
    assert citations_from_entries(entries) == [
        {"title": "Talk", "doi": "10.1/x", "year": "2021"},
        {"title": "Paper", "year": "2019"},
    ]
