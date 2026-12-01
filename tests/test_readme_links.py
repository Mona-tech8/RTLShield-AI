"""Unit and repository tests for scripts/validate_readme_links.py."""

from __future__ import annotations

from pathlib import Path

from validate_readme_links import ALL_PROJECT_DOCS, validate_markdown_links


def test_real_readme_and_docs_links_pass(repo_root: Path) -> None:
    readme_res = validate_markdown_links(repo_root, [repo_root / "README.md"])
    assert readme_res.passed, readme_res.errors
    assert readme_res.metrics["local_links"] > 0

    all_res = validate_markdown_links(repo_root, [repo_root / rel for rel in ALL_PROJECT_DOCS])
    assert all_res.passed, all_res.errors


def test_synthetic_valid_links_and_fenced_ignored(tmp_path: Path) -> None:
    (tmp_path / "book").mkdir()
    (tmp_path / "book" / "main.tex").write_text("% stub\n", encoding="utf-8")
    (tmp_path / "guide.md").write_text("# Target Heading\n", encoding="utf-8")
    readme = tmp_path / "README.md"
    readme.write_text(
        "# Title\n\n"
        "[Book](book/main.tex)\n"
        "[Guide](guide.md#target-heading)\n"
        "[Local](#title)\n"
        "```markdown\n"
        "[IgnoredBroken](does/not/exist.md)\n"
        "```\n",
        encoding="utf-8",
    )

    res = validate_markdown_links(tmp_path, [readme])
    assert res.passed, res.errors
    assert not res.warnings
    assert res.metrics["total_links"] == 3


def test_negative_broken_and_forbidden_links_fail(tmp_path: Path) -> None:
    readme = tmp_path / "README.md"
    readme.write_text(
        "# Title\n"
        "[Missing](missing_file.md)\n"
        "[LocalUri](file:///C:/secret/file.txt)\n"
        "[WinAbs](C:\\Users\\demo\\file.txt)\n",
        encoding="utf-8",
    )

    res = validate_markdown_links(tmp_path, [readme])
    assert not res.passed
    assert len(res.errors) == 3
