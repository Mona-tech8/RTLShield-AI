# Technical Requirements Document (TRD) — RTLShield AI

- **Project Name:** RTLShield AI
- **Group Code:** `zai-mona`
- **Course Context:** Assignment 02 — Dr. Yoram Segal, Bar-Ilan University
- **Document Status:** Draft v1.1 (Architecture & Specification Only — no code compiled, no agents or tests executed yet)
- **Companion Documents:** [PRD.md](./PRD.md), [PLAN.md](./PLAN.md), [TODO.md](./TODO.md)

---

## 1. Proposed Repository Architecture

The repository will cleanly separate LaTeX book sources, custom styling, visual generation scripts, reusable QA Skills, agent prompts/logs, and the initial testable prototype:

```text
RTLShield-AI/
├── README.md                         # Professional GitHub presentation with screenshots
├── PRD.md
├── TRD.md
├── PLAN.md
├── TODO.md
├── .agents/                          # Antigravity-native workspace customizations
│   └── skills/                       # Auto-discovered by Antigravity (progressive disclosure)
│       ├── bidi-typography-qa/
│       │   ├── SKILL.md              # Required YAML frontmatter (name, description) + SOP
│       │   ├── scripts/              # Optional deterministic helpers
│       │   └── references/           # Optional BiDi defect pattern references
│       ├── latex-build-layout-qa/SKILL.md
│       ├── citation-verifier/SKILL.md
│       ├── trilingual-terminology-qa/SKILL.md
│       └── visual-pdf-audit/SKILL.md
├── agymesh/                          # Phase 1: 5-agent team config based on professor's agymesh repo
├── agents/                           # Phase 1: Role charters, prompt templates & boundaries
│   ├── master.md
│   ├── researcher.md
│   ├── writer.md
│   ├── detector.md
│   └── fixer.md
├── prototype/                        # Phase 2: Agent-driven vertical slice + real error test
│   ├── main_proto.tex
│   ├── ch_proto_sample.tex
│   ├── proto_refs.bib
│   ├── scripts/generate_proto_chart.py
│   └── error_test/                   # Small real error find-and-fix test (before/after proof)
├── book/                             # Phase 3–5: Full 25–30 page Hebrew book (published on GitHub)
│   ├── main.tex                      # Master driver file
│   ├── main.pdf                      # Final compiled 25–30 page Hebrew PDF book
│   ├── rtlshield.cls                 # Custom LuaLaTeX document class
│   ├── frontmatter/
│   │   ├── titlepage.tex
│   │   └── abstract.tex
│   ├── chapters/
│   │   ├── ch01_introduction.tex
│   │   ├── ch02_bidi_typography.tex
│   │   ├── ch03_lualatex_architecture.tex
│   │   ├── ch04_multi_agent_architecture.tex
│   │   ├── ch05_qa_skills_metrics.tex
│   │   ├── ch06_empirical_evaluation.tex
│   │   └── ch07_conclusions.tex
│   ├── figures/
│   │   ├── tikz_architecture.tex     # Original TikZ block diagram
│   │   └── generated/                # Output PDFs/PNGs from Python scripts
│   └── bibliography/
│       └── references.bib            # 100% verified BibLaTeX database
├── scripts/
│   ├── build.ps1                     # Reproducible LuaLaTeX + Biber build script
│   ├── generate_qa_charts.py         # Python chart generator from real QA logs
│   └── check_latex_log.py            # Automated log & BiDi heuristic scanner
├── docs/
│   └── screenshots/                  # Real rendered screenshots embedded in README.md
├── prompts/                          # Original prompts saved directly by the students
└── qa_evidence/                      # Real empirical records (never fabricated)
    ├── prompts_log.md                # Indexed log referencing original files in prompts/
    ├── qa_findings.csv               # Tagged by error_origin (seeded_test vs. organic_production)
    ├── agent_work_summary.md
    ├── skills_evolution.md           # Log of QA Skill improvements after real errors
    ├── agymesh_logs/                 # Real inter-agent message transcripts
    └── qa_reports/
```

---

## 2. LaTeX, Compiler & Typography Engineering

