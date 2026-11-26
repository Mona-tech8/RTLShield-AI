# Task Backlog & Tracking Board (TODO) — RTLShield AI

- **Project Name:** RTLShield AI (`zai-mona`)
- **Course:** Assignment 02 — Dr. Yoram Segal, Bar-Ilan University
- **Status Legend:** `[ ]` Not Started | `[~]` In Progress | `[x]` Completed | `[!]` Blocked
- **Honesty Policy:** No task is marked `[x]` unless the corresponding file, build, or verification step has actually been executed and verified. At the end of Planning Phase 0, **no prototype, book chapters, agents, or tests have been run yet**.

---

## Phase 0: Project Planning & Governance
- [x] **T-001** — Create & align [PRD.md](./PRD.md) (v1.2: project goals, Hebrew book TOC, `agymesh` multi-agent workflow, Antigravity-native QA Skills & evolution, real error find-and-fix test, GitHub README + final book on GitHub, separate individual Moodle reporting PDFs, `AC-01`–`AC-18`).
- [x] **T-002** — Create & align [TRD.md](./TRD.md) (v1.1: updated phases, repo architecture, `agymesh` 5-agent team config plan based on professor's repo, Antigravity `.agents/skills/` format + error-driven Skill improvement loop, Phase 2 prototype + real error test, `AC-01`–`AC-18` traceability).
- [x] **T-003** — Create & align [PLAN.md](./PLAN.md) (v1.2: dual-student Git teamwork, Phase 1 `agymesh` & Antigravity Skills before prototype, Phase 2 prototype + real error find-and-fix test, Skill evolution logging, GitHub book/README + separate Moodle reporting PDFs).
- [x] **T-004** — Create & align [TODO.md](./TODO.md) (Actionable backlog across Phases 0–5 with GitHub-friendly relative links and `AC-01`–`AC-18` verification checklist).
- [ ] **T-005** — Both students (Student A & Student B) review, approve, and commit their initial planning review/sign-off to Git.

---

## Phase 1: Agent Setup, `agymesh` Team Configuration & Antigravity QA Skills *(Before Prototype)*
- [ ] **T-101** — Verify GitHub repository setup and distinct Git author configurations (`user.name`, `user.email`) so both Student A and Student B make real, traceable commits from Day 1. *(Owner: Both)*
- [ ] **T-102** — Verify local toolchain on both students' machines: `lualatex --version`, `biber --version`, `python --version`, Hebrew/Arabic/Latin/Monospace OpenType fonts, and clone/inspect Dr. Yoram Segal's official `agymesh` repository. *(Owner: Both)*
- [x] **T-103** — Author all five agent charter files in `agents/` (`master.md`, `researcher.md`, `writer.md`, `detector.md`, `fixer.md`) and build the 5-agent team configuration under `agymesh/` following the professor's `agymesh` schema and routing rules ([TRD.md](./TRD.md) §4.2). *(Owner: Student B)*
- [ ] **T-104** — Configure real inter-agent communication between all five agents using **`agymesh`** and verify live message routing with a documented connectivity smoke check logged to `qa_evidence/agymesh_logs/`. *(Owner: Student B / Verified by Student A)*
- [x] **T-105** — Author Antigravity-native reusable QA Skills under **`.agents/skills/`** (each with valid YAML frontmatter `name` & `description` plus progressive-disclosure `references/`/`scripts/` as needed) and verify Antigravity discovers them:
  - `.agents/skills/bidi-typography-qa/SKILL.md`
  - `.agents/skills/latex-build-layout-qa/SKILL.md`
  - `.agents/skills/citation-verifier/SKILL.md`
  - `.agents/skills/trilingual-terminology-qa/SKILL.md`
  - `.agents/skills/visual-pdf-audit/SKILL.md`
  *(Owner: Student B)*
- [ ] **T-106** — Create `scripts/check_latex_log.py` (linked from `.agents/skills/latex-build-layout-qa/SKILL.md`) to parse LuaLaTeX/Biber logs for errors, missing glyphs, undefined references/citations, and overfull hboxes. *(Owner: Student B)*
- [ ] **T-107** — Initialize `prompts/` (for original prompts saved directly by the students) and `qa_evidence/` logging structure: `prompts_log.md`, `qa_findings.csv` (with `error_origin` separating `seeded_test` from `organic_production`), `agymesh_logs/`, `qa_reports/`, `agent_work_summary.md`, and `skills_evolution.md`. *(Owner: Both)*
- [ ] **T-108** — **Phase 1 Gate Review:** Confirm all 5 agents are configured from the professor's `agymesh` repo, real `agymesh` communication works, Antigravity discovers all 5 `.agents/skills/` QA Skills, and both students have real Git commits before starting the prototype. *(Owner: Master / Both)*

---

## Phase 2: Small Testable Prototype & Real Error Find-and-Fix Test *(Agent-Driven)*
- [ ] **T-201** — `Master` dispatches prototype tasks to `Researcher` and `Writer` via **`agymesh`** (log real messages in `qa_evidence/agymesh_logs/`). *(Owner: Master / Both)*
- [ ] **T-202** — Initialize minimal `book/rtlshield.cls` with `babel` (`bidi=basic`), `fontspec`, HarfBuzz Arabic shaping, and helper macros (`\en{}`, `\ar{}`, `arabicsample`, `ltrcode`). *(Owner: Student A / Writer)*
- [ ] **T-203** — Create `prototype/main_proto.tex` and `prototype/ch_proto_sample.tex` exercising Hebrew prose, Arabic script sentence, inline English terms, code block, 1 small RTL table, and 1 numbered equation. *(Owner: Student A / Writer)*
- [ ] **T-204** — Add minimal 3–5 node LTR-safe TikZ block diagram to prototype and verify unmirrored arrows and Hebrew labels. *(Owner: Student A / Writer)*
- [ ] **T-205** — Create `prototype/scripts/generate_proto_chart.py` to generate a labeled *"Prototype Pipeline Test"* PDF chart and embed it cleanly in `ch_proto_sample.tex`. *(Owner: Student B)*
- [ ] **T-206** — `Researcher` supplies 2 verified real references in `prototype/proto_refs.bib` (e.g., Unicode UAX #9 and LuaTeX Manual) and hands off via `agymesh` to `Writer`. *(Owner: Student B / Researcher)*
- [ ] **T-207** — Create `scripts/build.ps1` and run full prototype compilation (`lualatex` → `biber` → `lualatex` → `lualatex`). *(Owner: Student A)*
- [ ] **T-208** — **Small Real Error Find-and-Fix Test (`prototype/error_test/`):** Create a compact 1–2 page multilingual test document containing **intentionally created (`seeded_test`) test errors** (e.g., unwrapped English/URL breaking Hebrew punctuation, broken Arabic shaping, mirrored brackets, overfull `\hbox`, undefined citation) and capture the failing "before" build/PDF. *(Owner: Student A)*
- [ ] **T-209** — Run the real RTLShield QA loop on `prototype/error_test/` (tagged `seeded_test`) and `prototype/` (any organic defects tagged `organic_production`): `Detector` invokes `.agents/skills/` QA Skills → sends structured defect report via **`agymesh`** to `Fixer` → `Fixer` patches the defects → `Detector` re-verifies clean rebuild; refine any `.agents/skills/` check that missed or under-specified an error, re-verify detection, and archive before/after `.tex` diffs, compile logs, PDF screenshots, `agymesh` transcript, and `skills_evolution.md` entry in `qa_evidence/`. *(Owner: Both — Detector & Fixer)*
- [ ] **T-210** — **Phase 2 Gate Review:** Confirm Prototype DoD and Real Error Find-and-Fix Test DoD pass before full book production. *(Owner: Master / Both)*

---

## Phase 3: Production Book Infrastructure & Modular Chapter Production
- [ ] **T-301** — Finalize production `book/rtlshield.cls` (title page with group code `zai-mona` & both students' names/IDs, headers/footers, chapter headings, `promptbox`, `qafinding`, color palette, hyperlink styling). *(Owner: Student A)*
- [ ] **T-302** — Scaffold `book/main.tex`, `book/frontmatter/`, `book/chapters/ch01`–`ch07` stubs, and `book/bibliography/references.bib`. *(Owner: Student A)*
- [ ] **T-303** — Execute `Researcher` workflow via `agymesh` to assemble and verify core bibliography entries in `book/bibliography/references.bib`. *(Owner: Both — Researcher)*
- [ ] **T-304** — Draft Frontmatter (`titlepage.tex`, `abstract.tex`) and verify TOC generation. *(Owner: Student A — Writer)*
- [ ] **T-305** — Research, draft, detect, and fix via `agymesh`: **Chapter 1** (`ch01_introduction.tex`, ~3 pages). *(Owner: Student A Writer / Student B Detector)*
- [ ] **T-306** — Research, draft, detect, and fix via `agymesh`: **Chapter 2** (`ch02_bidi_typography.tex`, ~4 pages, including Table 1 and verified Hebrew/Arabic/English examples). *(Owner: Student A Writer / Student B Detector)*
- [ ] **T-307** — Research, draft, detect, and fix via `agymesh`: **Chapter 3** (`ch03_lualatex_architecture.tex`, ~3.5 pages). *(Owner: Student A Writer / Student B Detector)*
- [ ] **T-308** — Design and verify **Original TikZ Block Diagram** (`book/figures/tikz_architecture.tex`) depicting the 5-agent + `agymesh` + QA Skills workflow, and complete **Chapter 4** (`ch04_multi_agent_architecture.tex`, ~4 pages, integrating TikZ diagram and Table 2). *(Owner: Student A TikZ / Student B Ch. 4 Writer)*
- [ ] **T-309** — Research, draft, detect, and fix via `agymesh`: **Chapter 5** (`ch05_qa_skills_metrics.tex`, ~4 pages, documenting QA Skills and formal mathematical equations $D_w$, $Q$, $\rho_t$). *(Owner: Student B Writer / Student A Detector)*

---

## Phase 4: Empirical Evaluation, Agent/QA Documentation, Real Charts & Conclusions
- [ ] **T-401** — Audit `prompts/`, `qa_evidence/prompts_log.md`, `qa_evidence/agymesh_logs/`, `qa_evidence/skills_evolution.md`, and `qa_evidence/qa_findings.csv` to verify 100% factual accuracy, Git traceability, and strict separation between `seeded_test` and `organic_production` rows. *(Owner: Both)*
- [ ] **T-402** — Complete `qa_evidence/agent_work_summary.md` documenting each agent's real work, real `agymesh` collaborations, and QA outcomes across prototype, error test, and book chapters. *(Owner: Student B)*
- [ ] **T-403** — Implement and run `scripts/generate_qa_charts.py` reading strictly from `organic_production` rows in `qa_evidence/qa_findings.csv` (excluding intentionally seeded test errors) to generate publication-grade PDF chart(s) in `book/figures/generated/`. *(Owner: Student B)*
- [ ] **T-404** — Draft, detect, and fix via `agymesh`: **Chapter 6** (`ch06_empirical_evaluation.tex`, ~4.5 pages) documenting the seeded error find-and-fix test separately from real organic book-production QA findings, plus real `agymesh` agent exchanges, real prompts (`prompts/`), error-driven QA Skill improvements, Table 3, and the Python-generated chart(s). *(Owner: Student B Writer / Student A Detector)*
- [ ] **T-405** — Draft, detect, and fix via `agymesh`: **Chapter 7** (`ch07_conclusions.tex`, ~2 pages). *(Owner: Student B Writer / Student A Detector)*

---

## Phase 5: Full-Book QA, GitHub Publication (`README.md` + Final Book) & Individual Moodle Reporting PDFs
- [ ] **T-501** — Compile full book from clean workspace (`lualatex` → `biber` → `lualatex` → `lualatex`) on **both students' machines**, verify 0 errors / 0 missing glyphs / 0 undefined references or citations, and commit final `book/main.pdf` to GitHub. *(Owner: Both)*
- [ ] **T-502** — Run all 5 Antigravity QA Skills (`.agents/skills/`) across the complete book via `Detector` → `agymesh` → `Fixer`, resolve all Critical and Major defects, and log any final Skill refinements in `qa_evidence/skills_evolution.md`. *(Owner: Both)*
- [ ] **T-503** — Perform page-count tuning so final PDF sits cleanly within **25–30 pages**. *(Owner: Student A)*
- [ ] **T-504** — Conduct 100% page-by-page visual inspection of the final PDF (margins, Arabic joining, BiDi punctuation, TikZ diagram, Python chart, tables, equations, headers/footers). *(Owner: Both)*
- [ ] **T-505** — Capture high-resolution real screenshots into `docs/screenshots/` (Title Page, Hebrew/Arabic/English BiDi page, TikZ diagram, Python chart, Real Error Find-and-Fix before/after, `agymesh` workflow). *(Owner: Student A)*
- [ ] **T-506** — Write professional GitHub root **`README.md`** embedding real screenshots with GitHub-friendly relative links and covering project overview, direct link to the final book PDF on GitHub, architecture, `agymesh` multi-agent setup, Antigravity QA Skills & evolution, build instructions, agent/QA results, and team credits (`zai-mona`). *(Owner: Student B)*
- [ ] **T-507** — Audit Git commit history (`git shortlog -sn`) to verify genuine, substantive commits from **both Student A and Student B**, confirm zero local `file://` links remain in markdown docs, and verify GitHub rendering of `README.md`, screenshots, and final `book/main.pdf`. *(Owner: Both)*
- [ ] **T-508** — **Individual Moodle Submission (Student A):** Complete the **official Word template** (including **self-assessment** and **GitHub access check** confirming the repo & final book PDF are accessible), export as **`zai-mona-ex02.pdf`**, and submit separately on Moodle. *(Owner: Student A)*
- [ ] **T-509** — **Individual Moodle Submission (Student B):** Complete the **official Word template** (including **self-assessment** and **GitHub access check** confirming the repo & final book PDF are accessible), export as **`zai-mona-ex02.pdf`**, and submit separately on Moodle. *(Owner: Student B)*

---

## Final Acceptance Criteria Verification Checklist (From [PRD.md](./PRD.md))
*(All unchecked until actually verified in Phase 5)*
- [ ] **AC-01:** Final PDF is 25–30 pages inclusive.
- [ ] **AC-02:** Title page, Abstract, auto-generated TOC, and Bibliography are present and accurate.
- [ ] **AC-03:** Separate `.tex` file exists for every chapter.
- [ ] **AC-04:** Custom `rtlshield.cls` document class is used.
- [ ] **AC-05:** Clean `lualatex` + `biber` compilation with 0 errors and 0 missing glyphs.
- [ ] **AC-06:** At least 1 Python-generated chart from real QA data is embedded cleanly.
- [ ] **AC-07:** At least 1 formatted table and 1 numbered mathematical equation are present.
- [ ] **AC-08:** At least 1 original TikZ block diagram is compiled natively with no mirroring/clipping issues.
- [ ] **AC-09:** Hebrew RTL, Arabic HarfBuzz contextual shaping, and English LTR/code typography verified clean.
- [ ] **AC-10:** Visual audit of 100% of pages confirms 0 severe layout/overfull issues.
- [ ] **AC-11:** 100% of bibliography entries verified against real sources.
- [ ] **AC-12:** All 5 agent setups (`agymesh/` from professor's repo + `agents/*.md`) and Antigravity-native QA Skills (`.agents/skills/*/SKILL.md`) exist, are configured *before* prototype, are improved after real errors (`skills_evolution.md`), and are documented in the book.
- [ ] **AC-13:** Original user-saved prompts exist in `prompts/`, and real prompts + organic production QA findings are documented separately from seeded test errors with 0 fabricated data.
- [ ] **AC-14:** Real `agymesh` inter-agent communication logs and structured documentation of agents' work & QA results exist in `qa_evidence/`.
- [ ] **AC-15:** Small error find-and-fix test (`prototype/error_test/`) using intentionally created (`seeded_test`) errors proves RTLShield detects and fixes multilingual defects with before/after evidence, strictly separated from `organic_production` defects.
- [ ] **AC-16:** Git history confirms real, substantive commits authored by both students (Student A & Student B).
- [ ] **AC-17:** Professional GitHub `README.md` with embedded real screenshots and GitHub-friendly relative links is live and complete.
- [ ] **AC-18:** Final book PDF & full artifacts are published on GitHub (passing a **GitHub access check**), and both Student A and Student B separately submit **`zai-mona-ex02.pdf`** (from the **official Word template**, including **self-assessment**) on Moodle.
