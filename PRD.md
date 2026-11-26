# Product Requirements Document (PRD) — RTLShield AI

- **Project Name:** RTLShield AI
- **Group Code:** `zai-mona`
- **Team:** Two Students (Student A & Student B)
- **Course Context:** Assignment 02 — Dr. Yoram Segal, Bar-Ilan University
- **Document Status:** Draft v1.2 (Planning Phase Only — no agents, builds, or tests have been executed yet)
- **Last Updated:** 2026-11-22
- **Companion Documents:** [TRD.md](./TRD.md), [PLAN.md](./PLAN.md), [TODO.md](./TODO.md)

---

## 1. Executive Summary

**RTLShield AI** is an academic engineering and technical publishing project whose primary deliverable is a **professional Hebrew PDF book of approximately 25–30 pages**, compiled with **LuaLaTeX**. The book documents the design, architecture, mathematical quality model, reusable QA Skills, and empirical evaluation of a **multi-agent quality assurance (QA) system** specialized for multilingual **Hebrew, Arabic, and English** documents.

Multilingual Right-to-Left (RTL), Left-to-Right (LTR), and Bidirectional (BiDi) technical documents routinely suffer from subtle, high-impact defects: mirrored brackets, broken Arabic contextual glyph shaping, reversed numbers or code tokens, misaligned tables, overfull boxes, inconsistent trilingual terminology, and unverified citations. RTLShield AI addresses this problem by combining a structured five-agent workflow (**Master, Researcher, Writer, Detector, Fixer**) with reusable QA Skills and a reproducible LuaLaTeX publishing pipeline—and demonstrating the methodology on the production of the book itself.

---

## 2. Goals & Non-Goals

### 2.1 Primary Goals
1. Deliver a publication-grade **Hebrew PDF book (~25–30 pages)** about the RTLShield AI multi-agent QA system for Hebrew, Arabic, and English documents.
2. Engineer a clean, modular **LuaLaTeX** source codebase featuring a custom `.cls` document class and one separate `.tex` file per chapter.
3. Demonstrate authentic **RTL, LTR, and BiDi typography** across Hebrew prose, Arabic script examples, English technical terms, code snippets, tables, and mathematical formulas.
4. Set up and operate a **five-agent workflow** (`Master`, `Researcher`, `Writer`, `Detector`, `Fixer`) with **real inter-agent communication over `agymesh`** and **reusable QA Skills**—configured *before* building the prototype so the agents actively work on it.
5. Run a **small real error find-and-fix test** proving end-to-end how RTLShield detects and repairs authentic multilingual document errors (with before/after logs and rendered PDF proof).
6. Produce clear **documentation of the agents' work, real `agymesh` communication, real prompts, and real QA findings**—never fabricated or simulated—and visualize measured QA results using at least one **Python-generated chart**.
7. Include an **original TikZ block diagram**, at least one **structured table**, at least one **mathematical equation**, and a **fully verified bibliography**.
8. Maintain **real two-student teamwork with verified Git commits from both students**, deliver a **professional GitHub `README.md` with screenshots**, and fulfill all **final Moodle submission requirements**.

### 2.2 Non-Goals (Scope Boundaries)
- **Phase 0 (Current Task):** Planning only. The full book is not being written yet, and no agents or automated tests have been executed.
- **Not a Commercial SaaS Product:** RTLShield AI is focused on a rigorous document-QA architecture, reusable Skills, and reproducible publishing pipeline rather than deploying a public web service.
- **No Fabricated Evidence:** Synthetic QA logs, simulated `agymesh` messages, fake benchmark numbers, invented citations, or unexecuted test claims are strictly prohibited.

---

## 3. Target Audience & Deliverables

### 3.1 Target Audience
- **Primary Evaluators:** Dr. Yoram Segal and course teaching staff at Bar-Ilan University evaluating technical depth, typographic excellence, multi-agent methodology, and empirical honesty.
- **Secondary Readers:** Engineers, technical writers, and researchers building AI-assisted publishing and QA workflows for Semitic (Hebrew/Arabic) and Latin (English) scripts.