### 2.1 Compilation Toolchain
- **Engine:** `lualatex` (TeX Live 2023+ recommended) — required for native Unicode handling, Lua-level bidirectional layout, OpenType font shaping via HarfBuzz, and modern `babel` RTL support.
- **Bibliography Engine:** `biber` paired with `biblatex` (UTF-8 native, full support for Hebrew/English mixed bibliographies).
- **Build Sequence:**
  1. `lualatex -interaction=nonstopmode -halt-on-error main.tex`
  2. `biber main`
  3. `lualatex -interaction=nonstopmode -halt-on-error main.tex`
  4. `lualatex -interaction=nonstopmode -halt-on-error main.tex`
- **Build Automation:** Wrapped in `scripts/build.ps1` (and optional `latexmkrc`) so both students build identically and emit a parseable `.log` file for the Detector.

### 2.2 Custom Document Class (`book/rtlshield.cls`)
`rtlshield.cls` will extend `book` (or `scrbook`) and encapsulate all layout, styling, and multilingual macros so chapter files stay clean and semantic:
- **Page Geometry:** A4 paper (`210mm x 297mm`), clean academic margins (e.g., `inner=28mm, outer=24mm, top=26mm, bottom=26mm`), `11pt` base font size, `1.2` line spacing for comfortable Hebrew readability.
- **Headers & Footers:** `fancyhdr` (or `scrlayer-scrpage`) with subtle horizontal rule, chapter name on outer edge, book title on inner edge, and consistent LTR numerals for page numbers.
- **Color Palette:** Restrained academic palette (Deep Navy primary `#1B365D`, Slate Gray secondary `#4A5568`, Teal accent `#0D9488`, Soft Tint callout background `#F1F5F9`).
- **Custom Semantic Environments:**
  - `\begin{promptbox}[title]` — styled `tcolorbox` for real agent prompts (explicit directionality support for English or Hebrew prompts).
  - `\begin{qafinding}[id, severity]` — structured callout for real QA findings showing Defect ID, Severity, Location, Issue, and Fix.
  - `\begin{arabicsample}` — isolated RTL Arabic environment using a HarfBuzz-shaped Arabic font.
  - `\begin{ltrcode}` — LTR monospace block (`listings` or `tcolorbox` verbatim) for LaTeX/Python/CLI snippets without RTL punctuation corruption.
  - `\en{...}` — inline helper macro for short English terms/acronyms inside Hebrew sentences.
  - `\ar{...}` — inline helper macro for short Arabic phrases inside Hebrew sentences.

### 2.3 Multilingual & BiDi Typography Rules
- **Language Package:** `babel` configured with `bidi=basic, layout=tabular.graphics`:
  - Primary language: `hebrew` (`\babelprovide[import, main]{hebrew}`)
  - Secondary languages: `english` (`\babelprovide[import]{english}`) and `arabic` (`\babelprovide[import]{arabic}`)
- **Font Stack (`fontspec`):** Must use freely licensed fonts installable identically on both students' Windows machines:
  - **Hebrew Main:** *Frank Ruhl Libre* or *David CLM* / *Noto Serif Hebrew* (body) + *Heebo* or *Assistant* / *Noto Sans Hebrew* (headings/sans).
  - **Arabic Script:** *Amiri* or *Noto Naskh Arabic* loaded explicitly with `Renderer=HarfBuzz, Script=Arabic` so contextual cursive joining (initial/medial/final/isolated forms) and diacritics render accurately.
  - **English / Latin:** *Libertinus Serif* or *Noto Serif* (harmonized x-height with Hebrew) + *JetBrains Mono* or *DejaVu Sans Mono* (code).
- **Strict BiDi Hygiene Rules:**
  - Never rely on implicit BiDi guesses for mixed punctuation (`(`, `)`, `[`, `]`, `:`, `/`, `-`) bordering English tokens inside Hebrew sentences — always wrap English runs in `\en{...}` and URLs in `\url{...}`.
  - All mathematical environments (`$...$`, `\[...\]`, `equation`, `align`) run strictly LTR; equation numbers appear consistently on the margin appropriate for Hebrew RTL layout.
  - All `tikzpicture` diagrams are explicitly wrapped in an LTR context (`\begin{otherlanguage}{english} ... \end{otherlanguage}` or `\selectlanguage{english}`) with explicit `\foreignlanguage{hebrew}{...}` inside Hebrew node labels so TikZ coordinate systems and arrow directions never silently invert.

---

## 3. Specification of Required Technical Elements

