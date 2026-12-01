#!/usr/bin/env python3
"""Validate Markdown relative links, images, anchors, and external URL syntax."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

if __package__ is None and str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from qa_common import CheckResult, find_repo_root, print_result

LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HEADING_PATTERN = re.compile(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$")
FORBIDDEN_LOCAL_PREFIXES = ("file://",)
WINDOWS_ABS_PATTERN = re.compile(r"^[A-Za-z]:[\\/]")

DEFAULT_DOCS = ["README.md"]
ALL_PROJECT_DOCS = [
    "README.md",
    "PRD.md",
    "TRD.md",
    "PLAN.md",
    "TODO.md",
    "prompts/README.md",
    "agymesh/README.md",
]


def _strip_fenced_code_blocks(text: str) -> str:
    """Replace fenced code blocks with blank lines to preserve line numbers."""
    lines: list[str] = []
    in_fence = False
    fence_char = ""
    for line in text.splitlines():
        stripped = line.lstrip()
        if not in_fence and (stripped.startswith("```") or stripped.startswith("~~~")):
            in_fence = True
            fence_char = stripped[:3]
            lines.append("")
            continue
        if in_fence:
            if stripped.startswith(fence_char):
                in_fence = False
                fence_char = ""
            lines.append("")
            continue
        lines.append(line)
    return "\n".join(lines)


def _slugify_heading(heading_text: str) -> str:
    """Approximate GitHub Markdown heading anchor slugification."""
    cleaned = re.sub(r"`([^`]*)`", r"\1", heading_text)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    cleaned = cleaned.strip().lower()
    cleaned = re.sub(r"[^\w\s-]", "", cleaned)
    return re.sub(r"\s+", "-", cleaned)


def _extract_heading_slugs(md_path: Path) -> set[str]:
    """Collect heading anchors from a Markdown file, handling duplicates."""
    content = _strip_fenced_code_blocks(md_path.read_text(encoding="utf-8"))
    counts: dict[str, int] = {}
    slugs: set[str] = set()
    for line in content.splitlines():
        m = HEADING_PATTERN.match(line)
        if not m:
            continue
        base = _slugify_heading(m.group(1))
        if not base:
            continue
        idx = counts.get(base, 0)
        counts[base] = idx + 1
        slugs.add(base if idx == 0 else f"{base}-{idx}")
    return slugs


def _clean_link_target(raw_target: str) -> str:
    """Strip optional title and angle brackets from a Markdown link target."""
    target = raw_target.strip()
    if target.startswith("<") and ">" in target:
        return target[1 : target.index(">")].strip()
    # Split optional Markdown link title: path "title" or path 'title'
    title_match = re.match(r'^(\S+)\s+["\'].*["\']$', target)
    return title_match.group(1) if title_match else target


def _probe_external_url(url: str, timeout: float = 5.0) -> str | None:
    """Return an error string if an external URL cannot be reached, else None."""
    for method in ("HEAD", "GET"):
        req = Request(url, method=method, headers={"User-Agent": "RTLShield-AI-LinkChecker/1.0"})
        try:
            with urlopen(req, timeout=timeout) as resp:
                if resp.status < 400:
                    return None
                return f"HTTP {resp.status}"
        except HTTPError as exc:
            if exc.code == 405 and method == "HEAD":
                continue
            return f"HTTP {exc.code}"
        except URLError as exc:
            return f"URL error: {exc.reason}"
    return None


def validate_markdown_links(
    repo_root: Path,
    doc_paths: list[Path] | None = None,
    check_external: bool = False,
) -> CheckResult:
    """Validate links in the given Markdown files (defaults to README.md)."""
    targets = doc_paths or [repo_root / rel for rel in DEFAULT_DOCS]
    errors: list[str] = []
    warnings: list[str] = []
    heading_cache: dict[Path, set[str]] = {}
    total_links = 0
    local_links = 0
    external_links = 0
    anchor_links = 0

    for md_path in targets:
        rel_doc = md_path.relative_to(repo_root) if md_path.is_relative_to(repo_root) else md_path
        if not md_path.exists():
            errors.append(f"Missing Markdown file: {rel_doc}")
            continue

        stripped_text = _strip_fenced_code_blocks(md_path.read_text(encoding="utf-8"))
        for lineno, line in enumerate(stripped_text.splitlines(), start=1):
            for match in LINK_PATTERN.finditer(line):
                target = _clean_link_target(match.group(1))
                total_links += 1
                if not target:
                    errors.append(f"{rel_doc}:{lineno}: Empty link target")
                    continue

                if target.lower().startswith(FORBIDDEN_LOCAL_PREFIXES) or WINDOWS_ABS_PATTERN.match(target):
                    errors.append(f"{rel_doc}:{lineno}: Forbidden local/absolute link '{target}'")
                    continue

                if target.startswith("mailto:"):
                    if "@" not in target:
                        errors.append(f"{rel_doc}:{lineno}: Malformed mailto link '{target}'")
                    continue

                if target.startswith(("http://", "https://")):
                    external_links += 1
                    parsed = urlsplit(target)
                    if not parsed.netloc:
                        errors.append(f"{rel_doc}:{lineno}: Malformed external URL '{target}'")
                    elif check_external:
                        err = _probe_external_url(target)
                        if err:
                            errors.append(f"{rel_doc}:{lineno}: External URL check failed for '{target}' ({err})")
                    continue

                if target.startswith("#"):
                    anchor_links += 1
                    slugs = heading_cache.setdefault(md_path, _extract_heading_slugs(md_path))
                    anchor = unquote(target[1:]).lower()
                    if anchor and anchor not in slugs:
                        warnings.append(f"{rel_doc}:{lineno}: Unmatched local anchor '{target}'")
                    continue

                # Relative filesystem path (with optional #anchor)
                local_links += 1
                path_part, _, frag = target.partition("#")
                resolved = (md_path.parent / unquote(path_part)).resolve()
                if not resolved.exists():
                    errors.append(f"{rel_doc}:{lineno}: Broken relative path '{target}'")
                    continue

                if not resolved.is_relative_to(repo_root.resolve()):
                    errors.append(f"{rel_doc}:{lineno}: Relative link escapes repository root '{target}'")
                    continue

                if frag and resolved.is_file() and resolved.suffix.lower() == ".md":
                    slugs = heading_cache.setdefault(resolved, _extract_heading_slugs(resolved))
                    if unquote(frag).lower() not in slugs:
                        warnings.append(f"{rel_doc}:{lineno}: Unmatched anchor '#{frag}' in '{path_part}'")

    passed = len(errors) == 0
    summary = (
        f"Checked {total_links} links across {len(targets)} file(s): "
        f"{local_links} local, {external_links} external, {anchor_links} anchors; "
        f"{len(errors)} error(s), {len(warnings)} warning(s)."
    )
    return CheckResult(
        name="README Link Validation",
        passed=passed,
        summary=summary,
        errors=errors,
        warnings=warnings,
        metrics={
            "files_checked": len(targets),
            "total_links": total_links,
            "local_links": local_links,
            "external_links": external_links,
            "anchor_links": anchor_links,
            "external_probed": check_external,
        },
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Markdown links in RTLShield AI.")
    parser.add_argument("--root", type=Path, default=None, help="Repository root path.")
    parser.add_argument("--all-docs", action="store_true", help="Validate all core Markdown documentation files.")
    parser.add_argument("--check-external", action="store_true", help="Perform live HTTP checks on external URLs.")
    parser.add_argument("--json", action="store_true", help="Output result as JSON.")
    args = parser.parse_args(argv)

    repo_root = (args.root or find_repo_root()).resolve()
    rel_list = ALL_PROJECT_DOCS if args.all_docs else DEFAULT_DOCS
    result = validate_markdown_links(
        repo_root,
        doc_paths=[repo_root / rel for rel in rel_list],
        check_external=args.check_external,
    )
    print_result(result, as_json=args.json)
    return 0 if result.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
