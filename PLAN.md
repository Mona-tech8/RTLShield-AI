# Project Execution Plan (PLAN) — RTLShield AI

- **Project Name:** RTLShield AI
- **Group Code:** `zai-mona`
- **Team:** Two Students — Student A & Student B (Bar-Ilan University, Assignment 02 for Dr. Yoram Segal)
- **Document Status:** Draft v1.2 (Planning Phase Only — no agents configured, no prototype, chapters, or tests have been run yet)
- **Companion Documents:** [PRD.md](./PRD.md), [TRD.md](./TRD.md), [TODO.md](./TODO.md)

---

## 1. Team Collaboration & Role Allocation (Group `zai-mona`)

Because two students share end-to-end ownership of RTLShield AI, work is divided cleanly by primary track while ensuring **mutual peer review** on every milestone:

| Area | Primary Owner | Secondary / Reviewer |
|---|---|---|
| **Planning & Master Orchestration** | Student A & Student B (joint gate decisions) | Mutual sign-off |
| **5-Agent Setup & Real `agymesh` Team Configuration (based on professor's repo)** | Student B (config & messaging setup) | Student A (verification & live handoff review) |
| **LaTeX Class (`rtlshield.cls`), LuaLaTeX/BiDi Setup & TikZ Diagram** | Student A | Student B |
| **Python Scripts (Charting, Log Scanner) & Antigravity QA Skills (`.agents/skills/`)** | Student B | Student A |
| **Small Real Error Find-and-Fix Test (`prototype/error_test/`)** | Student A (trilingual test fixture) & Student B (Detector/Fixer run via `agymesh`) | Mutual audit of before/after proof |
| **Research & Verified Bibliography (`references.bib`)** | Shared (split by chapter domain) | Cross-verified via `citation-verifier` |
| **Chapter Authoring (Writer Workflow)** | Student A: Frontmatter, Ch. 1, Ch. 2, Ch. 3 | Student B: Ch. 4, Ch. 5, Ch. 6, Ch. 7 |
| **Independent QA Detection (Detector Workflow)** | Cross-review: Student B runs Detector on Student A's chapters; Student A runs Detector on Student B's chapters | Both review final full-book QA pass |
| **Agent Work, `agymesh` Logs, Prompts, QA Findings & Skill Evolution** | Both log every real prompt, `agymesh` handoff, QA defect, and Skill refinement as it occurs | Joint audit before Ch. 6 drafting |
| **GitHub `README.md` with Screenshots, Final Book on GitHub & Separate Moodle Reporting PDFs** | Student A (screenshots + final book PDF on GitHub + own Moodle reporting PDF) & Student B (`README.md` + own Moodle reporting PDF) | Joint final verification before individual Moodle uploads |

### 1.1 Real Teamwork & Git Commit Discipline
- **Authentic Dual-Student Commit History:** Both Student A and Student B configure their own real Git author name/email and push substantive, meaningful commits across their owned phases (planning, agent setup, LaTeX, scripts, QA, README). Single-author repositories or bulk "dump" commits at the end are explicitly avoided.
- **Branching & Peer Review:** `main` remains compilable at all times after Phase 2. Feature work happens on short-lived branches (`setup/agents-agymesh`, `proto/vertical-slice`, `test/real-error-fix`, `ch/02-bidi`, `docs/readme-screenshots`), merged via Pull Requests reviewed by the other student.
- **Atomic Evidence Commits:** Every QA pass commits the Detector report (`qa_evidence/qa_reports/`) and `agymesh` exchange log *before* the Fixer commits remediation patches, creating verifiable before/after traceability in Git history.
- **No Unverified Claims:** Neither student nor any agent marks a checklist item complete without an inspectable file, build log, or rendered PDF proof.

---

## 2. Phased Delivery Roadmap

### Phase 0: Project Planning & Governance *(Current Phase)*
- **Objective:** Establish shared requirements, technical architecture, TOC, agent charters, acceptance criteria, Moodle submission checklist, and phased ordering (agents first, then prototype).
- **Outputs:** `PRD.md`, `TRD.md`, `PLAN.md`, `TODO.md`.
- **Exit Gate:** Both students review and approve the updated planning documents via Git commits before setting up agents or writing LaTeX.

### Phase 1: Agent Setup, `agymesh` Team Configuration & Antigravity QA Skills *(Before Prototype)*
- **Objective:** Set up and wire all five AI agents (`master`, `researcher`, `writer`, `detector`, `fixer`) with **real inter-agent communication using `agymesh` (following Dr. Yoram Segal's `agymesh` repository)**, install **Antigravity-native reusable QA Skills (`.agents/skills/`)**, and verify the local toolchain—*before* building the prototype so the agents can actively work on it.
- **Key Activities:**
  - Verify Git remote/branch setup and distinct Git identities for both Student A and Student B.
  - Verify local toolchain on both students' machines (`lualatex`, `biber`, `python`, Hebrew/Arabic/Latin OpenType fonts, and Dr. Yoram Segal's `agymesh` repository setup).
  - Create all 5 agent charters (`agents/master.md`, `researcher.md`, `writer.md`, `detector.md`, `fixer.md`) and instantiate the 5-agent team configuration under `agymesh/` strictly matching the professor's `agymesh` schema and routing rules (see [TRD.md](./TRD.md) §4.2).
  - Verify live inter-agent messaging across all 5 agents using **`agymesh`** with a documented connectivity smoke check (no fake task outputs).
  - Author all 5 Antigravity-discoverable QA Skills under **`.agents/skills/<skill-name>/SKILL.md`** (`bidi-typography-qa`, `latex-build-layout-qa`, `citation-verifier`, `trilingual-terminology-qa`, `visual-pdf-audit`) with valid YAML frontmatter (`name`, `description`), progressive-disclosure `references/`/`scripts/` folders, plus `scripts/check_latex_log.py`. Verify Antigravity discovers them cleanly.
  - Initialize `prompts/` (for original prompts saved directly by the students) and `qa_evidence/` templates: `prompts_log.md`, `qa_findings.csv` (with `error_origin` column separating `seeded_test` from `organic_production`), `agymesh_logs/`, `agent_work_summary.md`, and `skills_evolution.md`.
- **Exit Gate:** All 5 agents are configured from the professor's `agymesh` repo template, real `agymesh` messaging between agents is verified, Antigravity discovers all 5 `.agents/skills/` QA Skills, and both students have committed setup work to Git.

### Phase 2: Small Testable Prototype & Real Error Find-and-Fix Test *(Agent-Driven)*
- **Objective:** Have our newly configured agents collaborate via **`agymesh`** to prove the full LuaLaTeX/BiDi stack on a **3–4 page prototype** AND execute a **small real test** demonstrating how RTLShield detects and fixes authentic multilingual document errors.
- **Why Prototype + Real Error Test Together?** Validating LuaLaTeX + `babel` RTL + HarfBuzz Arabic shaping + TikZ + Python charts + Biber alongside a real `Detector` → `agymesh` → `Fixer` error-remediation test de-risks both the publishing stack and the multi-agent QA loop before investing in 25–30 pages of prose.
- **Part A — Small Testable Prototype (`prototype/`):**
  - `Master` dispatches prototype tasks to `Researcher` and `Writer` over `agymesh`.
  - Minimal `book/rtlshield.cls` + `prototype/main_proto.tex` + `prototype/ch_proto_sample.tex` (~3–4 pages total) testing Hebrew RTL prose, joined Arabic script, inline English/code snippets, 1 small RTL table, 1 numbered equation, 1 minimal LTR-safe TikZ diagram, 1 Python-generated *"Prototype Pipeline Test"* chart, and 2 verified BibLaTeX citations.
  - Built via `scripts/build.ps1` (`lualatex` → `biber` → `lualatex` → `lualatex`).
- **Part B — Small Real Error Find-and-Fix Test (`prototype/error_test/`):**
  - Create a compact 1–2 page trilingual Hebrew/Arabic/English LaTeX test fixture containing **intentionally created (seeded) test defects** (e.g., unwrapped English/URL breaking Hebrew RTL punctuation, misconfigured/disconnected Arabic shaping, mirrored parentheses, an overfull `\hbox`, and an undefined citation key). Tag every finding from this fixture as **`error_origin=seeded_test`** so it remains strictly separated from real organic defects discovered during actual book production (`error_origin=organic_production`).
  - Compile the "before" PDF/log, have **Detector** run the Antigravity QA Skills (`.agents/skills/`) and transmit the real defect report to **Fixer** over **`agymesh`**, have **Fixer** patch the defects and commit the fix, and have **Detector** re-compile and verify 0 remaining errors.
  - If any defect was missed or only caught manually, refine the relevant `.agents/skills/<skill-name>/SKILL.md` (or its `scripts/`/`references/`), re-verify detection on the failing case, and log the improvement in `qa_evidence/skills_evolution.md`.
  - Archive the before/after `.tex` diff, `.log` excerpts, rendered PDF screenshots, and real `agymesh` message log in `qa_evidence/`.
- **Exit Gate:** Prototype compiles with 0 errors (verified Arabic joining, unmirrored TikZ, legible Python chart, resolved citations) AND the real error find-and-fix test demonstrates end-to-end detection and remediation via `agymesh` with verifiable before/after artifacts.

### Phase 3: Production Book Infrastructure & Modular Chapter Production
- **Objective:** Promote prototype learnings into the production `book/` skeleton and produce Frontmatter + Chapters 1–5 using the full **`Master` → `Researcher` → `Writer` → `Detector` → `Fixer` → `Master`** loop over `agymesh`, with balanced Git commits from both students.
- **Key Activities:**
  - Harden `book/rtlshield.cls` (title page with group code `zai-mona` and both students' details, headers, footers, `promptbox`, `qafinding`, `arabicsample`, `ltrcode`) and scaffold `book/main.tex` + `book/chapters/ch01`–`ch07`.
  - Assemble and verify core entries in `book/bibliography/references.bib` via `Researcher` + `citation-verifier`.
  - **Batch A (Foundations — Student A Writer / Student B Detector):** Frontmatter + Ch. 1 (Introduction) + Ch. 2 (BiDi Typography + Table 1) + Ch. 3 (LuaLaTeX Architecture).
  - **Batch B (System & Metrics — Student B Writer / Student A Detector):** Ch. 4 (Multi-Agent Architecture + `agymesh` + Original TikZ Block Diagram + Table 2) + Ch. 5 (QA Skills + Mathematical Model Equations).
- **Important Rule:** Every real prompt, `agymesh` handoff, and QA defect caught during Batches A and B is logged immediately in `qa_evidence/`, and any newly discovered detection gap triggers an update to `.agents/skills/` documented in `qa_evidence/skills_evolution.md`.
- **Exit Gate:** Chapters 1–5 compile cleanly with 0 Critical/Major QA defects and full `agymesh`, QA, and Skill-evolution logs.

### Phase 4: Empirical Evaluation, Real Charts, Agent/QA Documentation & Conclusions
- **Objective:** Synthesize real agent work, `agymesh` communication logs, real error-test results, Skill improvements, and book QA findings into structured documentation, real Python chart(s), Chapter 6, and Chapter 7.
- **Key Activities:**
  - Audit `qa_evidence/prompts_log.md`, `qa_evidence/agymesh_logs/`, `qa_evidence/skills_evolution.md`, and `qa_evidence/qa_findings.csv` for 100% factual traceability.
  - Compile `qa_evidence/agent_work_summary.md` clearly documenting each of the 5 agents' real contributions, handoffs, and QA outcomes.
  - Run `scripts/generate_qa_charts.py` strictly against `organic_production` rows in `qa_findings.csv` to generate publication-grade empirical chart(s) (never mixing `seeded_test` errors into organic book-production defect counts).
  - Draft **Ch. 6 (Empirical Evaluation)** presenting (a) the seeded error find-and-fix validation test in its own clearly labeled section and (b) real organic book-production QA findings, real prompts (referencing `prompts/`), real `agymesh` agent collaboration excerpts, real QA Skill improvements, Table 3, and the Python-generated chart(s).
  - Draft **Ch. 7 (Conclusions, Limitations & Future Work)** grounded in real project lessons.
  - Run Detector → `agymesh` → Fixer cycle on Ch. 6 and Ch. 7.
- **Exit Gate:** All 7 chapters + frontmatter + bibliography exist, compile cleanly as one unified book, and match `qa_evidence/` 100%.

### Phase 5: Full-Book QA, GitHub Publication (`README.md` + Final Book) & Individual Moodle Reporting PDFs
- **Objective:** Complete full-book regression QA, publish the **final compiled book PDF and professional `README.md` with real screenshots on GitHub**, verify real dual-student Git history, and have **each student separately submit the official reporting PDF on Moodle**.
- **Key Activities:**
  - Tune spacing, float placement, and section pacing so total PDF length sits cleanly at **25–30 pages**.
  - Execute full `visual-pdf-audit` across 100% of rendered pages and final `citation-verifier` pass across `references.bib`.
  - Verify clean build from scratch (`lualatex` → `biber` → `lualatex` → `lualatex`) on **both students' machines** and commit the final compiled book PDF (`book/main.pdf`) to GitHub.
  - Capture crisp, real screenshots into `docs/screenshots/` (Title Page, Hebrew/Arabic/English BiDi spread, TikZ diagram, Python QA chart, Real Find-and-Fix before/after, and `agymesh` workflow output).
  - Write a professional root **`README.md`** embedding those screenshots (using GitHub-friendly relative links across all docs) and clearly explaining project goals, architecture, `agymesh` multi-agent setup, Antigravity QA Skills & evolution, build instructions, agent work & QA results, direct link to the final book PDF on GitHub, and team attribution (`zai-mona`).
  - Audit Git commit history (`git shortlog -sn`) to verify genuine, balanced contributions from both students, and verify zero local `file://` paths remain in any markdown file.
  - **Individual Moodle Submissions (`zai-mona-ex02.pdf`):** Each student (Student A and Student B) completes the **official Word template**, includes their **self-assessment** and a **GitHub access check** (verifying the repository and final book PDF are accessible for grading), exports it as **`zai-mona-ex02.pdf`**, and **submits it separately on Moodle** for Dr. Yoram Segal.
- **Exit Gate:** 100% pass on `AC-01` through `AC-18`, final book and professional `README.md` with screenshots live on GitHub (access verified), and both students' individual `zai-mona-ex02.pdf` reporting files verified and ready for separate Moodle submission.

---

## 3. Authentic Agent Work, `agymesh` & QA Evidence Logging Protocol

To satisfy the requirements for **real `agymesh` inter-agent communication, documentation of agents' work, real prompts, and real QA findings** with complete academic integrity:
1. **Original Prompts Archive (`prompts/`) & Prompt Log (`qa_evidence/prompts_log.md`):** Students save their original prompts directly in `prompts/`; `qa_evidence/prompts_log.md` indexes them with Prompt ID (`P-001`, `P-002`, ...), date, target Agent role, task/chapter, link to the original file in `prompts/`, and resulting artifact/commit.
2. **Real `agymesh` Communication Logs (`qa_evidence/agymesh_logs/`):** Preserves real inter-agent message transcripts/handoffs (sender agent, receiver agent, timestamp, task/defect ID, payload summary, and resulting action).
3. **QA Findings Ledger (`qa_evidence/qa_findings.csv`):** Structured table with columns:
   `defect_id, error_origin, iteration, chapter_or_file, line_or_page, skill_used, category, severity, summary, fix_commit, status`
   where `error_origin` strictly separates **`seeded_test`** (intentionally created errors in `prototype/error_test/`) from **`organic_production`** (real errors discovered during actual prototype/book production).
4. **Agent Work & QA Results Summary (`qa_evidence/agent_work_summary.md`):** Readable documentation summarizing what each of the 5 agents (`Master`, `Researcher`, `Writer`, `Detector`, `Fixer`) actually accomplished across the prototype, the real error find-and-fix test, and full book production, linked to exact commits and QA reports.
5. **QA Skill Evolution Log (`qa_evidence/skills_evolution.md`):** Tracks every real error-driven improvement made to `.agents/skills/<skill-name>/SKILL.md` (or its `scripts/`/`references/`)—recording the triggering `defect_id`, the detection gap, what changed in the Skill, and confirmation that the updated Skill catches the issue on re-test.
6. **Prohibition on Backfilling Fake Data:** Never fabricate prompts, `agymesh` exchanges, Skill refinements, or QA metrics. If a chapter compiles with fewer defects than expected, report the real count accurately.

---

## 4. Risk Register & Mitigation Plan

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy |
|---|---|---|---|---|
| **R-01** | Arabic characters render disconnected or as missing-glyph boxes in LuaLaTeX | High | High | Test `Renderer=HarfBuzz, Script=Arabic` with *Amiri* / *Noto Naskh Arabic* in Phase 2 Prototype & Error Test immediately. |
| **R-02** | TikZ diagram arrows or coordinates invert inside RTL Hebrew document | High | Medium | Always wrap `tikzpicture` inside an LTR language block (`otherlanguage{english}`) and localize only node text labels. |
| **R-03** | Hebrew text in Python (`matplotlib`) charts renders backwards (LTR) | High | Medium | Use `python-bidi` + `arabic-reshaper` with a Hebrew TTF font, or use clean English labels in the plot with a full Hebrew caption, verified visually in Phase 2. |
| **R-04** | Font mismatch between Student A and Student B Windows environments | Medium | High | Standardize on open-source bundled/documented fonts (Google Fonts / TeX Live built-ins) and verify build on both machines in Phases 1 & 2. |
| **R-05** | Final book page count drifts below 25 or above 30 pages | Medium | High | Track per-chapter page budgets continuously after each chapter merges; reserve Phase 5 for tuning. |
| **R-06** | Unverified or hallucinated bibliographic references | Medium | High | Enforce strict `Researcher` source-check + `Detector` `citation-verifier` gate before any `\cite` is merged. |
| **R-07** | Overfull `\hbox` caused by long English technical terms/URLs inside narrow Hebrew lines | High | Medium | Use `\url{}`/`xurl` line-breaking, `microtype` (where compatible), and automated log scanning via `scripts/check_latex_log.py`. |
| **R-08** | `agymesh` agent communication misconfiguration blocks handoffs between agents | Medium | High | Configure and smoke-test `agymesh` in **Phase 1** *before* prototype work starts; keep clear handoff schemas in `agents/*.md`. |
| **R-09** | Unbalanced Git commit history or missing Moodle submission requirements at deadline | Medium | High | Enforce per-phase commits from both Student A and Student B from Phase 1 onward; run the full Moodle & README checklist in Phase 5 well ahead of deadline. |

---

## 5. Definitions of Done (DoD)

### Agent Setup DoD (End of Phase 1)
- [ ] All 5 agent charters (`agents/*.md`), `agymesh/` team configuration (aligned to Dr. Yoram Segal's `agymesh` repo), and Antigravity-native QA Skills (`.agents/skills/*/SKILL.md` with valid YAML frontmatter) are committed to Git.
- [ ] Real inter-agent communication via **`agymesh`** is configured and verified between agents, and Antigravity discovers all 5 QA Skills cleanly.
- [ ] Both students have verified local toolchains (`lualatex`, `biber`, `python`, fonts) and distinct Git author identities with real commits.

### Prototype & Real Error Test DoD (End of Phase 2)
- [ ] `prototype/main_proto.tex` is built by the configured agents via `agymesh` and compiles cleanly (`lualatex` + `biber`) with 0 fatal errors.
- [ ] Rendered prototype PDF visually confirms Hebrew RTL, joined Arabic script, clean English LTR/code, unmirrored TikZ diagram, RTL table, LTR equation, embedded Python test chart, and 2 resolved citations.
- [ ] **Real Error Find-and-Fix Test (`prototype/error_test/`):** RTLShield's `Detector` detects the intentionally created (`seeded_test`) multilingual document errors using `.agents/skills/`, hands them off via `agymesh` to `Fixer`, `Fixer` resolves them, and `Detector` verifies a clean rebuild—with before/after diffs, logs, screenshots, and any Skill improvements archived in `qa_evidence/`, kept strictly separate from `organic_production` errors.

### Final Book on GitHub, README & Separate Moodle Reporting PDF DoD (End of Phase 5)
- [ ] All 18 Acceptance Criteria (`AC-01`–`AC-18`) in [PRD.md](./PRD.md) pass with verifiable evidence.
- [ ] Final 25–30 page Hebrew PDF book (`book/main.pdf`) is published on the shared GitHub repository, builds reproducibly on both students' machines, and passes 100% page-by-page visual inspection.
- [ ] Professional GitHub `README.md` with embedded real screenshots and GitHub-friendly relative links is live and verified on GitHub.
- [ ] Git history demonstrates real, substantive commits from both Student A and Student B.
- [ ] `prompts/` and `qa_evidence/` completely document the original user-saved prompts, agents' work, real `agymesh` logs, real organic QA results (separated from seeded test errors), and QA Skill evolution (`skills_evolution.md`), consistent with Chapters 5 and 6.
- [ ] **Each student (Student A and Student B) separately completes the official Word template (including self-assessment and GitHub access check), exports it as `zai-mona-ex02.pdf`, and submits it on Moodle.**