### 3.1 Original TikZ Block Diagram (`book/figures/tikz_architecture.tex`)
- **Subject:** End-to-end architecture of the **RTLShield AI Multi-Agent QA System**.
- **Visual Elements:**
  - Top orchestration layer: **Master Agent** (planning, routing, release gate).
  - Production pipeline: **Researcher** → **Writer** → **LuaLaTeX Build Engine**.
  - Verification & remediation feedback loop: **Detector** (invoking **Reusable QA Skills** module) → Structured Defect Report → **Fixer** → Regression Re-check → **Master Sign-off**.
  - Shared artifact store: Modular `.tex` chapters, `references.bib`, `prompts_log.md`, `qa_findings.csv`.
- **Technical Constraints:** Pure native TikZ (`positioning`, `arrows.meta`, `shapes.geometric`, `fit`, `backgrounds`), scalable vector output, clean RTL Hebrew or bilingual labels, zero text clipping.

### 3.2 Python-Generated Chart(s) (`scripts/generate_qa_charts.py`)
- **Purpose:** Visually present empirical QA metrics collected during the real multi-agent book production runs.
- **Planned Chart(s):**
  - *Chart 1 (Primary):* Stacked/grouped bar chart or iteration trend showing **Real QA Defects Detected vs. Resolved Across QA Passes** broken down by category (BiDi/Typography, Layout/Overfull, Arabic Shaping, Citations, Terminology) and severity (Critical, Major, Minor).
  - *Chart 2 (Optional):* Composite Document Quality Score ($Q$) progression from Draft 1 through Final Release.
- **Technical Constraints:**
  - Reads strictly from `qa_evidence/qa_findings.csv` (real logged data; in Phase 2 prototype only, uses a clearly labeled synthetic prototype check dataset to test the rendering pipeline).
  - Exports high-resolution vector PDF (`300+ DPI` fallback PNG if needed) via `matplotlib`.
  - Handles Hebrew axis/legend text properly via `python-bidi` and `arabic-reshaper` (or clean English labels with Hebrew caption in LaTeX) so no reversed Hebrew strings appear inside charts.

### 3.3 Tables & Mathematical Model
- **Tables:** Formatted with `booktabs` (`\toprule`, `\midrule`, `\bottomrule`) and `tabularx` / `array`, respecting RTL column order:
  - *Table 1 (Ch. 2):* Comparative taxonomy of Hebrew, Arabic, and English typographic failure modes and mitigation rules.
  - *Table 2 (Ch. 4):* Five-agent responsibility, input artifact, output artifact, and handoff contract matrix.
  - *Table 3 (Ch. 6):* Summary of real QA iterations and defect counts.
- **Mathematical Equations (Ch. 5):** Formalize the RTLShield AI quality metrics, including:
  1. **Weighted Defect Density ($D_w$):**
     $$D_w = \frac{1}{P} \sum_{i=1}^{N} w(s_i)$$
     where $P$ is the compiled page count, $N$ is the total number of detected defects, and $w(s_i) \in \{5, 2, 1\}$ is the severity weight for Critical, Major, and Minor defects respectively.
  2. **Composite Document Quality Score ($Q \in [0, 100]$):**
     $$Q = 100 \cdot \exp(-\lambda D_w)$$
     where $\lambda > 0$ is a calibration constant controlling penalty sensitivity.
  3. **Inter-Iteration Convergence Rate ($\rho_t$):**
     $$\rho_t = \frac{D_w^{(t-1)} - D_w^{(t)}}{D_w^{(t-1)}}, \quad D_w^{(t-1)} > 0$$
     measuring fractional defect reduction between QA pass $t-1$ and pass $t$.

