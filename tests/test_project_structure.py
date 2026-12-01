"""Unit and repository tests for scripts/verify_project_structure.py."""

from __future__ import annotations

from pathlib import Path

from qa_common import parse_yaml_frontmatter
from verify_project_structure import verify_project_structure


def test_real_project_structure_passes(repo_root: Path) -> None:
    res = verify_project_structure(repo_root)
    assert res.passed, res.errors
    assert res.metrics["skills_verified"] == 5
    assert res.metrics["bib_keys_cited"] == 8
    assert res.metrics["qa_findings_rows"] == 10


def test_github_automation_files_present(repo_root: Path) -> None:
    assert (repo_root / ".github" / "workflows" / "qa-automation.yml").exists()
    assert (repo_root / ".github" / "ISSUE_TEMPLATE" / "rtl-bug-report.yml").exists()


def test_yaml_frontmatter_parser_positive_and_negative() -> None:
    valid_md = "---\nname: sample-skill\ndescription: >-\n  Line one\n  line two.\n---\n# Body\n"
    parsed = parse_yaml_frontmatter(valid_md)
    assert parsed["name"] == "sample-skill"
    assert parsed["description"] == "Line one line two."
    assert parse_yaml_frontmatter("# No frontmatter here\n") == {}


def test_negative_missing_structure_and_bad_citation(tmp_path: Path) -> None:
    (tmp_path / "book" / "bibliography").mkdir(parents=True)
    (tmp_path / "book" / "main.tex").write_text("\\input{chapters/missing_ch}\n\\cite{ghost-key}\n", encoding="utf-8")
    (tmp_path / "book" / "bibliography" / "references.bib").write_text(
        "@book{real-key,\n  author={Doe},\n  title={Title},\n  year={2025}\n}\n",
        encoding="utf-8",
    )
    (tmp_path / ".agents" / "skills" / "bidi-typography-qa").mkdir(parents=True)
    (tmp_path / ".agents" / "skills" / "bidi-typography-qa" / "SKILL.md").write_text(
        "---\nname: wrong-name\ndescription: test\n---\n",
        encoding="utf-8",
    )

    res = verify_project_structure(tmp_path)
    assert not res.passed
    joined = "\n".join(res.errors)
    assert "Missing required artifact" in joined
    assert "Skill frontmatter name mismatch" in joined
    assert "missing input: book/chapters/missing_ch.tex" in joined
    assert "Undefined citation key 'ghost-key'" in joined
