#!/usr/bin/env python3
"""Shared utilities and result structures for RTLShield AI QA automation."""

from __future__ import annotations

import csv
import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any


SEVERITY_WEIGHTS_BOOK: dict[str, float] = {
    "Critical": 3.0,
    "Major": 1.5,
    "Minor": 0.5,
}


@dataclass
class CheckResult:
    """Structured result emitted by each RTLShield AI QA validator."""

    name: str
    passed: bool
    summary: str
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    metrics: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        """Convert this check result to a JSON-serializable dictionary."""
        return asdict(self)


def find_repo_root(start: Path | None = None) -> Path:
    """Locate the RTLShield-AI repository root from a file or working path."""
    origin = (start or Path(__file__)).resolve()
    if origin.is_file():
        origin = origin.parent
    for candidate in (origin, *origin.parents):
        if (candidate / "book" / "main.tex").exists() and (candidate / "README.md").exists():
            return candidate
    return Path(__file__).resolve().parent.parent


def parse_yaml_frontmatter(markdown_text: str) -> dict[str, str]:
    """Extract top-level YAML frontmatter keys (including >-/| block scalars)."""
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", markdown_text, flags=re.DOTALL)
    if not match:
        return {}

    frontmatter: dict[str, str] = {}
    current_key: str | None = None
    block_lines: list[str] = []

    def _flush_block() -> None:
        nonlocal current_key, block_lines
        if current_key is not None:
            frontmatter[current_key] = " ".join(line.strip() for line in block_lines if line.strip())
            current_key = None
            block_lines = []

    for raw_line in match.group(1).splitlines():
        if current_key is not None:
            if raw_line.startswith((" ", "\t")) or not raw_line.strip():
                block_lines.append(raw_line)
                continue
            _flush_block()

        key_match = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", raw_line)
        if not key_match:
            continue
        key, val = key_match.group(1), key_match.group(2).strip()
        if val in (">-", ">", "|", "|-"):
            current_key = key
            block_lines = []
        else:
            frontmatter[key] = val.strip("'\"")

    _flush_block()
    return frontmatter


def load_qa_findings(csv_path: Path) -> list[dict[str, str]]:
    """Read qa_findings.csv rows safely with UTF-8 encoding."""
    if not csv_path.exists():
        return []
    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return [
            {k: (v or "").strip() for k, v in row.items()}
            for row in reader
            if any((v or "").strip() for v in row.values())
        ]


def print_result(result: CheckResult, as_json: bool = False) -> None:
    """Render a CheckResult to stdout as JSON or concise human-readable text."""
    if as_json:
        print(json.dumps(result.to_dict(), indent=2, ensure_ascii=False))
        return

    status = "PASS" if result.passed else "FAIL"
    print(f"[{status}] {result.name}: {result.summary}")
    for warn in result.warnings:
        print(f"  WARN: {warn}")
    for err in result.errors:
        print(f"  ERROR: {err}")
