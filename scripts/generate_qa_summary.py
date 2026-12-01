#!/usr/bin/env python3
"""Generate a deterministic automated QA summary report for RTLShield AI."""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter
from pathlib import Path
from typing import Any

if __package__ is None and str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from qa_common import CheckResult, SEVERITY_WEIGHTS_BOOK, find_repo_root, load_qa_findings
from run_qa_checks import run_all_checks


def compute_origin_metrics(
    rows: list[dict[str, str]],
    origin: str,
    page_count: int,
    lam: float = 0.10,
) -> dict[str, Any]:
    """Compute severity counts, weighted defect density (D_w), and quality score (Q)."""
    subset = [r for r in rows if r.get("error_origin") == origin]
    sev_counts = Counter(r.get("severity", "Unknown") for r in subset)
    closed_count = sum(1 for r in subset if r.get("status", "").upper() == "CLOSED")
    open_rows = [r for r in subset if r.get("status", "").upper() != "CLOSED"]

    total_weight = sum(SEVERITY_WEIGHTS_BOOK.get(r.get("severity", ""), 0.0) for r in subset)
    open_weight = sum(SEVERITY_WEIGHTS_BOOK.get(r.get("severity", ""), 0.0) for r in open_rows)
    dw_initial = round(total_weight / page_count, 4) if page_count > 0 else 0.0
    dw_open = round(open_weight / page_count, 4) if page_count > 0 else 0.0
    q_initial = round(100.0 * math.exp(-lam * dw_initial), 2)
    q_current = round(100.0 * math.exp(-lam * dw_open), 2)

    return {
        "origin": origin,
        "total": len(subset),
        "closed": closed_count,
        "open": len(open_rows),
        "severity_counts": dict(sev_counts),
        "total_weight": round(total_weight, 2),
        "open_weight": round(open_weight, 2),
        "dw_initial": dw_initial,
        "dw_current": dw_open,
        "q_initial": q_initial,
        "q_current": q_current,
    }


def render_qa_summary_markdown(
    results: list[CheckResult],
    findings_rows: list[dict[str, str]],
    book_pages: int,
) -> str:
    """Render a deterministic Markdown QA summary preserving historical evidence boundaries."""
    overall_passed = all(r.passed for r in results)
    organic = compute_origin_metrics(findings_rows, "organic_production", page_count=4)
    seeded = compute_origin_metrics(findings_rows, "seeded_test", page_count=3)

    journal_res = next((r for r in results if r.name == "Agent Journal Analysis"), None)
    pdf_res = next((r for r in results if r.name == "Final PDF & Build Log Validation"), None)

    lines: list[str] = [
        "# RTLShield AI — Automated QA Summary",
        "",
        f"- **Overall Status:** `{'PASS' if overall_passed else 'FAIL'}` "
        f"({sum(1 for r in results if r.passed)}/{len(results)} automated checks passed)",
        "- **Scope Note:** Generated strictly from live repository checks and preserved evidence "
        "(`qa_evidence/qa_findings.csv`, `qa_evidence/build_verified.log`, "
        "`qa_evidence/agymesh_logs/journal.jsonl`). Historical QA reports remain untouched.",
        "",
        "## 1. Automated Verification Matrix",
        "",
        "| Check | Status | Summary | Warnings | Errors |",
        "|---|---|---|---|---|",
    ]
    for res in results:
        status = "PASS" if res.passed else "FAIL"
        lines.append(
            f"| {res.name} | `{status}` | {res.summary} | {len(res.warnings)} | {len(res.errors)} |"
        )

    lines.extend(
        [
            "",
            "## 2. Empirical Defect Registry (`qa_evidence/qa_findings.csv`)",
            "",
            "Following Chapter 5 & Chapter 6 weights (`Critical = 3.0`, `Major = 1.5`, `Minor = 0.5`, `lambda = 0.10`), "
            "`organic_production` and `seeded_test` findings are reported separately:",
            "",
            "| Origin | Baseline Pages | Total | Closed | Open | Critical | Major | Minor | Initial $D_w$ | Current $D_w$ | Current $Q$ |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
            (
                f"| `organic_production` | 4 | {organic['total']} | {organic['closed']} | {organic['open']} | "
                f"{organic['severity_counts'].get('Critical', 0)} | "
                f"{organic['severity_counts'].get('Major', 0)} | "
                f"{organic['severity_counts'].get('Minor', 0)} | "
                f"{organic['dw_initial']:.3f} | {organic['dw_current']:.3f} | {organic['q_current']:.2f} |"
            ),
            (
                f"| `seeded_test` | 3 | {seeded['total']} | {seeded['closed']} | {seeded['open']} | "
                f"{seeded['severity_counts'].get('Critical', 0)} | "
                f"{seeded['severity_counts'].get('Major', 0)} | "
                f"{seeded['severity_counts'].get('Minor', 0)} | "
                f"{seeded['dw_initial']:.3f} | {seeded['dw_current']:.3f} | {seeded['q_current']:.2f} |"
            ),
        ]
    )

    if pdf_res:
        book_info = pdf_res.metrics.get("book_pdf", {})
        log_info = pdf_res.metrics.get("build_log", {})
        lines.extend(
            [
                "",
                "## 3. Final Book & Build Log Snapshot",
                "",
                f"- **Compiled Book (`book/main.pdf`):** {book_pages} pages (AC-01 budget: 25-30), "
                f"Producer `{book_info.get('producer', 'unknown')}`",
                f"- **Prototype PDFs:** `prototype/main_proto.pdf` ({pdf_res.metrics.get('prototype_pdf_pages', 'n/a')} pages), "
                f"`prototype/error_test/error_test.pdf` ({pdf_res.metrics.get('error_test_pdf_pages', 'n/a')} pages)",
                f"- **Archived Build Log (`qa_evidence/build_verified.log`):** "
                f"fatal={log_info.get('fatal_error_count', 'n/a')}, "
                f"missing_glyphs={log_info.get('missing_char_count', 'n/a')}, "
                f"undefined_refs={log_info.get('undefined_ref_count', 'n/a')}, "
                f"overfull>6pt={log_info.get('severe_overfull_count', 'n/a')}",
            ]
        )

    if journal_res:
        jm = journal_res.metrics
        lines.extend(
            [
                "",
                "## 4. `agymesh` Communication Journal Metrics",
                "",
                f"- **Total Records:** {jm.get('total_records', 0)} "
                f"({jm.get('event_counts', {}).get('send', 0)} `send`, {jm.get('event_counts', {}).get('join', 0)} `join`)",
                f"- **Message Kinds:** `{jm.get('kind_counts', {})}`",
                f"- **Messages Sent by Agent:** `{jm.get('sender_counts', {})}`",
                f"- **Paired Replies:** {jm.get('paired_replies', 0)}/{jm.get('total_replies_with_ref', 0)}",
            ]
        )

    all_warnings = [(res.name, w) for res in results for w in res.warnings]
    all_errors = [(res.name, e) for res in results for e in res.errors]
    lines.extend(["", "## 5. Diagnostics (Warnings & Errors)", ""])
    if not all_warnings and not all_errors:
        lines.append("- None.")
    else:
        for check_name, err in all_errors:
            lines.append(f"- **ERROR ({check_name}):** {err}")
        for check_name, warn in all_warnings:
            lines.append(f"- **WARN ({check_name}):** {warn}")

    lines.append("")
    return "\n".join(lines)


