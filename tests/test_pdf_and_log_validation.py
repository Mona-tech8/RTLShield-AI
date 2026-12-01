"""Unit and repository tests for scripts/validate_final_pdf.py."""

from __future__ import annotations

from pathlib import Path

from validate_final_pdf import inspect_latex_log, validate_final_pdf, validate_pdf_document


def test_real_book_pdf_and_verified_log_pass(repo_root: Path) -> None:
    res = validate_final_pdf(repo_root)
    assert res.passed, res.errors
    assert res.metrics["book_pdf"]["page_count"] == 27
    assert res.metrics["build_log"]["fatal_error_count"] == 0
    assert res.metrics["build_log"]["missing_char_count"] == 0
    assert res.metrics["build_log"]["severe_overfull_count"] == 0


def test_negative_latex_log_failures(tmp_path: Path) -> None:
    bad_log = tmp_path / "bad.log"
    bad_log.write_text(
        "This is pdfTeX, Version 3.14159265\n"
        "! Undefined control sequence.\n"
        "Missing character: There is no א in font cmr10!\n"
        "LaTeX Warning: Citation `missing2026' on page 1 undefined on input line 10.\n"
        "Overfull \\hbox (12.5pt too wide) in paragraph at lines 15--16\n"
        "Output written on bad.pdf (2 pages, 100 bytes).\n",
        encoding="utf-8",
    )
    info = inspect_latex_log(bad_log)
    assert info["is_luatex"] is False
    assert info["fatal_error_count"] == 1
    assert info["missing_char_count"] == 1
    assert info["undefined_ref_count"] == 1
    assert info["severe_overfull_count"] == 1
    assert len(info["errors"]) >= 5


def test_negative_pdf_page_budget_and_missing_file(repo_root: Path, tmp_path: Path) -> None:
    missing = validate_pdf_document(tmp_path / "missing.pdf", min_pages=25, max_pages=30)
    assert not missing["exists"]
    assert missing["errors"]

    out_of_budget = validate_pdf_document(
        repo_root / "prototype" / "main_proto.pdf",
        min_pages=25,
        max_pages=30,
    )
    assert out_of_budget["page_count"] == 5
    assert any("outside expected range" in err for err in out_of_budget["errors"])
