#!/usr/bin/env python3
"""Verify RTLShield AI repository structure, skill metadata, and LaTeX/Bib cross-references."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

if __package__ is None and str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from qa_common import CheckResult, find_repo_root, load_qa_findings, parse_yaml_frontmatter, print_result

REQUIRED_FILES = [
    "README.md",
    "PRD.md",
    "TRD.md",
    "PLAN.md",
    "TODO.md",
    ".gitignore",
    "book/main.tex",
    "book/main.pdf",
    "book/rtlshield.cls",
    "book/frontmatter/titlepage.tex",
    "book/frontmatter/abstract.tex",
    "book/chapters/ch01_introduction.tex",
    "book/chapters/ch02_bidi_typography.tex",
    "book/chapters/ch03_lualatex_architecture.tex",
    "book/chapters/ch04_multi_agent_architecture.tex",
    "book/chapters/ch05_qa_skills_metrics.tex",
    "book/chapters/ch06_empirical_evaluation.tex",
    "book/chapters/ch07_conclusions.tex",
    "book/figures/tikz_architecture.tex",
    "book/figures/generated/dashboard_qa_metrics.pdf",
    "book/figures/generated/bidi_error_lab.pdf",
    "book/figures/generated/agent_black_box_timeline.pdf",
    "book/figures/generated/can_you_spot_the_bug.pdf",
    "book/bibliography/references.bib",
    "prototype/main_proto.tex",
    "prototype/ch_proto_sample.tex",
    "prototype/proto_refs.bib",
    "prototype/main_proto.pdf",
    "prototype/figures/proto_chart.pdf",
    "prototype/error_test/error_test.tex",
    "prototype/error_test/error_test_refs.bib",
    "prototype/error_test/error_test.pdf",
    "scripts/gen_proto_chart.py",
    "scripts/generate_publication_figures.py",
    "agents/master.md",
    "agents/researcher.md",
    "agents/writer.md",
    "agents/detector.md",
    "agents/fixer.md",
    "agymesh/team.json",
    "agymesh/config/setup.json",
    "agymesh/config/rate_limits.json",
    "agymesh/README.md",
    "agymesh/master/AGY.md",
    "agymesh/researcher/AGY.md",
    "agymesh/writer/AGY.md",
    "agymesh/detector/AGY.md",
    "agymesh/fixer/AGY.md",
    "prompts/README.md",
    "prompts/rtlshield_original_prompts_verbatim.txt",
    "qa_evidence/build_verified.log",
    "qa_evidence/qa_findings.csv",
    "qa_evidence/agymesh_logs/journal.jsonl",
    "qa_evidence/seeded_error_test_qa_report.md",
    "qa_evidence/prototype_post_fix_qa_report.md",
    "qa_evidence/final_freeze_p11.png",
    "qa_evidence/final_freeze_p17.png",
    "qa_evidence/final_freeze_p23.png",
]

REQUIRED_SKILLS = [
    "bidi-typography-qa",
    "citation-verifier",
    "latex-build-layout-qa",
    "trilingual-terminology-qa",
    "visual-pdf-audit",
]

INPUT_PATTERN = re.compile(r"\\(?:input|include)\{([^}]+)\}")
CITE_PATTERN = re.compile(r"\\(?:cite|parencite|textcite|autocite|footcite)\*?(?:\[[^\]]*\])*\{([^}]+)\}")
BIB_KEY_PATTERN = re.compile(r"@\w+\s*\{\s*([^,\s]+)\s*,")


def _strip_latex_comments(text: str) -> str:
    """Remove unescaped LaTeX line comments while preserving line count."""
    cleaned: list[str] = []
    for line in text.splitlines():
        cleaned.append(re.sub(r"(?<!\\)%.*$", "", line))
    return "\n".join(cleaned)


def _extract_bib_keys(bib_path: Path) -> set[str]:
    """Return all BibLaTeX entry keys defined in a .bib file."""
    return set(BIB_KEY_PATTERN.findall(bib_path.read_text(encoding="utf-8")))


def verify_project_structure(repo_root: Path) -> CheckResult:
    """Verify repository structure, skill frontmatter, main.tex inputs, and citations."""
    errors: list[str] = []
    warnings: list[str] = []

    missing_files = [rel for rel in REQUIRED_FILES if not (repo_root / rel).exists()]
    for rel in missing_files:
        errors.append(f"Missing required artifact: {rel}")

    # Validate Antigravity QA Skills under .agents/skills/
    verified_skills = 0
    for skill_name in REQUIRED_SKILLS:
        skill_md = repo_root / ".agents" / "skills" / skill_name / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"Missing QA skill file: .agents/skills/{skill_name}/SKILL.md")
            continue
        fm = parse_yaml_frontmatter(skill_md.read_text(encoding="utf-8"))
        if fm.get("name") != skill_name:
            errors.append(
                f"Skill frontmatter name mismatch in {skill_md.relative_to(repo_root)}: "
                f"expected '{skill_name}', got '{fm.get('name', '')}'"
            )
            continue
        if not fm.get("description"):
            errors.append(f"Skill frontmatter missing description in {skill_md.relative_to(repo_root)}")
            continue
        verified_skills += 1

    # Verify agymesh/team.json declares all 5 expected agents
    team_json_path = repo_root / "agymesh" / "team.json"
    team_agents: list[str] = []
    if team_json_path.exists():
        try:
            team_data = json.loads(team_json_path.read_text(encoding="utf-8"))
            master_name = team_data.get("master", {}).get("name")
            if master_name:
                team_agents.append(master_name)
            for item in team_data.get("agents", []):
                if item.get("name"):
                    team_agents.append(item["name"])
            expected_agents = {"master", "researcher", "writer", "detector", "fixer"}
            if set(team_agents) != expected_agents:
                errors.append(
                    f"agymesh/team.json agent mismatch: expected {sorted(expected_agents)}, "
                    f"got {sorted(team_agents)}"
                )
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in agymesh/team.json: {exc}")

    # Verify book/main.tex \input targets exist
    main_tex = repo_root / "book" / "main.tex"
    resolved_inputs = 0
    if main_tex.exists():
        main_content = _strip_latex_comments(main_tex.read_text(encoding="utf-8"))
        for target in INPUT_PATTERN.findall(main_content):
            rel_tex = target if target.endswith(".tex") else f"{target}.tex"
            if not (repo_root / "book" / rel_tex).exists():
                errors.append(f"book/main.tex references missing input: book/{rel_tex}")
            else:
                resolved_inputs += 1

    # Verify book/ citations resolve against book/bibliography/references.bib
    bib_path = repo_root / "book" / "bibliography" / "references.bib"
    bib_keys: set[str] = _extract_bib_keys(bib_path) if bib_path.exists() else set()
    cited_keys: set[str] = set()
    if bib_keys:
        for tex_path in sorted((repo_root / "book").rglob("*.tex")):
            tex_clean = _strip_latex_comments(tex_path.read_text(encoding="utf-8"))
            for group in CITE_PATTERN.findall(tex_clean):
                for key in (part.strip() for part in group.split(",") if part.strip()):
                    cited_keys.add(key)
                    if key not in bib_keys:
                        errors.append(
                            f"Undefined citation key '{key}' in {tex_path.relative_to(repo_root)}"
                        )
        unused_keys = sorted(bib_keys - cited_keys)
        if unused_keys:
            warnings.append(f"Uncited entries in references.bib: {', '.join(unused_keys)}")

    # Verify qa_findings.csv segregates organic_production and seeded_test
    findings = load_qa_findings(repo_root / "qa_evidence" / "qa_findings.csv")
    origins = {row.get("error_origin", "") for row in findings}
    if findings and origins != {"organic_production", "seeded_test"}:
        errors.append(
            f"Unexpected error_origin set in qa_findings.csv: {sorted(origins)} "
            "(expected ['organic_production', 'seeded_test'])"
        )

    passed = len(errors) == 0
    summary = (
        f"Verified {len(REQUIRED_FILES) - len(missing_files)}/{len(REQUIRED_FILES)} required files, "
        f"{verified_skills}/{len(REQUIRED_SKILLS)} QA skills, {resolved_inputs} main.tex inputs, "
        f"{len(cited_keys)}/{len(bib_keys)} cited BibLaTeX keys; {len(errors)} error(s)."
    )
    return CheckResult(
        name="Project Structure Verification",
        passed=passed,
        summary=summary,
        errors=errors,
        warnings=warnings,
        metrics={
            "required_files_present": len(REQUIRED_FILES) - len(missing_files),
            "required_files_total": len(REQUIRED_FILES),
            "skills_verified": verified_skills,
            "team_agents": sorted(team_agents),
            "main_inputs_resolved": resolved_inputs,
            "bib_keys_defined": len(bib_keys),
            "bib_keys_cited": len(cited_keys),
            "qa_findings_rows": len(findings),
        },
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify RTLShield AI project structure.")
    parser.add_argument("--root", type=Path, default=None, help="Repository root path.")
    parser.add_argument("--json", action="store_true", help="Output result as JSON.")
    args = parser.parse_args(argv)

    repo_root = (args.root or find_repo_root()).resolve()
    result = verify_project_structure(repo_root)
    print_result(result, as_json=args.json)
    return 0 if result.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
