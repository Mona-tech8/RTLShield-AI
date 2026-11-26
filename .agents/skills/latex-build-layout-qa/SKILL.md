---
name: latex-build-layout-qa
description: >-
  Audits LuaLaTeX and Biber build logs plus modular LaTeX structure for fatal
  errors, missing glyphs, undefined references or citations, overfull hboxes,
  float placement anomalies, and orphaned headings. Use after every prototype
  or book compilation and before approving any chapter or release gate.
---

# LuaLaTeX Build & Layout Hygiene QA (`latex-build-layout-qa`)

Performs deterministic log and structural verification of LuaLaTeX + Biber builds for RTLShield AI.

## Boundaries & Tagging
- **Read-only on sources:** Inspect `.log`, `.blg`, `.tex`, and `.cls` files without modifying book sources.
- **Origin tagging:** Tag every defect as `seeded_test` (`prototype/error_test/`) or `organic_production` (`prototype/` main build and `book/`).

## Inputs
- Main `.log` (LuaLaTeX) and `.blg` (Biber) files from a clean 4-step build (`lualatex` → `biber` → `lualatex` → `lualatex`)
- `book/main.tex` (or `prototype/main_proto.tex`), `book/rtlshield.cls`, and included chapter `.tex` files
- Optional helper script (when created in `T-106`): `scripts/check_latex_log.py`

## Step-by-Step Checks

### 1. Clean Compilation & Engine Verification
- Confirm the `.log` header shows **LuaHBTeX / LuaLaTeX** (reject accidental `pdfTeX` or `XeTeX` builds — **Critical**).
- Scan `.log` for fatal LaTeX errors (`! `, `Emergency stop`, `Fatal error`) — must be **0** (**Critical**).
- Scan `.blg` for Biber `ERROR` lines — must be **0** (**Critical**).

### 2. Missing Glyphs & Font Fallbacks
- Search `.log` for `Missing character:` or `Font ... not loadable` or `luaotfload` errors.
- Any missing Hebrew, Arabic, Latin, or mathematical symbol glyph is **Critical** (renders as blank space or tofu box in PDF).

### 3. Undefined References, Citations & Labels
- Search `.log` for:
  - `LaTeX Warning: Reference .* undefined` (`??` in PDF)
  - `LaTeX Warning: Citation .* undefined`
  - `LaTeX Warning: There were multiply-defined labels`
  - `Package biblatex Warning: Please (re)run Biber`
- Any unresolved reference or citation after the full build pass is **Critical**.

### 4. Overfull / Underfull Boxes & Margin Overflow
- Extract every `Overfull \hbox (<X>pt too wide)` and `Overfull \vbox` from `.log`:
  - `> 15pt` too wide → **Critical** (visible margin collision/clipping)
  - `> 6pt` and `<= 15pt` too wide → **Major** (violates `AC-10`)
  - `<= 6pt` too wide → **Minor** (log if visibly ragged)
- Check for `Underfull \vbox` / `badness 10000` indicating severe vertical gaps around floats or tables (**Minor** or **Major** if leaving > 35% empty page unexpectedly).

### 5. Modular Architecture & Structural Checks (`book/` production builds)
- Confirm `book/main.tex` uses `\documentclass{rtlshield}` (`book/rtlshield.cls`).
- Confirm every chapter lives in its own separate `.tex` file under `book/chapters/` and is included cleanly via `\include` or `\input`.
- Check for orphaned section headings (heading at page bottom without body text) and verify all figures/tables/equations carry `\label{...}` and are referenced via `\ref{...}` / `\eqref{...}`.

## Severity Rubric
- **Critical (weight 5):** Compilation failure, non-LuaLaTeX engine, missing glyphs, undefined references/citations (`??`), overfull `\hbox` > 15pt, missing custom `.cls`.
- **Major (weight 2):** Overfull `\hbox` between 6pt and 15pt, multiply-defined labels, unreferenced figures/tables/equations, Biber warnings affecting output.
- **Minor (weight 1):** Overfull `\hbox` <= 6pt, non-fatal package deprecation warnings, minor float drift.

## Required Output Format
Return a Markdown table matching `qa_evidence/qa_findings.csv`:
`| defect_id | error_origin | file_or_chapter | line_or_page | category | severity | evidence | recommended_fix |`

Use `category` values: `build_error`, `missing_glyph`, `undefined_ref`, `overfull_box`, or `structure_layout`.

## Validation & Skill Evolution
- Re-run this check after every Fixer patch on a fresh build log to verify 0 Critical/Major defects.
- If a recurring LuaLaTeX/Biber warning pattern is missed, add its exact regex/signature to this `SKILL.md` (and `scripts/check_latex_log.py`) and log the update in `qa_evidence/skills_evolution.md`.