### 3.2 Deliverable Package
| Deliverable | Format | Description |
|---|---|---|
| Primary Book | `.pdf` (~25–30 pages) | Compiled Hebrew book produced via LuaLaTeX |
| LaTeX Source | `.cls`, `.tex`, `.bib` | Custom document class, main driver, modular chapter files, verified bibliography |
| Visual Assets | `.tikz`/`.tex`, `.py`, `.pdf`/`.png` | Original TikZ block diagram + Python script(s) generating publication charts |
| Agents & QA Skills | `agymesh/`, `agents/*.md`, `.agents/skills/*/SKILL.md` | Five-agent `agymesh` team configuration (aligned to professor's `agymesh` repo) + Antigravity-native reusable QA Skills |
| Real Error Find-and-Fix Test | `prototype/error_test/` (`.tex`, `.log`, `.pdf`) | Small validation test using **intentionally created (seeded) test errors** with before/after proof—kept strictly separate from organic production defects |
| Original Prompts Archive | `prompts/` (`.md` / `.txt`) | Original user/student-saved prompts preserved verbatim alongside the indexed log in `qa_evidence/prompts_log.md` |
| Agents' Work & QA Documentation | `qa_evidence/` (`.md`, `.csv`, `agymesh_logs/`) | Indexed real prompts, real `agymesh` inter-agent logs, per-agent work summary, real production QA findings/fixes (clearly tagged separately from seeded test errors), and QA Skill evolution log (`skills_evolution.md`) |
| GitHub Presentation | `README.md` + `docs/screenshots/*.png` | Professional GitHub README with project overview, build guide, QA highlights, and real screenshots |
| Team Git History | Git repository (`main` + feature branches/PRs) | Real, substantive commits authored by both students (Student A & Student B) |
| Final Moodle Submission | `zai-mona-ex02.pdf` (1 per student, from official Word template) | Each student submits `zai-mona-ex02.pdf` (built from the official Word template, including self-assessment & GitHub access check) separately on Moodle, referencing the shared GitHub repository where the final book lives |
| Project Docs | `PRD.md`, `TRD.md`, `PLAN.md`, `TODO.md` | Governance, architecture, execution plan, and task backlog |

### 3.3 Final GitHub & Moodle Submission Requirements
Prior to the Assignment 02 deadline for Dr. Yoram Segal (Bar-Ilan University), deliverables are split cleanly between the shared GitHub repository and each student's individual Moodle upload:
1. **Shared GitHub Repository (Hosts the Final Book & Complete Project):**
   - Contains the **final compiled Hebrew PDF book** (`25–30 pages`) clearly displaying project name (`RTLShield AI`), group code (`zai-mona`), both students' full names and IDs, Assignment 02, Dr. Yoram Segal, and Bar-Ilan University on the title page.
   - Contains all LaTeX sources (`book/`, `rtlshield.cls`, separate chapter `.tex` files, verified `references.bib`), Python scripts, TikZ source, `agymesh` five-agent team configuration, Antigravity-discoverable QA Skills (`.agents/skills/`), student-saved original prompts (`prompts/`), real `agymesh`/prompt/QA/skill-evolution logs (`qa_evidence/`), and the seeded error find-and-fix test (`prototype/error_test/`).
   - Displays a **professional GitHub `README.md` with real screenshots** on the repository landing page.
   - Demonstrates **real teamwork** via substantive Git commits from both Student A and Student B.
2. **Individual Moodle Submission (Submitted Separately by Each Student):**
   - **Each student (Student A and Student B) separately submits the official course reporting PDF named `zai-mona-ex02.pdf` on Moodle**, prepared using the **official Word template** and exported to PDF.
   - Each `zai-mona-ex02.pdf` includes the student's identifying details, group code (`zai-mona`), link to the shared GitHub repository hosting the final book PDF and artifacts, **individual self-assessment**, and summary of contributions per Dr. Yoram Segal's official Word template.
   - **Pre-Upload Verification & GitHub Access Check:** Both students run an explicit **GitHub access check** (verifying the repository is public/accessible to the instructor, the final book PDF opens cleanly on GitHub, and all README screenshots render properly), confirm the filename is exactly `zai-mona-ex02.pdf`, and verify each student's separate Moodle upload before the deadline.

---

## 4. Proposed Book Table of Contents

**Proposed Hebrew Book Title:**
**RTLShield AI: מערכת אבטחת איכות רב-סוכנית למסמכים בעברית, ערבית ואנגלית**
*(RTLShield AI: A Multi-Agent Quality Assurance System for Hebrew, Arabic, and English Documents)*

| Section / File | Hebrew Title | English Gloss | Key Required Elements & Content | Est. Pages |
|---|---|---|---|---:|
| `frontmatter/titlepage.tex` | שער הספר | Title Page | Book title, subtitle, authors, group `zai-mona`, Bar-Ilan University, Assignment 02, Dr. Yoram Segal, date | 1.0 |
| `frontmatter/abstract.tex` | תקציר | Abstract | Concise Hebrew abstract (and short English summary block demonstrating clean LTR framing) | 1.0 |
| Auto-generated | תוכן עניינים | Table of Contents | Hyperlinked chapter & section hierarchy (plus optional List of Figures/Tables if space permits) | 1.0 |
| `chapters/ch01_introduction.tex` | פרק 1: מבוא ואתגר המסמכים הרב-לשוניים | Ch. 1: Introduction & the Multilingual Document Challenge | Motivation, failure modes in Hebrew–Arabic–English technical documents, project scope, reading guide | 3.0 |
| `chapters/ch02_bidi_typography.tex` | פרק 2: יסודות הטיפוגרפיה הדו-כיוונית (RTL, LTR ו-BiDi) | Ch. 2: Foundations of Bidirectional Typography | Unicode BiDi Algorithm (UAX #9), Hebrew vs. Arabic script requirements (cursive shaping, diacritics), LTR islands (code, URLs, math), **Table 1** (Trilingual Typographic Rules & Defect Taxonomy) | 4.0 |
| `chapters/ch03_lualatex_architecture.tex` | פרק 3: תשתית הוצאה לאור מודרנית ב-LuaLaTeX | Ch. 3: Modern Publishing Infrastructure with LuaLaTeX | LuaLaTeX & HarfBuzz engine rationale, custom `rtlshield.cls` class architecture, font & `babel` setup, modular chapter architecture, reproducible compilation | 3.5 |
| `chapters/ch04_multi_agent_architecture.tex` | פרק 4: ארכיטקטורת המערכת הרב-סוכנית | Ch. 4: The Multi-Agent System Architecture | Roles and handoff contracts of Master, Researcher, Writer, Detector, and Fixer; **Original TikZ Block Diagram** of the workflow & feedback loop; **Table 2** (Agent Responsibility Matrix) | 4.0 |
| `chapters/ch05_qa_skills_metrics.tex` | פרק 5: מיומנויות אבטחת איכות (QA Skills) ומודל המדידה | Ch. 5: Reusable QA Skills & Quantitative Quality Model | Specification of Antigravity-native reusable QA Skills (`.agents/skills/`), error-driven Skill improvement loop, severity rubric; **Mathematical Equations** (Weighted Defect Density, Composite Quality Score, Convergence Rate) | 4.0 |
| `chapters/ch06_empirical_evaluation.tex` | פרק 6: יישום אמפירי: עבודת הסוכנים, פרומפטים אמיתיים וממצאי QA | Ch. 6: Empirical Evaluation: Agent Work, Real Prompts & QA Findings | Case study on building this book & the real error find-and-fix test; documented **real prompts**, real **`agymesh` inter-agent handoffs**, real before/after QA findings (Hebrew, Arabic, English, layout, citations); **Python-Generated Chart(s)** from real QA log data | 4.5 |
| `chapters/ch07_conclusions.tex` | פרק 7: סיכום, מגבלות ומבט לעתיד | Ch. 7: Conclusions, Limitations & Future Work | Key lessons learned, current LLM limitations on RTL/BiDi content, future extensions | 2.0 |
| `bibliography/references.bib` | ביבליוגרפיה | Bibliography | Strictly verified academic, Unicode, and LaTeX technical references formatted via BibLaTeX/Biber | 1.5 |
| **Total Target** | | | **Balanced within the 25–30 page target band** | **~29.5** |

> **Page Budget Note:** Target range is **25–30 pages inclusive** (ideally 27–30 pages). Chapter lengths may be tuned by ±0.5 pages during final typesetting without removing any required technical element.

---

## 5. Multi-Agent Workflow & `agymesh` Communication Overview

RTLShield AI organizes document production and verification into five distinct agent roles that are **configured and wired for real inter-agent communication via `agymesh` (following the professor's `agymesh` repository structure) before starting the prototype**, ensuring the agents actively collaborate on both the prototype and the full book (full technical interfaces and `agymesh` team config plan are specified in [TRD.md](./TRD.md)):

1. **Master (Orchestrator & Gatekeeper):** Owns the plan, dispatches tasks via `agymesh`, coordinates version control and quality gates, and grants final sign-off.
2. **Researcher (Domain & Citation Specialist):** Researches BiDi standards, LuaLaTeX best practices, and multi-agent QA literature; delivers strictly verified bibliographic entries and technical briefs to Master/Writer over `agymesh`.
3. **Writer (Hebrew LaTeX Author):** Drafts modular chapter `.tex` files, tables, equations, and TikZ specifications in clear academic Hebrew following `rtlshield.cls` conventions and hands off drafts for QA via `agymesh`.
4. **Detector (QA Auditor):** Runs deterministic checks and reusable QA Skills against `.tex` sources, compilation logs, and rendered PDF pages; transmits structured defect reports to Fixer and Master via `agymesh`—never silently modifying source files.
5. **Fixer (Remediation Engineer):** Receives defect reports via `agymesh`, applies targeted minimal patches, documents each fix, and notifies Detector/Master over `agymesh` for re-verification.

All agent work, real `agymesh` exchanges, and QA results are preserved in `qa_evidence/` as first-class project documentation.

---

## 6. Measurable Acceptance Criteria

Every criterion below is binary (Pass/Fail) or quantitatively bounded and will be verified prior to final submission.

### 6.1 Document Structure & Scope
- **AC-01 (Page Count):** Final compiled PDF contains **between 25 and 30 pages** (inclusive), verified via `pdfinfo` / PDF page count.
- **AC-02 (Mandatory Front & Back Matter):** PDF includes a dedicated **Title Page** (with project name, group code `zai-mona`, authors, course/instructor, institution), **Abstract**, auto-generated **Table of Contents** with accurate page numbers, and **Bibliography**.
- **AC-03 (Modular Chapter Architecture):** Every chapter resides in its own separate `.tex` file under `book/chapters/` and is included from `book/main.tex` via `\include` or `\input`.
- **AC-04 (Custom Document Class):** Book compiles using a project-authored custom class (`book/rtlshield.cls`), not an unmodified standard class alone.

### 6.2 Technical & Visual Requirements
- **AC-05 (LuaLaTeX Clean Build):** Full document compiles cleanly via `lualatex` + `biber` with **0 fatal errors**, **0 undefined references (`??`)**, **0 undefined citations**, and **0 missing glyph warnings** for Hebrew, Arabic, and Latin characters.
- **AC-06 (Python-Generated Chart):** At least **1 publication-grade chart** is generated programmatically by a committed Python script (`.py`) from real project QA data, embedded cleanly in the PDF with legible labels and no text overlap.
- **AC-07 (Tables & Mathematical Equations):** Book contains at least **1 properly formatted table** (RTL-aligned, crisp rules, no column overflow) and at least **1 numbered mathematical equation** referenced in prose and typeset with valid LTR math semantics inside the RTL flow.
- **AC-08 (Original TikZ Block Diagram):** Book contains at least **1 original TikZ block diagram** depicting the RTLShield AI multi-agent architecture, compiled natively inside LuaLaTeX with zero clipping, overlapping labels, or unintended RTL coordinate mirroring.

### 6.3 RTL, LTR & BiDi Typography Quality
- **AC-09 (Hebrew/Arabic/English Script Fidelity):** All Hebrew text flows RTL with proper punctuation; all Arabic examples render with proper contextual letter joining (HarfBuzz shaping) and zero disconnected/fallback boxes; all English phrases, acronyms, URLs, and code blocks render LTR cleanly without corrupting surrounding Hebrew punctuation.
- **AC-10 (Layout Hygiene):** Visual audit of 100% of PDF pages confirms **0 severe overfull `\hbox` (> 6pt)**, **0 clipped margins/tables/diagrams**, **0 orphaned headings** at page bottoms, and consistent headers, footers, and page numbering.

### 6.4 Bibliography, Multi-Agent Workflow & Authenticity
- **AC-11 (100% Verified Bibliography):** Every entry in `references.bib` is independently verified (author, title, year, venue/standard, and live DOI/URL or authoritative ISBN/spec), with **0 unverified or placeholder citations** and **100% of cited keys resolving cleanly**.
- **AC-12 (Five-Agent `agymesh` Setup & Antigravity-Native QA Skills):** All five agent setups (`agymesh/` team config based on the professor's repository + `agents/*.md`) and at least **4 Antigravity-discoverable reusable QA Skills** (`.agents/skills/<name>/SKILL.md` with valid YAML frontmatter) exist in the repository, are configured *before* the prototype, are iteratively improved based on real discovered errors (logged in `qa_evidence/skills_evolution.md`), and are documented in the book.
- **AC-13 (Real Prompts & Organic vs. Seeded QA Findings):** Original user-saved prompts are archived in `prompts/`, and the repository + Chapter 6 document **authentic prompts** and **authentic organic QA findings** discovered during book production—strictly separated from intentionally created test errors—with **0 fabricated results**.
- **AC-14 (Real `agymesh` Communication & Agent Work Documentation):** Agents communicate via real **`agymesh`** handoffs during prototype and book execution; real `agymesh` logs and structured documentation summarizing each agent's actual work and QA results are committed under `qa_evidence/`.
- **AC-15 (Small Real Error Find-and-Fix Test — Seeded vs. Organic Separation):** A small, reproducible multilingual test document (`prototype/error_test/`) with **intentionally created (seeded) test errors** is audited by RTLShield (`Detector` → `agymesh` → `Fixer` → `Detector` re-check), producing verifiable before/after `.tex` diffs, build logs, and rendered PDF proof, while being explicitly labeled and kept separate from real organic errors found during book production.

### 6.5 Teamwork, GitHub Presentation & Moodle Submission
- **AC-16 (Real Teamwork & Dual-Student Git History):** Repository Git history verifies substantive, distinct commits authored by **both students** (Student A and Student B) across planning, implementation, QA, and documentation.
- **AC-17 (Professional GitHub `README.md` with Screenshots):** Root `README.md` clearly documents the project overview, architecture, `agymesh` multi-agent workflow, reproducible build instructions, QA findings summary, and embeds real screenshots (rendered book pages, TikZ diagram, Python chart, and real error find-and-fix results), using GitHub-friendly relative links across all docs.
- **AC-18 (GitHub Final Book & Individual `zai-mona-ex02.pdf` Moodle Submission):** The final compiled 25–30 page Hebrew PDF book and complete project artifacts are published on the shared GitHub repository (verified via a **GitHub access check**), and **each student (Student A and Student B) separately submits `zai-mona-ex02.pdf`** (created from the **official Word template**, including **self-assessment** and GitHub link) on Moodle.

---

## 7. Small Testable Prototype & Real Error Find-and-Fix Test (Summary)

**Sequencing Principle:** Agent setup (`Master`, `Researcher`, `Writer`, `Detector`, `Fixer`), `agymesh` communication wiring, and core QA Skills are completed **first (Phase 1)** so the configured agents actively collaborate to build and verify the prototype in **Phase 2**.

Before writing the full 25–30 page book, the agents and team will build and validate:
1. **A Small Testable Prototype (~3–4 pages)** exercising every high-risk technical dependency end-to-end:
   - Minimal `rtlshield.cls` + `main_proto.tex` compiled with **LuaLaTeX + Biber**
   - Title block, mini TOC, and **one short sample chapter** containing real Hebrew prose, an Arabic sentence (verifying HarfBuzz joining), and inline English/code snippets
   - **One minimal TikZ diagram** (verifying LTR-safe TikZ rendering inside an RTL document)
   - **One sample table** and **one numbered mathematical equation**
   - **One Python-generated diagnostic chart** (explicitly labeled as a prototype pipeline test)
   - **At least two verified bibliographic entries** cited in text
2. **A Small Real Error Find-and-Fix Test (`prototype/error_test/`):**
   - A compact 1–2 page trilingual LaTeX test document containing **intentionally created (seeded) test defects** (e.g., unwrapped English/URL corrupting Hebrew BiDi punctuation, misconfigured/disconnected Arabic script rendering, mirrored brackets, an overfull `\hbox`, or a broken citation key)—explicitly tagged as seeded test cases and kept strictly separate from real organic defects discovered during actual book production.
   - Executed end-to-end by RTLShield's real agents over `agymesh`: **Detector** discovers and reports the seeded defects → sends report via `agymesh` to **Fixer** → **Fixer** repairs the document → **Detector** re-verifies a clean build → before/after diffs, logs, and screenshots are saved as validation proof.

Full execution steps and graduation gates are detailed in [TRD.md](./TRD.md), [PLAN.md](./PLAN.md), and [TODO.md](./TODO.md).
