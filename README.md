# RTLShield AI: Robust Bidirectional Typography & Autonomous Multi-Agent QA for LuaLaTeX

[![Bar-Ilan University](https://img.shields.io/badge/Bar--Ilan%20University-Dept.%20of%20Management-1B365D.svg)](https://www.biu.ac.il/)
[![Course](https://img.shields.io/badge/Course-Generative%20AI-0D9488.svg)](https://github.com/DrYoramSegal/agy-multi-agent-mesh)
[![Engine](https://img.shields.io/badge/Engine-LuaLaTeX%20%2B%20HarfBuzz-blue.svg)](https://luatex.org/)
[![Mesh](https://img.shields.io/badge/agymesh-5%20Agents%20Active-D97706.svg)](./agymesh/)
[![QA Status](https://img.shields.io/badge/Detector%20QA-100%25%20Verified-0D9488.svg)](./qa_evidence/)

> **Group Code:** `zai-mona`  
> **Course:** Generative Artificial Intelligence (בינה מלאכותית יוצרת), Bar-Ilan University, Dept. of Management  
> **Academic Advisor:** Dr. Yoram Segal  
> **Core Theme:** *"RTLShield AI — From Chaos to Clarity"*  
> **Deliverable:** 27-page Hebrew academic book ([`book/main.pdf`](./book/main.pdf)) compiled with LuaLaTeX and Biber.  
> **Official Repository:** [https://github.com/Mona-tech8/RTLShield-AI](https://github.com/Mona-tech8/RTLShield-AI)

---

## 1. Overview & Visual Editorial Highlights

**RTLShield AI** addresses the complex challenges of bidirectional (BiDi) typesetting in academic publishing, where right-to-left (RTL) Hebrew and Arabic prose intertwine with left-to-right (LTR) English citations, URLs, code snippets, mathematical formulas, and TikZ architecture diagrams.

Our project introduces **"The Book That Audits Itself"**, featuring:
- **Two-Column BiDi Error Lab:** Side-by-side diagnostic cards comparing corrupted BiDi runs with isolated LTR and HarfBuzz-shaped corrections.
- **Reader Challenge ("Can You Spot the Bug?"):** Forensic examination of trailing period inversion (`DEF-PROTO-001`) and Arabic font boundary failure (`DEF-INC-001`).
- **Agent Black Box Communication Timeline:** Full-page visual mapping of genuine `agymesh` peer-to-peer event transactions.
- **Empirical Multi-Agent Mesh:** Five specialized AGY mesh agents working over peer-to-peer JSON-RPC.
- **Reproducible Self-Audit Panel:** Live verification matrix confirming 0 fatal errors, 0 missing glyphs, and exact page budget compliance.

### Team Collaboration & Shared-Device Workflow

We collaborated on the RTLShield AI project through Zoom meetings and shared working sessions, using a single laptop and GitHub account to manage and publish the project.

As a result, the Git commit history reflects our shared development environment rather than separate GitHub contributions from each student.

Both team members are responsible for understanding the complete project and will be prepared to explain its implementation, technical decisions, and results during the course examination.

---

## 2. Quick Start Guide

### 2.1 How to Open the Book

The compiled 27-page book is committed directly in the repository so you can read it without installing TeX first:
- **On GitHub:** Open [`book/main.pdf`](./book/main.pdf) directly in your browser.
- **Locally on Windows (PowerShell):**
  ```powershell
  Invoke-Item book\main.pdf
  ```
- **Additional Pre-Compiled PDFs:**
  - Phase 2 prototype build: [`prototype/main_proto.pdf`](./prototype/main_proto.pdf)
  - Post-fix seeded defect test build: [`prototype/error_test/error_test.pdf`](./prototype/error_test/error_test.pdf)

### 2.2 Locating Source Files

| Directory / File | Purpose |
|---|---|
| [`book/main.tex`](./book/main.tex) | Master LaTeX driver (`\frontmatter`, `\tableofcontents`, `\mainmatter`, `\backmatter`). |
| [`book/rtlshield.cls`](./book/rtlshield.cls) | Custom LuaLaTeX document class defining page geometry, `babel` (`hebrew` main, `english`, `arabic`), `fontspec`/HarfBuzz fonts, `xurl`/`hyperref`, and macros (`\en`, `\ar`, `\enurl`, `arabicsample`, `ltrcode`, `promptbox`, `qafinding`). |
| [`book/frontmatter/`](./book/frontmatter/) | Title page with TikZ cover motif ([`titlepage.tex`](./book/frontmatter/titlepage.tex)) and abstract ([`abstract.tex`](./book/frontmatter/abstract.tex)). |
| [`book/chapters/`](./book/chapters/) | Seven modular Hebrew chapters (`ch01_introduction.tex` through `ch07_conclusions.tex`). |
| [`book/bibliography/references.bib`](./book/bibliography/references.bib) | Verified BibLaTeX database (8 primary sources). |
| [`book/figures/`](./book/figures/) | Original TikZ architecture diagram ([`tikz_architecture.tex`](./book/figures/tikz_architecture.tex)) and generated charts in [`book/figures/generated/`](./book/figures/generated/). |
| [`prototype/`](./prototype/) | Phase 2 vertical-slice prototype ([`main_proto.tex`](./prototype/main_proto.tex), [`ch_proto_sample.tex`](./prototype/ch_proto_sample.tex), [`proto_refs.bib`](./prototype/proto_refs.bib)) and seeded error fixture ([`prototype/error_test/`](./prototype/error_test/)). |
| [`scripts/`](./scripts/) | Python figure generators ([`gen_proto_chart.py`](./scripts/gen_proto_chart.py), [`generate_publication_figures.py`](./scripts/generate_publication_figures.py)) and automated QA validators ([`run_qa_checks.py`](./scripts/run_qa_checks.py), [`generate_qa_summary.py`](./scripts/generate_qa_summary.py), [`validate_readme_links.py`](./scripts/validate_readme_links.py), [`verify_project_structure.py`](./scripts/verify_project_structure.py), [`validate_final_pdf.py`](./scripts/validate_final_pdf.py), [`analyze_agent_journal.py`](./scripts/analyze_agent_journal.py), [`validate_unicode_bidi.py`](./scripts/validate_unicode_bidi.py)). |
| [`tests/`](./tests/) | Automated `pytest` unit and repository integration suite covering all QA validators ([`requirements-qa.txt`](./requirements-qa.txt)). |
| [`.github/`](./.github/) | GitHub Actions CI workflow ([`qa-automation.yml`](./.github/workflows/qa-automation.yml)) and RTL bug report issue template ([`rtl-bug-report.yml`](./.github/ISSUE_TEMPLATE/rtl-bug-report.yml)). |
| [`agents/`](./agents/) & [`agymesh/`](./agymesh/) | Five role charters (`master.md`, `researcher.md`, `writer.md`, `detector.md`, `fixer.md`) and `agymesh` hub/team configuration ([`agymesh/team.json`](./agymesh/team.json), [`agymesh/config/setup.json`](./agymesh/config/setup.json), [`agymesh/README.md`](./agymesh/README.md)). |
| [`.agents/skills/`](./.agents/skills/) | Five Antigravity QA skill specifications (`bidi-typography-qa`, `citation-verifier`, `latex-build-layout-qa`, `trilingual-terminology-qa`, `visual-pdf-audit`). |
| [`qa_evidence/`](./qa_evidence/) | Preserved build logs ([`build_verified.log`](./qa_evidence/build_verified.log)), defect registry ([`qa_findings.csv`](./qa_evidence/qa_findings.csv)), historical QA reports, automated summary ([`automated_qa_summary.md`](./qa_evidence/automated_qa_summary.md)), before/after snapshots, and `agymesh` logs ([`qa_evidence/agymesh_logs/journal.jsonl`](./qa_evidence/agymesh_logs/journal.jsonl)). |
| [`prompts/`](./prompts/) | Verbatim original prompts ([`rtlshield_original_prompts_verbatim.txt`](./prompts/rtlshield_original_prompts_verbatim.txt)) and archive notes ([`prompts/README.md`](./prompts/README.md)). |

### 2.3 Running Existing Tests & Automated QA Verification

This repository includes an automated Python QA suite (`scripts/` + `tests/`), GitHub Actions CI, LaTeX validation fixtures, Python figure-generation scripts, `agymesh` health checks, and preserved QA audit records.

0. **Run Automated QA Checks & `pytest` Suite (Works Without TeX Installed):**

   Install minimal QA dependencies (`pip install -r requirements-qa.txt`) and run:
   ```powershell
   python -m pytest -v
   python scripts/run_qa_checks.py --all-docs --include-prototype
   python scripts/generate_qa_summary.py --check
   ```
   Covers README/doc link validation, project structure & BibLaTeX key checks, final PDF (`book/main.pdf`) & `build_verified.log` verification, `agymesh` `journal.jsonl` analysis, Unicode/BiDi script-purity checks, and [`qa_evidence/automated_qa_summary.md`](./qa_evidence/automated_qa_summary.md) generation. Also runs automatically via [`.github/workflows/qa-automation.yml`](./.github/workflows/qa-automation.yml).

1. **Re-run the Seeded Error Find-and-Fix Verification (`prototype/error_test/`):**

   Requires `lualatex`, `biber`, and the Windows TrueType fonts configured in [`book/rtlshield.cls`](./book/rtlshield.cls) (`David`, `Arial`, `Times New Roman`, `Consolas`, `Courier New`).
   ```powershell
   Set-Location prototype\error_test
   lualatex --interaction=nonstopmode error_test.tex
   biber error_test
   lualatex --interaction=nonstopmode error_test.tex
   lualatex --interaction=nonstopmode error_test.tex
   ```
   **Expected pass criteria:** `error_test.blg` reports 0 warnings/errors, and `error_test.log` reports 0 fatal errors, 0 missing glyphs, 0 undefined citations, and 0 `Overfull \hbox` instances. Compare output against [`qa_evidence/seeded_error_test_post_fix_qa_report.md`](./qa_evidence/seeded_error_test_post_fix_qa_report.md) and [`qa_evidence/error_test_after.pdf`](./qa_evidence/error_test_after.pdf).

2. **Re-run the Prototype Build (`prototype/main_proto.tex`):**
   ```powershell
   Set-Location prototype
   lualatex --interaction=nonstopmode main_proto.tex
   biber main_proto
   lualatex --interaction=nonstopmode main_proto.tex
   lualatex --interaction=nonstopmode main_proto.tex
   ```
   **Expected pass criteria:** Matches [`qa_evidence/prototype_post_fix_qa_report.md`](./qa_evidence/prototype_post_fix_qa_report.md) (7/7 organic prototype defects closed, 0 regressions).

3. **Regenerate Prototype & Publication Figures (`scripts/`):**

   Requires Python 3 with `Pillow` and `pymupdf` installed:
   ```powershell
   python scripts/gen_proto_chart.py
   python scripts/generate_publication_figures.py
   ```
   Outputs PNG/PDF artifacts to `prototype/figures/` and `book/figures/generated/`.

4. **Check `agymesh` Hub & Worker Health (Optional, requires external `agy-multi-agent-mesh` `.venv`):**

   See [`agymesh/README.md`](./agymesh/README.md) for full setup instructions:
   ```powershell
   & "<path-to-agymesh-repo>\.venv\Scripts\agymesh.exe" --config-dir agymesh\config status
   & "<path-to-agymesh-repo>\.venv\Scripts\agymesh.exe" --config-dir agymesh\config ping-all --name master
   ```

5. **Inspect Preserved Evidence Without TeX Installed:**

   Review [`qa_evidence/build_verified.log`](./qa_evidence/build_verified.log) (27-page verified book build), [`qa_evidence/qa_findings.csv`](./qa_evidence/qa_findings.csv), and [`qa_evidence/seeded_error_test_qa_report.md`](./qa_evidence/seeded_error_test_qa_report.md).

---

## 3. Rendered Visual Previews (From the 27-Page Book)

| Physical Page 11 (Book Page 7): Reader Challenge & Arabic Hygiene | Physical Page 17 (Book Page 13): Agent Black Box Timeline | Physical Page 23 (Book Page 19): What AI Missed & Self-Audit |
|:---:|:---:|:---:|
| ![Page 11 Preview](./qa_evidence/final_freeze_p11.png) | ![Page 17 Preview](./qa_evidence/final_freeze_p17.png) | ![Page 23 Preview](./qa_evidence/final_freeze_p23.png) |
| **Figure 2.2 & Section 2.7 ("Can You Spot the BiDi Bug?"):** Displays a verified `arabicsample` paragraph with HarfBuzz cursive joining above a two-column forensic comparison of `DEF-PROTO-001` (trailing period inversion fixed via `\en{\mbox{...}}`) and `DEF-INC-001` (Arabic font fallback without `GSUB` tables fixed via `\ar{...}` with `Arial` / `Script=Arabic`). | **Figure 4.2 (Agent Black Box Autonomous Communication Trace):** Full-page timeline rendering real event IDs, timestamps, and peer-to-peer routes (`master -> researcher`, `master -> detector`, `master -> fixer`) captured directly from [`qa_evidence/agymesh_logs/journal.jsonl`](./qa_evidence/agymesh_logs/journal.jsonl). | **Human Review Incident & Table 6.1 (Self-Audit Evidence Panel):** Documents the silent Hebrew-in-Arabic leakage (`או` vs. `أو`) caught by human review, followed by Section 6.5 and Table 6.1 showing `PASS` across 8 empirical checks (build logs, glyphs, citations, 27-page budget, script purity, defect closure, and 157 `agymesh` records). |

---

## 4. Five-Agent Mesh Architecture (`agymesh`)

The project runs an autonomous mesh configured in [`agymesh/team.json`](./agymesh/team.json) and coordinated via `agymesh.exe`:

| Agent | PID | Specialization | Assigned Tools & Skills | Authentic Deliverable |
|---|---|---|---|---|
| **`master`** | 32196 | Task orchestration, agenda scheduling | `agymesh wait, send, ping-all` | Mesh agenda, run synchronization |
| **`researcher`** | 42200 | Primary source verification & metadata | `citation-verifier` | Verified BibLaTeX keys in `references.bib` |
| **`writer`** | 39376 | Modular Hebrew LaTeX authoring | `rtlshield.cls, tikz` | 7 Modular chapters in `book/chapters/` |
| **`detector`** | 42204 | Visual & structural QA audit | `visual-pdf-audit, bidi-typography-qa` | Audit reports & `qa_findings.csv` |
| **`fixer`** | 36608 | Surgical minimal code remediation | `lualatex, biber` | Minimal diff patches & verified fixes |

---

## 5. Empirical Evaluation & Red Team Case File

### Methodological Segregation
We maintain a strict separation between:
1. **Seeded Error Tests (`DEF-SEED-001..003`):** 3 intentional defects in `prototype/error_test/` (unwrapped LTR token, unjoined Arabic sentence, missing BibLaTeX key) resolved in a single atomic iteration ($\rho = 100\%$). Documented in [`qa_evidence/seeded_error_test_qa_report.md`](./qa_evidence/seeded_error_test_qa_report.md).
2. **Organic Production Findings (`DEF-PROTO-001..007`):** 7 genuine defects detected during prototype and document class development, documented in [`qa_evidence/qa_findings.csv`](./qa_evidence/qa_findings.csv).

### Red Team Incident Case File: DEF-INC-001 (Arabic Font Boundary Failure)
- **Symptom:** Arabic sentence rendered as detached, isolated letterforms without cursive joining.
- **Root Cause:** Standard LuaLaTeX completed with `Exit Code 0` alongside non-fatal font warnings (`Missing character in font...`) because glyph codepoints were valid Unicode. However, the default Hebrew font (`David`) lacks Arabic GSUB tables, causing HarfBuzz to fallback without cursive shaping.
- **Surgical Patch:** Wrapped the run in `\ar{...}` pointing to `Arial` under `Script=Arabic`.
- **Skill Evolution:** Upgraded `.agents/skills/bidi-typography-qa` with codified rules and verification guidelines for unisolated Arabic Unicode ranges (`U+0600..U+06FF`) and cross-script leakage checks.

### What Our AI Missed: The Silent Cross-Script Leakage
A subtle Hebrew conjunction "או" (`U+05D0 + U+05D5`) was accidentally inserted into an Arabic paragraph. Because LuaLaTeX used fallback shaping without crashing, automated tools initially overlooked it. Human-in-the-loop review identified the foreign letterforms, leading to a surgical fix (`أو`, `U+0623 + U+0648`) and an upgraded script pollution detector in `.agents/skills/bidi-typography-qa`.

---

## 6. QA Checklist

Use this verification checklist (codified from [`book/rtlshield.cls`](./book/rtlshield.cls) and [`.agents/skills/`](./.agents/skills/)) before approving any prototype, chapter, or release build:

### Hebrew & Arabic Text
- [ ] **Main Language Setup:** `babel` loads `hebrew` as the main RTL language alongside `english` and `arabic` providers (`\babelprovide[import,main]{hebrew}`).
- [ ] **Arabic Isolation:** Every Arabic phrase or paragraph is wrapped in `\ar{...}` or `\begin{arabicsample}...\end{arabicsample}` (never left bare inside Hebrew prose).
- [ ] **Arabic Cursive Shaping:** Visually confirm in the compiled PDF that connected Arabic letters join smoothly (initial/medial/final/isolated forms) with zero detached glyphs or tofu boxes.
- [ ] **Cross-Script Leakage Scan:** Confirm no Hebrew codepoints (`U+0590–U+05FF`, e.g., `או` instead of `أو`) or unisolated Latin tokens appear inside `\ar{...}` or `arabicsample` blocks.

### Text Direction (BiDi Hygiene)
- [ ] **Inline LTR Tokens:** All English terms, acronyms, version strings, paths, and CLI flags inside RTL prose are wrapped in `\en{...}` (use `\en{\mbox{...}}` for multi-word names or version tokens like `RTLShield-Engine v2.4 (beta-1)` to prevent line-break splits and trailing-period leaps).
- [ ] **Punctuation & Parentheses:** Verify `(...)`, `[...]`, `:`, `-`, and sentence-ending periods at RTL/LTR boundaries do not invert or jump to the opposite margin.
- [ ] **Code & Math Environments:** Multi-line code/CLI snippets use `\begin{ltrcode}...\end{ltrcode}`, and equations render strictly LTR.
- [ ] **TikZ Diagrams:** Every `tikzpicture` is wrapped in `\begin{otherlanguage}{english}...\end{otherlanguage}` with Hebrew node text localized via `\foreignlanguage{hebrew}{...}` so arrows and coordinates never mirror.

### Fonts
- [ ] **Explicit HarfBuzz & Script Mapping:** Verify [`book/rtlshield.cls`](./book/rtlshield.cls) configures `Renderer=HarfBuzz` and `Language=Default` for all scripts:
  - Hebrew (`Script=Hebrew`): `David` (rm), `Arial` (sf), `Courier New` (tt)
  - Arabic (`Script=Arabic`): `Arial` (rm/sf), `Courier New` (tt) — never falling back to Hebrew `David`
  - English (`Script=Latin`): `Times New Roman` (rm), `Arial` (sf), `Consolas` (tt)
- [ ] **Log Font Hygiene:** Scan `.log` for zero `Missing character: There is no ...`, zero `Font ... not loadable`, and zero `luaotfload` errors.

### Links, URLs & Citations
- [ ] **URL Isolation & Wrapping:** Inline URLs inside RTL text use `\enurl{...}` (or `\en{\url{...}}`) with `xurl` so long URLs wrap in LTR monospace (`Consolas`) without reversing slashes or causing `Overfull \hbox` warnings.
- [ ] **PDF Destinations & Hyperlinks:** Confirm `\hypersetup{pageanchor=false}` around the title page before `\hypersetup{pageanchor=true}` prevents `duplicate destination with the name 'page.1'` warnings and keeps clickable TOC/bookmark links valid.
- [ ] **Citation & Reference Resolution:** After running `lualatex` → `biber` → `lualatex` → `lualatex`, confirm 0 undefined citations/references (`??`), 0 Biber errors/warnings in `.blg`, and verified URLs/DOIs/`urldate` metadata in `.bib` files.

---

## 7. Glossary

| Term | Definition |
|---|---|
| **RTL (Right-to-Left)** | A text directionality model in which characters and lines flow from right to left, used by Hebrew and Arabic. In RTLShield AI, [`book/rtlshield.cls`](./book/rtlshield.cls) configures Hebrew as the primary RTL document language via `babel`. |
| **BiDi (Bidirectional Text)** | Mixed-direction typesetting combining RTL scripts (Hebrew, Arabic) with LTR runs (English terms, numbers, URLs, code, and math) in the same line or paragraph. Governed by the Unicode Bidirectional Algorithm (UAX #9) and enforced here via explicit isolation macros (`\en{...}`, `\ar{...}`, `\enurl{...}`, `otherlanguage{english}`). |
| **LuaLaTeX** | A modern Unicode-native TeX engine that embeds Lua scripting and OpenType font shaping via `fontspec` and HarfBuzz (`Renderer=HarfBuzz`). Paired with `babel` (`bidi=basic`) and `biber`, it compiles all `.tex` documents in `book/` and `prototype/`. |
| **QA (Quality Assurance)** | Systematic verification of compilation logs, typography, citations, terminology, and rendered PDF pages against explicit acceptance criteria. In this repository, QA rules are codified as five skills in [`.agents/skills/`](./.agents/skills/), and findings are strictly separated into `seeded_test` and `organic_production` in [`qa_evidence/qa_findings.csv`](./qa_evidence/qa_findings.csv). |
| **Multi-Agent System** | A collaborative architecture in which specialized autonomous agents divide complex tasks and communicate via structured messages instead of relying on a single monolithic prompt. RTLShield AI uses five agents (`master`, `researcher`, `writer`, `detector`, `fixer`) coordinated over `agymesh` (see [`agymesh/team.json`](./agymesh/team.json) and [`qa_evidence/agymesh_logs/journal.jsonl`](./qa_evidence/agymesh_logs/journal.jsonl)). |

---

## 8. Compliance & Prompt Preservation Disclosure

To uphold academic integrity and empirical transparency:
- **Authentic Journal Records:** All agent communication timestamps, task IDs, and peer responses are preserved in [`qa_evidence/agymesh_logs/journal.jsonl`](./qa_evidence/agymesh_logs/journal.jsonl).
- **Human Prompt Archive:** Located in [`prompts/README.md`](./prompts/README.md) with transparent disclosure of early unrecorded setup sessions. No synthetic prompts have been retrofitted.
- **Zero Hallucinated Metrics:** Token efficiency is documented as architectural context scoping (passing filtered diffs rather than monolithic log files), without unmeasured numerical benchmarks.

---

## 9. How to Build the Book

```powershell
# Navigate to the book directory from the project root
Set-Location book

# Clean 4-step compile using LuaLaTeX and Biber (ensures TOC, citations, and cross-references settle)
lualatex --interaction=nonstopmode main.tex
biber main
lualatex --interaction=nonstopmode main.tex
lualatex --interaction=nonstopmode main.tex
```

Verified output: [`book/main.pdf`](./book/main.pdf) (**Exactly 27 pages**, 0 fatal errors, 0 missing glyphs, 0 undefined citations — archived log in [`qa_evidence/build_verified.log`](./qa_evidence/build_verified.log)).