def generate_qa_summary(
    repo_root: Path,
    output_path: Path | None = None,
    json_out: Path | None = None,
    all_docs: bool = True,
    include_prototype: bool = True,
    write_file_out: bool = True,
) -> tuple[bool, str, dict[str, Any]]:
    """Run checks, build summary Markdown + JSON payload, and optionally write to disk."""
    results = run_all_checks(
        repo_root,
        all_docs=all_docs,
        include_prototype=include_prototype,
        check_external=False,
    )
    findings_rows = load_qa_findings(repo_root / "qa_evidence" / "qa_findings.csv")

    pdf_res = next((r for r in results if r.name == "Final PDF & Build Log Validation"), None)
    book_pages = int(pdf_res.metrics.get("book_pdf", {}).get("page_count", 0)) if pdf_res else 0

    markdown = render_qa_summary_markdown(results, findings_rows, book_pages=book_pages)
    overall_passed = all(r.passed for r in results)

    payload: dict[str, Any] = {
        "overall_passed": overall_passed,
        "checks": [r.to_dict() for r in results],
        "findings": {
            "organic_production": compute_origin_metrics(findings_rows, "organic_production", page_count=4),
            "seeded_test": compute_origin_metrics(findings_rows, "seeded_test", page_count=3),
        },
    }

    target_md = output_path or (repo_root / "qa_evidence" / "automated_qa_summary.md")
    if write_file_out:
        target_md.parent.mkdir(parents=True, exist_ok=True)
        target_md.write_text(markdown, encoding="utf-8")
        if json_out is not None:
            json_out.parent.mkdir(parents=True, exist_ok=True)
            json_out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")

    return overall_passed, markdown, payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate RTLShield AI automated QA summary.")
    parser.add_argument("--root", type=Path, default=None, help="Repository root path.")
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Markdown summary output path (default: qa_evidence/automated_qa_summary.md).",
    )
    parser.add_argument("--json-out", type=Path, default=None, help="Optional JSON output path.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail if any check fails or if the existing summary file is out of date.",
    )
    args = parser.parse_args(argv)

    repo_root = (args.root or find_repo_root()).resolve()
    target_md = args.output or (repo_root / "qa_evidence" / "automated_qa_summary.md")
    passed, markdown, _ = generate_qa_summary(
        repo_root,
        output_path=target_md,
        json_out=args.json_out,
        write_file_out=not args.check,
    )

    if args.check:
        if not target_md.exists():
            print(f"[FAIL] Missing generated summary file: {target_md}")
            return 1
        existing = target_md.read_text(encoding="utf-8")
        if existing != markdown:
            print(f"[FAIL] {target_md} is out of date. Re-run scripts/generate_qa_summary.py.")
            return 1
        print(f"[PASS] {target_md.name} is up to date and all checks {'PASSED' if passed else 'FAILED'}.")
    else:
        print(f"[{'PASS' if passed else 'FAIL'}] Wrote automated QA summary to {target_md}")

    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
