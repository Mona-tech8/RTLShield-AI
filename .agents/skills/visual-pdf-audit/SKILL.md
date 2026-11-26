---
name: visual-pdf-audit
description: >-
  Conducts a structured page-by-page visual inspection of compiled RTLShield AI
  PDFs covering page-count budget (25-30 pages), title page hierarchy, margins,
  Arabic cursive joining, BiDi punctuation, tables, equations, TikZ diagram
  orientation, and Python chart legibility. Use on prototype PDFs, error-test
  before/after PDFs, and final book release candidates.
---

# Visual PDF Inspection Audit (`visual-pdf-audit`)

Performs a thorough visual inspection of compiled PDF pages to catch rendering defects that text/log parsers alone cannot see (`AC-01`, `AC-02`, `AC-06`–`AC-10`).

## Boundaries & Tagging
- **Read-only on sources:** Inspect the rendered PDF (or page-rendered PNGs) and report exact page numbers and visual symptoms; never modify `.tex` or `.py` files directly.
- **Origin tagging:** Tag every defect as `seeded_test` (`prototype/error_test/`) or `organic_production` (`prototype/` and `book/`).

## Inputs
- Compiled PDF (`book/main.pdf`, `prototype/main_proto.pdf`, or `prototype/error_test/*.pdf`)
- Page count (via PDF viewer / `pdfinfo` / Python `pypdf`) and optional rendered page images (`docs/screenshots/` or temporary page renders)

## Step-by-Step Visual Inspection Checklist

### 1. Document Budget & Front/Back Matter (`book/main.pdf`)
- **Page Count (`AC-01`):** Confirm total pages are strictly **between 25 and 30 pages inclusive** (outside range → **Critical**).
- **Title Page (`AC-02`):** Verify balanced visual hierarchy and presence of Hebrew book title, subtitle, project name (`RTLShield AI`), group code (`zai-mona`), both students' full names & IDs, Assignment 02, Dr. Yoram Segal, Bar-Ilan University, and date.
- **Abstract & TOC (`AC-02`):** Verify Hebrew abstract (+ concise English summary block) sits cleanly on its page, and Table of Contents displays aligned RTL chapter titles, accurate page numbers, and zero `??` placeholders.
- **Bibliography:** Verify references render cleanly with proper RTL/LTR mixed line breaks and no overflowing URLs.

### 2. Page-by-Page Typography, Margins & Running Chrome (`AC-09`, `AC-10`)
Inspect **100% of pages** for:
- Consistent margins, headers, footers, and LTR page numbers (no collisions between chapter header text and page number).
- Zero visible margin overflow (text, URLs, code boxes, or tables sticking into outer/inner margins).
- Zero orphaned headings at page bottoms and zero awkward empty half-pages caused by bad float placement.
- Clean visual rendering of Hebrew RTL paragraphs, **connected Arabic cursive glyphs** (no disconnected letters or missing-glyph rectangles), and non-inverted parentheses around English terms.

### 3. Tables & Mathematical Equations (`AC-07`)
- **Tables:** Crisp `booktabs` horizontal rules, right-aligned Hebrew columns (RTL visual column order), balanced padding, no text clipping or narrow word-wrap collisions.
- **Equations:** Strictly LTR mathematical rendering (`D_w`, `Q`, `\rho_t`), crisp symbols, clean vertical spacing, and aligned equation numbers not colliding with formula width.

### 4. Original TikZ Block Diagram (`AC-08`)
- Verify arrows point in the exact logical workflow direction (`Master` → `Researcher`/`Writer` → `Detector` → `Fixer` → `Master`) with **zero RTL coordinate mirroring**.
- Verify every node label is centered, legible, unclipped, and free of line/arrow overlaps.

### 5. Python-Generated Chart(s) (`AC-06`)
- Verify high resolution (crisp vector PDF or >= 300 DPI), zero overlapping axis/legend/bar labels, legible font size relative to body text, and **zero backwards/LTR-reversed Hebrew text** inside the figure.
- Confirm the chart caption accurately describes the plotted dataset (explicitly labeled *"Prototype Pipeline Test"* in Phase 2 prototype, or real `organic_production` QA metrics in Chapter 6).

## Severity Rubric
- **Critical (weight 5):** Page count outside 25–30 (for final book), disconnected/tofu Arabic glyphs, inverted TikZ arrows, reversed Hebrew chart labels, clipped/unreadable tables or figures, missing mandatory title-page metadata.
- **Major (weight 2):** Visible margin overflow, overlapping text/labels in chart or diagram, orphaned chapter/section heading, broken header/footer alignment, excessive float gap.
- **Minor (weight 1):** Slight visual spacing imbalance, minor caption widow line, subtle alignment tweak.

## Required Output Format
Return a Markdown table matching `qa_evidence/qa_findings.csv`:
`| defect_id | error_origin | file_or_chapter | line_or_page | category | severity | evidence | recommended_fix |`

Use `category` values: `page_budget`, `frontmatter_visual`, `margin_clipping`, `arabic_visual`, `table_math_visual`, `tikz_visual`, or `chart_visual`.

## Validation & Skill Evolution
- After `fixer` resolves visual defects, re-inspect every affected page (and adjacent pages for pagination ripple effects) before signing off.
- If a visual defect class recurs (e.g., specific float/table wrapping or chart label crowding), add an explicit check to this `SKILL.md` and log the refinement in `qa_evidence/skills_evolution.md`.