### 3.4 Verified Bibliography (`book/bibliography/references.bib`)
- Managed with `biblatex` (`backend=biber`, `style=ieee` or `apa`/`numeric`).
- **Verification Policy:** Every reference must pass the `citation-verifier` Skill before being cited:
  - Real primary sources only (e.g., Unicode Standard Annex #9 / UAX #9, LuaTeX Reference Manual, `babel` documentation by Javier Bezos, Donald Knuth / Frank Mittelbach LaTeX typography references, peer-reviewed papers on LLM multi-agent workflows and automated QA).
  - Each entry must include a verified DOI, official standard URL, or ISBN checked by the Researcher and audited by the Detector.

---

## 4. Five-Agent Architecture & Responsibilities

| Agent | Core Responsibility | Primary Inputs | Primary Outputs | Strict Boundaries |
|---|---|---|---|---|
| **1. Master** | Orchestrates project phases, assigns chapters/tasks, resolves conflicts between agents, enforces acceptance criteria, and approves release gates. | `PRD.md`, `TRD.md`, `PLAN.md`, `TODO.md`, Detector reports, Fixer patches | Task assignments, gate decisions (Approve / Return for Fix), updated `TODO.md`, release checklist | Does not bypass Detector sign-off; does not approve unverified claims or citations. |
| **2. Researcher** | Investigates BiDi standards (UAX #9), LuaLaTeX/HarfBuzz mechanics, Arabic/Hebrew typography, and multi-agent QA literature; verifies every citation. | Research briefs from Master or Writer | Verified research briefs (`notes`), verified BibTeX entries in `references.bib` with source links/DOIs | Never invents citations, statistics, or quotations; flags any unverified claim explicitly. |
| **3. Writer** | Authors Hebrew book chapters, abstract, tables, equations, and TikZ diagrams in clean modular `.tex` files adhering to `rtlshield.cls` conventions. | Approved outlines, Researcher briefs, verified `.bib` keys, `rtlshield.cls` style guide | Chapter `.tex` drafts (`book/chapters/*.tex`), frontmatter files, TikZ source | Does not self-certify QA pass; must only cite keys already verified by Researcher. |
| **4. Detector** | Executes deterministic build/log checks and Antigravity QA Skills across `.tex`, `.log`, `.bib`, and rendered PDF pages; logs reproducible defect reports and sends them via `agymesh`. | Compiled PDF, `.log` file, `.tex` chapters, `references.bib`, Skills in `.agents/skills/` | Structured QA reports (`qa_evidence/qa_reports/`), appended rows in `qa_findings.csv`, `agymesh` defect messages | **Read-only on book sources** — detects and reports defects with file/line/page evidence; never silently edits chapters. |
| **5. Fixer** | Applies surgical, minimal fixes for defects reported by Detector without introducing regressions or altering approved technical meaning. | Detector defect report (via `agymesh`), target `.tex`/`.cls`/`.bib`/`.py` files | Targeted patches/commits, fix notes mapping each Defect ID to its resolution, `agymesh` fix-ready handoffs | Only fixes logged defects (or escalates architectural issues to Master); cannot close a defect until Detector re-verifies. |

### 4.1 Multi-Agent Execution Loop (Over `agymesh`)
1. **Briefing (Master → Researcher / Writer via `agymesh`):** Assigns a chapter or prototype component with target length and acceptance checklist.
2. **Evidence Gathering (Researcher → Writer & Master via `agymesh`):** Delivers verified technical facts and `.bib` entries.
3. **Drafting (Writer → Detector & Master via `agymesh`):** Writes the modular `.tex` file and compiles a draft build.
4. **Detection (Detector → Fixer & Master via `agymesh`):** Runs build verification + applicable Antigravity QA Skills (`.agents/skills/`) → emits structured defect list (Critical / Major / Minor).
5. **Remediation (Fixer → Detector & Master via `agymesh`):** Resolves all Critical and Major defects (and prioritized Minor defects) with minimal diffs.
6. **Re-Verification (Detector → Master via `agymesh`):** Re-runs build and Skills to confirm 0 Critical/Major defects and no regressions; flags any missed/recurring error patterns for Skill improvement (§5.2).
7. **Gate Sign-off (Master):** Reviews QA report + rendered pages and approves the artifact for integration.

### 4.2 `agymesh` Five-Agent Team Configuration Plan (Based on Professor's Repository)
To ensure real, auditable inter-agent communication before prototype development starts (Phase 1), RTLShield AI will instantiate its five-agent team strictly from **Dr. Yoram Segal's official `agymesh` course repository**:

1. **Phase 1 Alignment with Professor's `agymesh` Repository:**
   - Before writing any team configuration file, the team clones/inspects the professor's `agymesh` repository to confirm its exact configuration schema, file location/naming, transport layer (e.g., MCP/broker/CLI), agent registration format, and message logging hooks.
   - Our RTLShield AI team definition under `agymesh/` will conform 100% to that official schema (no ad-hoc or unverified flags).
2. **Five-Agent Team Roster, Permissions & Directed Routing Matrix:**

| Agent ID (`agymesh`) | Charter File | Allowed Send Targets | Allowed Write Scope | Role in Mesh |
|---|---|---|---|---|
| `master` | `agents/master.md` | `researcher`, `writer`, `detector`, `fixer` | `TODO.md`, `qa_evidence/agent_work_summary.md` | Hub orchestrator, task dispatch, gatekeeper, escalation resolver |
| `researcher` | `agents/researcher.md` | `master`, `writer` | `book/bibliography/`, `prototype/proto_refs.bib`, research notes | Source verification & BibLaTeX curation |
| `writer` | `agents/writer.md` | `master`, `detector`, `researcher` | `prototype/`, `book/rtlshield.cls`, `book/frontmatter/`, `book/chapters/`, `book/figures/` | Hebrew LaTeX authoring & TikZ drafting |
| `detector` | `agents/detector.md` | `master`, `fixer` | `qa_evidence/qa_reports/`, `qa_evidence/qa_findings.csv`, `qa_evidence/skills_evolution.md` (proposals) | Read-only QA auditor invoking `.agents/skills/` |
| `fixer` | `agents/fixer.md` | `master`, `detector` | Targeted `.tex`, `.cls`, `.bib`, `.py` files referenced in active defect IDs | Minimal surgical remediation & patch reporting |

3. **Standardized Handoff Payload Contract:**
   Every `agymesh` handoff message includes structured fields so exchanges are machine- and human-auditable:
   - `message_id`, `timestamp`, `from_agent`, `to_agent`, `phase` (`phase-1` .. `phase-5`)
   - `task_or_chapter` (e.g., `prototype/error_test`, `ch02_bidi_typography`)
   - `action_type` (`assign`, `research_ready`, `draft_ready`, `qa_report`, `fix_applied`, `qa_verified`, `escalate`, `gate_approved`)
   - `artifact_paths` (GitHub-relative paths) and `defect_ids` (when handing off QA findings/fixes)
4. **Loop Guardrails & Transcript Archival:**
   - **Max Remediation Rounds:** If a chapter or test fixture fails to reach 0 Critical/Major defects within **3 `detector` ↔ `fixer` cycles**, `detector` escalates directly to `master` for architectural intervention.
   - **Evidence Capture:** Real `agymesh` communication logs/transcripts from Phase 1 smoke checks, Phase 2 prototype + error test, and Phases 3–5 chapter loops are archived verbatim in `qa_evidence/agymesh_logs/`.

---

## 5. Antigravity-Compatible Reusable QA Skills & Error-Driven Improvement

### 5.1 Antigravity Discovery & Format Specification
To guarantee that all QA Skills are **natively discovered and executable by Antigravity** (rather than passive documentation), every Skill follows the Antigravity Workspace Customization specification:
- **Standard Discovery Path:** `.agents/skills/<skill-name>/SKILL.md` at the repository root (committed to Git so Antigravity automatically discovers and shares Skills across both students' machines).
- **Mandatory YAML Frontmatter:** Every `SKILL.md` starts with valid YAML frontmatter enabling Antigravity's progressive disclosure:
  ```yaml
  ---
  name: bidi-typography-qa
  description: >-
    Audits Hebrew, Arabic, and English LuaLaTeX sources and compiled PDFs for
    RTL/LTR directionality errors, unwrapped Latin/URL tokens, mirrored
    punctuation, and HarfBuzz Arabic shaping defects. Use whenever validating
    draft or patched chapters and prototype documents.
  ---
  ```
- **Modular Skill Subdirectories (Progressive Disclosure):**
  - `SKILL.md` — concise, actionable step-by-step runbook, validation criteria, severity rubric, and structured output format.
  - `scripts/` — optional deterministic scripts (linked with relative paths from `SKILL.md`, e.g., `./scripts/...` or `../../../scripts/check_latex_log.py`).
  - `references/` — detailed defect taxonomies, regex patterns, and checklists kept out of the main prompt until needed.
  - `examples/` — concrete real before/after defect examples discovered during the project.

### 5.2 Core QA Skill Suite (`.agents/skills/`)
1. **`bidi-typography-qa`** (`.agents/skills/bidi-typography-qa/SKILL.md`)
   - Checks Hebrew/Arabic/English directionality isolation, unwrapped Latin tokens or URLs inside RTL paragraphs, mirrored parentheses/brackets/quotes, number/date ordering, and Arabic HarfBuzz contextual shaping integrity.
2. **`latex-build-layout-qa`** (`.agents/skills/latex-build-layout-qa/SKILL.md`)
   - Parses LuaLaTeX & Biber logs for errors, undefined references/citations, missing glyphs (`Missing character`), overfull/underfull `\hbox` (> 6pt Major, > 15pt Critical), float placement anomalies, and orphaned section headers.
3. **`citation-verifier`** (`.agents/skills/citation-verifier/SKILL.md`)
   - Cross-checks every `\cite`/`\parencite`/`\textcite` key against `references.bib`, verifies required fields (author, title, year, venue, DOI/URL), and confirms every citation is backed by a verified primary source.
4. **`trilingual-terminology-qa`** (`.agents/skills/trilingual-terminology-qa/SKILL.md`)
   - Audits Hebrew academic phrasing, consistent transliteration/translation of technical terms (e.g., BiDi, Multi-Agent, QA Skill, LuaLaTeX), and accurate representation of Arabic and English examples.
5. **`visual-pdf-audit`** (`.agents/skills/visual-pdf-audit/SKILL.md`)
   - Page-by-page rendered visual inspection checklist covering title page hierarchy, margins, table alignment, equation numbering, TikZ legibility/arrow orientation, Python chart label clarity, and page-count budget (25–30 pages).

### 5.3 Error-Driven QA Skill Improvement Loop
Skills are treated as living engineering artifacts that **improve whenever real errors expose detection gaps**:
1. **Error Discovery & Gap Flagging:** When a real error is found during Phase 2 (`prototype/error_test/` or prototype build) or Phases 3–5 (book chapters)—particularly if a Skill missed it, misclassified its severity, or emitted a false positive—`detector` or the reviewing student logs the `defect_id` in `qa_evidence/qa_findings.csv` and flags a Skill gap.
2. **Targeted Skill Refinement:** Update the relevant `.agents/skills/<skill-name>/SKILL.md` (and/or its `references/` pattern table or helper `scripts/`) to encode the new deterministic check, edge case, or fix pattern (e.g., catching unwrapped punctuation next to `\en{}`, verifying `Renderer=HarfBuzz`, or flagging unguarded `tikzpicture` environments inside Hebrew RTL).
3. **Regression Re-Verification:** Re-run the updated Skill against the original failing `.tex`/`.log`/`.pdf` artifact to verify it now reliably catches the error without breaking clean documents.
4. **Evolution Documentation (`qa_evidence/skills_evolution.md`):** Record every Skill update with: `skill_name`, `version`, `date`, `triggering_defect_id`, `gap_identified`, `change_summary`, `verification_result`, and `git_commit`. Key Skill improvements are also analyzed in Chapters 5 and 6 of the book.

---

## 6. Small Testable Prototype & Real Error Find-and-Fix Test (Phase 2)

Executed in **Phase 2 — immediately after Phase 1 agent setup, `agymesh` wiring, and Antigravity QA Skill installation** — so the configured agents actively collaborate on the vertical slice before authoring the full book:

### 6.1 Small Testable Prototype (`prototype/`, ~3–4 pages)
- **Included:**
  1. Initial `book/rtlshield.cls` (page geometry, Hebrew main language via `babel` + `bidi=basic`, English + Arabic `HarfBuzz` font configuration, `\en{}`, `\ar{}`, `promptbox`, `qafinding`).
  2. `prototype/main_proto.tex` with a minimal title block, mini TOC, and `prototype/ch_proto_sample.tex` (~1.5 pages) testing mixed Hebrew + Arabic + English prose and an LTR code block.
  3. One small TikZ block diagram (3–5 nodes) proving LTR-safe TikZ inside an RTL LuaLaTeX document.
  4. One small RTL-aligned `booktabs` table + one numbered mathematical equation ($D_w$ formula).
  5. One Python script (`prototype/scripts/generate_proto_chart.py`) producing a PDF chart (explicitly titled *"Prototype Pipeline Test"*) embedded in `ch_proto_sample.tex`.
  6. Two real, verified bibliographic entries in `prototype/proto_refs.bib` compiled with `biber`.
- **Explicitly Excluded:** Writing Chapters 1–7 of the full book, 25–30 page tuning, and final empirical charts.

### 6.2 Small Real Error Find-and-Fix Test (`prototype/error_test/`, ~1–2 pages)
- **Purpose:** Provide concrete, reproducible proof that RTLShield's five-agent `agymesh` loop and Antigravity QA Skills actually detect and repair multilingual document errors.
- **Strict Separation of Seeded Test Errors vs. Real Production Errors:**
  - All defects placed in `prototype/error_test/` are explicitly tagged as **`error_origin=seeded_test`** (intentionally created test errors for system validation).
  - All organic errors discovered naturally while building the prototype (`prototype/main_proto.tex`) or authoring the book (`book/chapters/*.tex`) are tagged as **`error_origin=organic_production`**.
  - Seeded test errors are **never merged into or counted as** organic book-production defect counts in `scripts/generate_qa_charts.py` or Chapter 6 production metrics; they are reported in their own clearly labeled validation subsection.
- **Test Fixture:** A compact trilingual Hebrew/Arabic/English LaTeX document containing intentionally created test errors (e.g., unwrapped English/URL corrupting Hebrew punctuation, missing HarfBuzz Arabic shaping or disconnected glyphs, mirrored parentheses, an overfull `\hbox`, and an undefined citation key).
- **Execution Protocol:**
  1. Build and archive the failing **"Before"** `.tex`, `.log`, and rendered `.pdf` screenshots.
  2. `detector` invokes `.agents/skills/` and transmits the real structured defect report to `fixer` via `agymesh`.
  3. `fixer` applies surgical patches and notifies `detector` via `agymesh`.
  4. `detector` re-builds and confirms 0 errors, archiving the **"After"** `.tex` diff, `.log`, rendered `.pdf` screenshots, `agymesh` log, and any resulting Skill refinements in `qa_evidence/`.
- **Phase 2 Graduation Gate:** Clean prototype build (0 errors, connected Arabic glyphs, unmirrored TikZ, legible Python chart, resolved citations) **and** completed find-and-fix test with verified before/after artifacts cleanly tagged `seeded_test`.

---

## 7. Requirements Traceability Matrix

| Requirement | Target Artifact(s) | Verification Method |
|---|---|---|
| 25–30 page Hebrew PDF (hosted on GitHub) | `book/main.tex` → `book/main.pdf` | PDF page count check + `visual-pdf-audit` |
| LuaLaTeX + Custom `.cls` | `book/rtlshield.cls`, `scripts/build.ps1` | Clean `lualatex` + `biber` compilation on both machines |
| Separate `.tex` per chapter | `book/chapters/ch01_*.tex` .. `ch07_*.tex` | Repo structure check + `main.tex` audit |
| Title page, TOC, Abstract | `book/frontmatter/*.tex`, `main.tex` | Visual PDF inspection |
| Python-generated chart | `scripts/generate_qa_charts.py`, `ch06` | Re-run script on `organic_production` rows in `qa_findings.csv` + visual check |
| Table & math equation | `ch02`, `ch04`, `ch05`, `ch06` | `latex-build-layout-qa` + visual check |
| Original TikZ diagram | `book/figures/tikz_architecture.tex`, `ch04` | Native TikZ compile + visual check |
| Verified bibliography | `book/bibliography/references.bib` | `citation-verifier` Skill + zero Biber warnings |
| RTL/LTR/BiDi typography | `rtlshield.cls`, all chapters | `bidi-typography-qa` + `visual-pdf-audit` |
| 5-Agent `agymesh` Setup & Real Communication | `agymesh/`, `agents/*.md`, `qa_evidence/agymesh_logs/` | Live `agymesh` handoff logs + professor repo schema check |
| Antigravity QA Skills & Improvement Loop | `.agents/skills/*/SKILL.md`, `qa_evidence/skills_evolution.md` | Antigravity discovery check + logged error-driven refinements |
| Small Error Find-and-Fix Test (Seeded vs. Organic) | `prototype/error_test/`, `qa_evidence/` | Before/after `.tex` diff, `.log`, PDF, `agymesh` log; `seeded_test` strictly separated from `organic_production` |
| Original Prompts, Agent Work & Real QA Findings | `prompts/`, `qa_evidence/prompts_log.md`, `agent_work_summary.md`, `qa_findings.csv`, `ch06` | Traceability audit against saved `prompts/`, real logs & Git commits |
| Real Two-Student Teamwork & Git Commits | Git history (`main` + PRs) | `git shortlog -sn` verifying substantive commits from both students |
| Professional GitHub `README.md` + Screenshots | `README.md`, `docs/screenshots/*.png` | Visual GitHub rendering check + relative link verification |
| Individual Moodle Official Reporting PDF | `zai-mona-ex02.pdf` (1 per student, from official Word template) | Both Student A & Student B verify self-assessment, GitHub access check, exact filename `zai-mona-ex02.pdf`, and separate Moodle uploads |
