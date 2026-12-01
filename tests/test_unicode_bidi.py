"""Unit and repository tests for scripts/validate_unicode_bidi.py."""

from __future__ import annotations

from pathlib import Path

from validate_unicode_bidi import validate_tex_file, validate_unicode_bidi


def test_real_book_and_prototype_unicode_bidi_pass(repo_root: Path) -> None:
    res = validate_unicode_bidi(repo_root, include_prototype=True)
    assert res.passed, res.errors
    assert res.metrics["tikz_envs"] == 3


def test_synthetic_clean_latex_passes(tmp_path: Path) -> None:
    tex = tmp_path / "clean.tex"
    tex.write_text(
        "\\chapter{בדיקה}\n"
        "טקסט עברי עם \\en{HarfBuzz} וקישור \\enurl{https://example.org}.\n"
        "\\begin{arabicsample}\n"
        "نظام ضمان الجودة \\en{HarfBuzz} يعمل بنجاح.\n"
        "\\end{arabicsample}\n"
        "\\begin{otherlanguage}{english}\n"
        "\\begin{tikzpicture}\\node {A};\\end{tikzpicture}\n"
        "\\end{otherlanguage}\n",
        encoding="utf-8",
    )
    errors, warnings, stats = validate_tex_file(tex, "clean.tex")
    assert errors == []
    assert warnings == []
    assert stats["arabicsample_envs"] == 1
    assert stats["tikz_envs"] == 1


def test_negative_bidi_and_script_pollution_detected(tmp_path: Path) -> None:
    tex = tmp_path / "broken.tex"
    tex.write_text(
        "משפט עברי עם ערבית חשופה مرحبا וקישור חשוף \\url{https://example.org}.\n"
        "\\begin{arabicsample}\n"
        "النص العربي או النص الثاني EnglishBareWord\n"
        "\\end{arabicsample}\n"
        "\\begin{tikzpicture}\\node {Mirror};\\end{tikzpicture}\n",
        encoding="utf-8",
    )
    errors, _, _ = validate_tex_file(tex, "broken.tex")
    joined = "\n".join(errors)
    assert "Hebrew codepoints leaked inside Arabic context" in joined
    assert "Unisolated Latin word inside Arabic context" in joined
    assert "Bare Arabic character(s) outside" in joined
    assert "Unguarded tikzpicture" in joined
    assert "Bare \\url{...} outside LTR wrapper" in joined
