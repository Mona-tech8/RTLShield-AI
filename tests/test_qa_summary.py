"""Unit and repository tests for scripts/generate_qa_summary.py and scripts/run_qa_checks.py."""

from __future__ import annotations

from pathlib import Path

from generate_qa_summary import compute_origin_metrics, generate_qa_summary, main as summary_main
from qa_common import load_qa_findings
from run_qa_checks import run_all_checks


def test_real_unified_runner_and_summary_up_to_date(repo_root: Path) -> None:
    results = run_all_checks(repo_root, all_docs=True, include_prototype=True)
    assert len(results) == 5
    assert all(r.passed for r in results), [r.errors for r in results if not r.passed]

    summary_path = repo_root / "qa_evidence" / "automated_qa_summary.md"
    assert summary_path.exists()
    assert summary_main(["--root", str(repo_root), "--check"]) == 0


def test_origin_separation_math_matches_chapter_6(repo_root: Path) -> None:
    rows = load_qa_findings(repo_root / "qa_evidence" / "qa_findings.csv")
    organic = compute_origin_metrics(rows, "organic_production", page_count=4)
    seeded = compute_origin_metrics(rows, "seeded_test", page_count=3)

    assert organic["total"] == 7
    assert organic["closed"] == 7
    assert organic["open"] == 0
    assert organic["dw_initial"] == 2.25
    assert organic["q_current"] == 100.0

    assert seeded["total"] == 3
    assert seeded["closed"] == 3
    assert seeded["open"] == 0
    assert seeded["dw_initial"] == 2.5
    assert seeded["q_current"] == 100.0


def test_negative_stale_summary_check_fails(repo_root: Path, tmp_path: Path) -> None:
    stale_file = tmp_path / "automated_qa_summary.md"
    stale_file.write_text("# Stale summary\n", encoding="utf-8")
    exit_code = summary_main(["--root", str(repo_root), "--output", str(stale_file), "--check"])
    assert exit_code == 1

    fresh_md = tmp_path / "fresh.md"
    fresh_json = tmp_path / "fresh.json"
    passed, _, payload = generate_qa_summary(
        repo_root,
        output_path=fresh_md,
        json_out=fresh_json,
        write_file_out=True,
    )
    assert passed
    assert fresh_md.exists()
    assert fresh_json.exists()
    assert payload["overall_passed"] is True
