#!/usr/bin/env python3
"""Deterministic Unicode, script-purity, and BiDi guardrail validation for LaTeX sources."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

if __package__ is None and str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from qa_common import CheckResult, find_repo_root, print_result

HEBREW_RE = re.compile(r"[\u0590-\u05FF]")
ARABIC_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]")
REPLACEMENT_CHAR = "\uFFFD"
RAW_BIDI_CONTROLS_RE = re.compile(r"[\u202A-\u202E\u2066-\u2069]")
RAW_URL_RE = re.compile(r"(?<!\\enurl)(?<!\\url)\\url\{")


def _strip_comments(text: str) -> str:
    """Strip unescaped LaTeX comments while keeping line indices intact."""
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", line) for line in text.splitlines())


def _find_macro_spans(text: str, macro_name: str) -> list[tuple[int, int, str]]:
    """Return (start, end, inner_content) for balanced \\macro_name{...} invocations."""
    spans: list[tuple[int, int, str]] = []
    pattern = re.compile(rf"\\{re.escape(macro_name)}\s*\{{")
    pos = 0
    while True:
        match = pattern.search(text, pos)
        if not match:
            break
        brace_start = match.end() - 1
        depth = 0
        idx = brace_start
        while idx < len(text):
            ch = text[idx]
            if ch == "\\" and idx + 1 < len(text):
                idx += 2
                continue
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0:
                    spans.append((match.start(), idx + 1, text[brace_start + 1 : idx]))
                    pos = idx + 1
                    break
            idx += 1
        else:
            pos = match.end()
    return spans


def _find_env_spans(text: str, env_name: str) -> list[tuple[int, int, str]]:
    """Return (start, end, body) for \\begin{env_name}...\\end{env_name} blocks."""
    pattern = re.compile(
        rf"\\begin\{{{re.escape(env_name)}\}}(.*?)\\end\{{{re.escape(env_name)}\}}",
        flags=re.DOTALL,
    )
    return [(m.start(), m.end(), m.group(1)) for m in pattern.finditer(text)]


def _mask_ranges(length: int, ranges: list[tuple[int, int]]) -> list[bool]:
    """Build a boolean mask marking character offsets belonging to any span."""
    mask = [False] * length
    for start, end in ranges:
        for i in range(max(0, start), min(length, end)):
            mask[i] = True
    return mask


def _line_number_at(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def _strip_nested_en(arabic_body: str) -> str:
    """Remove intentional \\en{...} blocks and LaTeX commands before scanning Arabic body."""
    cleaned = arabic_body
    for _, _, inner in reversed(_find_macro_spans(cleaned, "en")):
        cleaned = cleaned.replace(f"\\en{{{inner}}}", " ")
    # Remove LaTeX command names like \textbf, \en, etc.
    return re.sub(r"\\[A-Za-z@]+", " ", cleaned)


def validate_rtlshield_cls(cls_path: Path) -> tuple[list[str], list[str]]:
    """Verify rtlshield.cls configures babel BiDi, HarfBuzz Arabic, and isolation macros."""
    errors: list[str] = []
    if not cls_path.exists():
        return [f"Missing document class: {cls_path}"], []

    text = _strip_comments(cls_path.read_text(encoding="utf-8"))
    required_constructs = [
        ("babel bidi=basic", r"bidi=basic"),
        ("Hebrew main babel provider", r"\\babelprovide\[[^\]]*main[^\]]*\]\{hebrew\}"),
        ("English babel provider", r"\\babelprovide(?:\[[^\]]*\])?\{english\}"),
        ("Arabic babel provider", r"\\babelprovide(?:\[[^\]]*\])?\{arabic\}"),
        ("HarfBuzz Arabic shaping", r"Renderer=HarfBuzz"),
        ("Script=Arabic font option", r"Script=Arabic"),
        ("\\en isolation macro", r"\\DeclareRobustCommand\{\\en\}"),
        ("\\ar isolation macro", r"\\DeclareRobustCommand\{\\ar\}"),
        ("\\enurl isolation macro", r"\\DeclareRobustCommand\{\\enurl\}"),
        ("arabicsample environment", r"\\newenvironment\{arabicsample\}"),
        ("ltrcode environment", r"\\newtcolorbox\{ltrcode\}"),
    ]
    for label, pattern in required_constructs:
        if not re.search(pattern, text):
            errors.append(f"{cls_path.name}: Missing required configuration '{label}'")
    return errors, []


def validate_tex_file(tex_path: Path, rel_label: str) -> tuple[list[str], list[str], dict[str, int]]:
    """Run Unicode, Arabic script-purity, TikZ LTR guard, and BiDi checks on one .tex file."""
    errors: list[str] = []
    warnings: list[str] = []
    raw_text = tex_path.read_text(encoding="utf-8")
    text = _strip_comments(raw_text)

    if REPLACEMENT_CHAR in raw_text:
        errors.append(f"{rel_label}: Contains Unicode replacement character U+FFFD")
    for ctrl in RAW_BIDI_CONTROLS_RE.finditer(text):
        line = _line_number_at(text, ctrl.start())
        warnings.append(f"{rel_label}:{line}: Raw Unicode directional control U+{ord(ctrl.group(0)):04X}")

    ar_macro_spans = _find_macro_spans(text, "ar")
    ar_env_spans = _find_env_spans(text, "arabicsample")
    all_ar_spans = ar_macro_spans + ar_env_spans

    # 1. Script pollution check inside Arabic runs (DEF-INC-001 extension)
    for start, _, body in all_ar_spans:
        line = _line_number_at(text, start)
        if HEBREW_RE.search(body):
            errors.append(f"{rel_label}:{line}: Hebrew codepoints leaked inside Arabic context")
        stripped_ar = _strip_nested_en(body)
        if re.search(r"[A-Za-z]{2,}", stripped_ar):
            errors.append(f"{rel_label}:{line}: Unisolated Latin word inside Arabic context")

    # 2. Check for Arabic characters outside \ar{...} and arabicsample
    ar_mask = _mask_ranges(len(text), [(s, e) for s, e, _ in all_ar_spans])
    en_spans = _find_macro_spans(text, "en")
    en_mask = _mask_ranges(len(text), [(s, e) for s, e, _ in en_spans])

    arabic_lines_bare: set[int] = set()
    arabic_lines_in_en: set[int] = set()
    for match in ARABIC_RE.finditer(text):
        pos = match.start()
        if ar_mask[pos]:
            continue
        line = _line_number_at(text, pos)
        if en_mask[pos]:
            arabic_lines_in_en.add(line)
        else:
            arabic_lines_bare.add(line)

    for line in sorted(arabic_lines_bare):
        errors.append(f"{rel_label}:{line}: Bare Arabic character(s) outside \\ar{{...}} or arabicsample")
    for line in sorted(arabic_lines_in_en):
        warnings.append(
            f"{rel_label}:{line}: Arabic character(s) wrapped inside \\en{{...}} rather than \\ar{{...}}"
        )

    # 3. Check every tikzpicture is enclosed inside \begin{otherlanguage}{english}
    otherlang_en_spans = [
        (m.start(), m.end())
        for m in re.finditer(r"\\begin\{otherlanguage\}\{english\}.*?\\end\{otherlanguage\}", text, flags=re.DOTALL)
    ]
    otherlang_mask = _mask_ranges(len(text), otherlang_en_spans)
    tikz_envs = _find_env_spans(text, "tikzpicture")
    for start, _, _ in tikz_envs:
        if not otherlang_mask[start]:
            line = _line_number_at(text, start)
            errors.append(f"{rel_label}:{line}: Unguarded tikzpicture outside otherlanguage{{english}}")

    # 4. Check for bare \url{...} outside \en{...}, \enurl{...}, or otherlanguage{english}
    enurl_mask = _mask_ranges(len(text), [(s, e) for s, e, _ in _find_macro_spans(text, "enurl")])
    for match in re.finditer(r"\\url\{", text):
        pos = match.start()
        if not (en_mask[pos] or enurl_mask[pos] or otherlang_mask[pos]):
            line = _line_number_at(text, pos)
            errors.append(f"{rel_label}:{line}: Bare \\url{{...}} outside LTR wrapper")

    stats = {
        "ar_macros": len(ar_macro_spans),
        "arabicsample_envs": len(ar_env_spans),
        "en_macros": len(en_spans),
        "tikz_envs": len(tikz_envs),
    }
    return errors, warnings, stats


def validate_unicode_bidi(repo_root: Path, include_prototype: bool = False) -> CheckResult:
    """Validate Unicode, Arabic script purity, TikZ LTR guardrails, and BiDi hygiene."""
    errors: list[str] = []
    warnings: list[str] = []

    cls_errors, cls_warnings = validate_rtlshield_cls(repo_root / "book" / "rtlshield.cls")
    errors.extend(cls_errors)
    warnings.extend(cls_warnings)

    tex_files = sorted((repo_root / "book").rglob("*.tex"))
    if include_prototype:
        tex_files.extend(sorted((repo_root / "prototype").rglob("*.tex")))

    totals = {"ar_macros": 0, "arabicsample_envs": 0, "en_macros": 0, "tikz_envs": 0}
    for tex_path in tex_files:
        rel_label = str(tex_path.relative_to(repo_root)).replace("\\", "/")
        f_errors, f_warnings, stats = validate_tex_file(tex_path, rel_label)
        errors.extend(f_errors)
        warnings.extend(f_warnings)
        for key in totals:
            totals[key] += stats[key]

    passed = len(errors) == 0
    summary = (
        f"Scanned rtlshield.cls + {len(tex_files)} .tex files: "
        f"{totals['en_macros']} \\en{{}}, {totals['ar_macros']} \\ar{{}}, "
        f"{totals['arabicsample_envs']} arabicsample, {totals['tikz_envs']} tikzpicture; "
        f"{len(errors)} error(s), {len(warnings)} warning(s)."
    )
    return CheckResult(
        name="Unicode & BiDi Validation",
        passed=passed,
        summary=summary,
        errors=errors,
        warnings=warnings,
        metrics={
            "tex_files_scanned": len(tex_files),
            **totals,
        },
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Unicode and BiDi hygiene in RTLShield AI.")
    parser.add_argument("--root", type=Path, default=None, help="Repository root path.")
    parser.add_argument("--include-prototype", action="store_true", help="Also scan prototype/*.tex files.")
    parser.add_argument("--json", action="store_true", help="Output result as JSON.")
    args = parser.parse_args(argv)

    repo_root = (args.root or find_repo_root()).resolve()
    result = validate_unicode_bidi(repo_root, include_prototype=args.include_prototype)
    print_result(result, as_json=args.json)
    return 0 if result.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
