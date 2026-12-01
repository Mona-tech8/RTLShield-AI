#!/usr/bin/env python3
"""Unified QA runner orchestrating all RTLShield AI automated validators."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if __package__ is None and str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from analyze_agent_journal import analyze_agent_journal
from qa_common import CheckResult, find_repo_root, print_result
from validate_final_pdf import validate_final_pdf
from validate_readme_links import ALL_PROJECT_DOCS, DEFAULT_DOCS, validate_markdown_links
from validate_unicode_bidi import validate_unicode_bidi
from verify_project_structure import verify_project_structure


def run_all_checks(
    repo_root: Path,
    all_docs: bool = False,
    include_prototype: bool = False,
    check_external: bool = False,
) -> list[CheckResult]:
    """Execute all five RTLShield AI QA checks and return structured results."""
    doc_list = ALL_PROJECT_DOCS if all_docs else DEFAULT_DOCS
    return [
        validate_markdown_links(
            repo_root,
            doc_paths=[repo_root / rel for rel in doc_list],
            check_external=check_external,
        ),
        verify_project_structure(repo_root),
        validate_final_pdf(repo_root),
        analyze_agent_journal(repo_root),
        validate_unicode_bidi(repo_root, include_prototype=include_prototype),
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run all RTLShield AI automated QA checks.")
    parser.add_argument("--root", type=Path, default=None, help="Repository root path.")
    parser.add_argument("--all-docs", action="store_true", help="Check links in all core Markdown docs.")
    parser.add_argument("--include-prototype", action="store_true", help="Include prototype/*.tex in BiDi scan.")
    parser.add_argument("--check-external", action="store_true", help="Probe external URLs over HTTP.")
    parser.add_argument("--json", action="store_true", help="Print combined JSON report.")
    args = parser.parse_args(argv)

    repo_root = (args.root or find_repo_root()).resolve()
    results = run_all_checks(
        repo_root,
        all_docs=args.all_docs,
        include_prototype=args.include_prototype,
        check_external=args.check_external,
    )
    overall_passed = all(r.passed for r in results)

    if args.json:
        payload = {
            "overall_passed": overall_passed,
            "passed_count": sum(1 for r in results if r.passed),
            "total_checks": len(results),
            "checks": [r.to_dict() for r in results],
        }
        print(json.dumps(payload, indent=2, ensure_ascii=False))
    else:
        for res in results:
            print_result(res, as_json=False)
        print(
            f"\nOverall QA Status: {'PASS' if overall_passed else 'FAIL'} "
            f"({sum(1 for r in results if r.passed)}/{len(results)} checks passed)"
        )

    return 0 if overall_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
