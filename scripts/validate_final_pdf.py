#!/usr/bin/env python3
"""Validate compiled RTLShield AI PDFs and archived LuaLaTeX build logs."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from pypdf import PdfReader

if __package__ is None and str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from qa_common import CheckResult, find_repo_root, print_result

OVERFULL_HBOX_PATTERN = re.compile(r"Overfull \\hbox \(([0-9]+(?:\.[0-9]+)?)pt too wide\)")
OUTPUT_PAGES_PATTERN = re.compile(r"Output written on (\S+) \((\d+) pages?")


def inspect_latex_log(log_path: Path) -> dict[str, object]:
    """Parse a LuaLaTeX build log for engine, fatal errors, glyphs, citations, and overfull boxes."""
    if not log_path.exists():
        return {"exists": False, "errors": [f"Missing build log: {log_path}"]}

    text = log_path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    first_lines = "\n".join(lines[:10])
    is_luatex = "LuaHBTeX" in first_lines or "LuaTeX" in first_lines

    fatal_errors = [line for line in lines if line.startswith("! ") or "Emergency stop" in line or "Fatal error" in line]
    missing_chars = [line for line in lines if "Missing character:" in line]
    font_errors = [line for line in lines if "not loadable" in line or "luaotfload | error" in line]
    undefined_refs = [line for line in lines if re.search(r"LaTeX Warning: (Reference|Citation) .* undefined", line)]
    rerun_biber = [line for line in lines if "Package biblatex Warning: Please (re)run Biber" in line]

    overfull_pts = [float(m.group(1)) for m in OVERFULL_HBOX_PATTERN.finditer(text)]
    severe_overfull = [pt for pt in overfull_pts if pt > 6.0]

    out_match = OUTPUT_PAGES_PATTERN.search(text)
    logged_pages = int(out_match.group(2)) if out_match else None

    errors: list[str] = []
    if not is_luatex:
        errors.append(f"{log_path.name}: Not a LuaTeX/LuaHBTeX build log")
    if fatal_errors:
        errors.append(f"{log_path.name}: Found {len(fatal_errors)} fatal LaTeX error(s)")
    if missing_chars:
        errors.append(f"{log_path.name}: Found {len(missing_chars)} missing character warning(s)")
    if font_errors:
        errors.append(f"{log_path.name}: Found {len(font_errors)} font loadability error(s)")
    if undefined_refs:
        errors.append(f"{log_path.name}: Found {len(undefined_refs)} undefined reference/citation warning(s)")
    if rerun_biber:
        errors.append(f"{log_path.name}: Biber re-run requested")
    if severe_overfull:
        errors.append(f"{log_path.name}: Found {len(severe_overfull)} Overfull \\hbox > 6pt ({severe_overfull})")

    return {
        "exists": True,
        "is_luatex": is_luatex,
        "fatal_error_count": len(fatal_errors),
        "missing_char_count": len(missing_chars),
        "font_error_count": len(font_errors),
        "undefined_ref_count": len(undefined_refs),
        "overfull_hbox_count": len(overfull_pts),
        "severe_overfull_count": len(severe_overfull),
        "logged_pages": logged_pages,
        "errors": errors,
    }


def validate_pdf_document(
    pdf_path: Path,
    min_pages: int,
    max_pages: int,
    require_markers: list[str] | None = None,
    check_luatex_producer: bool = True,
) -> dict[str, object]:
    """Validate page bounds, metadata, and extracted text on a PDF file."""
    errors: list[str] = []
    if not pdf_path.exists():
        return {"exists": False, "errors": [f"Missing PDF file: {pdf_path}"]}

    size_bytes = pdf_path.stat().st_size
    if size_bytes == 0:
        return {"exists": True, "size_bytes": 0, "errors": [f"Empty PDF file: {pdf_path}"]}

    try:
        reader = PdfReader(str(pdf_path))
        page_count = len(reader.pages)
        metadata = {str(k): str(v) for k, v in (reader.metadata or {}).items()}
        extracted_pages = [(page.extract_text() or "") for page in reader.pages]
    except Exception as exc:  # pragma: no cover - defensive guard for corrupt PDFs
        return {"exists": True, "size_bytes": size_bytes, "errors": [f"Failed reading PDF {pdf_path}: {exc}"]}

    if not (min_pages <= page_count <= max_pages):
        errors.append(f"{pdf_path.name}: Page count {page_count} outside expected range [{min_pages}, {max_pages}]")

    producer = metadata.get("/Producer", "")
    banner = metadata.get("/PTEX.FullBanner", "")
    if check_luatex_producer and ("LuaTeX" not in producer and "LuaHBTeX" not in banner):
        errors.append(f"{pdf_path.name}: Producer/banner is not LuaTeX/LuaHBTeX (Producer='{producer}')")

    full_text = "\n".join(extracted_pages)
    normalized_text = full_text.replace("\xad", "-")
    if not normalized_text.strip():
        errors.append(f"{pdf_path.name}: Extracted text is empty across all {page_count} pages")

    for marker in require_markers or []:
        if marker not in normalized_text:
            errors.append(f"{pdf_path.name}: Missing expected marker '{marker}' in extracted text")

    if "??" in normalized_text:
        errors.append(f"{pdf_path.name}: Found unresolved '??' placeholder in extracted PDF text")

    non_empty_pages = sum(1 for txt in extracted_pages if txt.strip())
    return {
        "exists": True,
        "size_bytes": size_bytes,
        "page_count": page_count,
        "non_empty_pages": non_empty_pages,
        "producer": producer,
        "banner": banner,
        "errors": errors,
    }


def validate_final_pdf(
    repo_root: Path,
    pdf_path: Path | None = None,
    log_path: Path | None = None,
    min_pages: int = 25,
    max_pages: int = 30,
) -> CheckResult:
    """Validate book/main.pdf, auxiliary prototype PDFs, and qa_evidence/build_verified.log."""
    target_pdf = pdf_path or (repo_root / "book" / "main.pdf")
    target_log = log_path or (repo_root / "qa_evidence" / "build_verified.log")

    errors: list[str] = []
    warnings: list[str] = []

    book_info = validate_pdf_document(
        target_pdf,
        min_pages=min_pages,
        max_pages=max_pages,
        require_markers=["RTLShield AI", "zai-mona"],
        check_luatex_producer=True,
    )
    errors.extend(book_info.get("errors", []))  # type: ignore[arg-type]

    log_info = inspect_latex_log(target_log)
    errors.extend(log_info.get("errors", []))  # type: ignore[arg-type]

    if (
        book_info.get("page_count") is not None
        and log_info.get("logged_pages") is not None
        and book_info["page_count"] != log_info["logged_pages"]
    ):
        errors.append(
            f"Page count mismatch between {target_pdf.name} ({book_info['page_count']}) "
            f"and {target_log.name} ({log_info['logged_pages']})"
        )

    # Secondary check on prototype and seeded test PDFs when running against the repository
    proto_pdf = repo_root / "prototype" / "main_proto.pdf"
    seed_pdf = repo_root / "prototype" / "error_test" / "error_test.pdf"
    proto_pages = None
    seed_pages = None
    if pdf_path is None:
        if proto_pdf.exists():
            proto_info = validate_pdf_document(proto_pdf, min_pages=4, max_pages=10)
            proto_pages = proto_info.get("page_count")
            errors.extend(proto_info.get("errors", []))  # type: ignore[arg-type]
        if seed_pdf.exists():
            seed_info = validate_pdf_document(seed_pdf, min_pages=1, max_pages=5)
            seed_pages = seed_info.get("page_count")
            errors.extend(seed_info.get("errors", []))  # type: ignore[arg-type]

    passed = len(errors) == 0
    page_count = book_info.get("page_count", 0)
    summary = (
        f"{target_pdf.name}: {page_count} pages (budget {min_pages}-{max_pages}), "
        f"producer={book_info.get('producer', 'unknown')}; "
        f"log fatal={log_info.get('fatal_error_count', 'n/a')}, "
        f"missing_glyphs={log_info.get('missing_char_count', 'n/a')}, "
        f"overfull>6pt={log_info.get('severe_overfull_count', 'n/a')}."
    )
    return CheckResult(
        name="Final PDF & Build Log Validation",
        passed=passed,
        summary=summary,
        errors=errors,
        warnings=warnings,
        metrics={
            "book_pdf": book_info,
            "build_log": log_info,
            "prototype_pdf_pages": proto_pages,
            "error_test_pdf_pages": seed_pages,
        },
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate final RTLShield AI PDF and build log.")
    parser.add_argument("--root", type=Path, default=None, help="Repository root path.")
    parser.add_argument("--pdf", type=Path, default=None, help="Override path to main PDF.")
    parser.add_argument("--log", type=Path, default=None, help="Override path to LuaLaTeX build log.")
    parser.add_argument("--min-pages", type=int, default=25, help="Minimum allowed pages (default: 25).")
    parser.add_argument("--max-pages", type=int, default=30, help="Maximum allowed pages (default: 30).")
    parser.add_argument("--json", action="store_true", help="Output result as JSON.")
    args = parser.parse_args(argv)

    repo_root = (args.root or find_repo_root()).resolve()
    result = validate_final_pdf(
        repo_root,
        pdf_path=args.pdf,
        log_path=args.log,
        min_pages=args.min_pages,
        max_pages=args.max_pages,
    )
    print_result(result, as_json=args.json)
    return 0 if result.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
