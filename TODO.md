# Task Backlog & Tracking Board (TODO) — RTLShield AI

- **Project Name:** RTLShield AI (`zai-mona`)
- **Course:** Assignment 02 — Dr. Yoram Segal, Bar-Ilan University
- **Status Legend:** `[ ]` Not Started / Open | `[~]` In Progress | `[x]` Completed & Verified | `[!]` Blocked
- **Academic Transparency & Honesty Policy:**
  - Tasks are marked `[x]` only when verified against existing, tangible repository artifacts.
  - Initial planning tasks assigned roles between Student A and Student B as a planning baseline. However, empirical Git history confirms publication occurred via a consolidated single operator identity (`Mona <221707787+Mona-tech8@users.noreply.github.com>`). Unverified individual sub-contributions are not retroactively synthesized.

---

## Phase 0: Project Planning & Governance
- [x] **T-001** — Create & align [PRD.md](./PRD.md) (v1.2: project goals, Hebrew book TOC, `agymesh` multi-agent workflow, Antigravity-native QA Skills & evolution, real error find-and-fix test, GitHub README + final book on GitHub, separate individual Moodle reporting PDFs, `AC-01`–`AC-18`).
- [x] **T-002** — Create & align [TRD.md](./TRD.md) (v1.1: updated phases, repo architecture, `agymesh` 5-agent team config plan based on professor's repo, Antigravity `.agents/skills/` format + error-driven Skill improvement loop, Phase 2 prototype + real error test, `AC-01`–`AC-18` traceability).
- [x] **T-003** — Create & align [PLAN.md](./PLAN.md) (v1.2: dual-student Git teamwork plan, Phase 1 `agymesh` & Antigravity Skills before prototype, Phase 2 prototype + real error find-and-fix test, Skill evolution logging, GitHub book/README + separate Moodle reporting PDFs).
- [x] **T-004** — Create & align [TODO.md](./TODO.md) (Actionable backlog across Phases 0–5 with GitHub-friendly relative links and `AC-01`–`AC-18` verification checklist).
- [x] **T-005** — Finalize planning phase sign-off and align scope before commencing autonomous prototype development. *(Verified: Planning documents frozen)*

---

## Phase 1: Agent Setup, `agymesh` Team Configuration & Antigravity QA Skills *(Before Prototype)*
- [x] **T-101** — Configure repository Git author identity (`user.name` = `Mona`, `user.email` = `221707787+Mona-tech8@users.noreply.github.com`). Note: Git repository was authored and published under this primary operator identity. *(Verified in Git config & commit log)*
- [x] **T-102** — Verify local toolchain on execution host: `lualatex`, `biber`, `py`, Hebrew/Arabic/Latin/Monospace OpenType fonts, and inspect Dr. Yoram Segal's official `agymesh` repository architecture. *(Verified: Environment configured)*
- [x] **T-103** — Author all five agent charter files in `agents/` (`master.md`, `researcher.md`, `writer.md`, `detector.md`, `fixer.md`) and build the 5-agent team configuration under `agymesh/team.json` and `agymesh/config/` following the `agymesh` schema. *(Verified: Artifacts exist)*
- [x] **T-104** — Configure inter-agent communication between all five agents using `agymesh` and verify message routing with documented connectivity checks logged to `qa_evidence/agymesh_logs/`. *(Verified: `qa_evidence/agymesh_logs/journal.jsonl` contains 157 authentic transactions)*
- [x] **T-105** — Author Antigravity-native reusable QA Skills under `.agents/skills/` (each with valid YAML frontmatter `name` & `description`):
  - `.agents/skills/bidi-typography-qa/SKILL.md`
  - `.agents/skills/latex-build-layout-qa/SKILL.md`
  - `.agents/skills/citation-verifier/SKILL.md`
  - `.agents/skills/trilingual-terminology-qa/SKILL.md`
  - `.agents/skills/visual-pdf-audit/SKILL.md`
  *(Verified: All 5 Skills exist and operational)*
- [x] **T-106** — Document build and layout verification procedures in `.agents/skills/latex-build-layout-qa/SKILL.md` to parse LuaLaTeX/Biber logs for errors, missing glyphs, undefined citations, and overfull hboxes. *(Verified: Reflected in `qa_evidence/build_verified.log`)*
- [x] **T-107** — Initialize `prompts/` (authoritative verbatim prompt archive `rtlshield_original_prompts_verbatim.txt` + `README.md`) and `qa_evidence/` structure (`qa_findings.csv` strictly separating `seeded_test` from `organic_production`, `agymesh_logs/`, QA reports). *(Verified)*
- [x] **T-108** — **Phase 1 Gate Review:** Confirm all 5 agents configured, `agymesh` communication operational, all 5 QA Skills active, and evidence directories scaffolded before prototype authoring. *(Verified)*

---

## Phase 2: Small Testable Prototype & Real Error Find-and-Fix Test *(Agent-Driven)*
- [x] **T-201** — `Master` dispatches prototype tasks to `Researcher` and `Writer` via `agymesh` (logged in `qa_evidence/agymesh_logs/journal.jsonl`). *(Verified)*
- [x] **T-202** — Initialize minimal `book/rtlshield.cls` with `babel` (`bidi=basic`), `fontspec`, HarfBuzz Arabic shaping, and helper macros (`\en{}`, `\ar{}`, `arabicsample`, `ltrcode`). *(Verified: Class file created and functional)*
- [x] **T-203** — Create `prototype/main_proto.tex` and `prototype/ch_proto_sample.tex` exercising Hebrew prose, Arabic script sentence, inline English terms, code block, RTL table, and numbered equation. *(Verified: Compiled to 4-page and 5-page prototypes)*
- [x] **T-204** — Add LTR-safe TikZ block diagram to prototype and verify unmirrored arrows and Hebrew labels. *(Verified)*
- [x] **T-205** — Create `scripts/gen_proto_chart.py` and generate labeled PDF chart embedded in prototype. *(Verified: `prototype/figures/proto_chart.pdf` exists)*
- [x] **T-206** — `Researcher` supplies verified references in `prototype/proto_refs.bib` (Unicode UAX #9 Revision 51 and LuaTeX Manual) via `agymesh`. *(Verified)*
- [x] **T-207** — Execute full prototype compilation (`lualatex` → `biber` → `lualatex`). *(Verified: `prototype/main_proto.pdf` exists)*
- [x] **T-208** — **Small Real Error Find-and-Fix Test (`prototype/error_test/`):** Create compact multilingual test document containing **3 intentionally seeded test errors** (`DEF-SEED-001..003`: unisolated English punctuation flip, unjoined Arabic font boundary, broken citation key) and capture failing "before" artifacts. *(Verified: `prototype/error_test/error_test.pdf`)*
- [x] **T-209** — Run RTLShield QA loop on `prototype/error_test/` (`seeded_test`) and `prototype/` (`organic_production`): `Detector` audits defects $\to$ sends report via `agymesh` to `Fixer` $\to$ `Fixer` patches code $\to$ `Detector` re-verifies clean build. Archive before/after `.tex` diffs, compile logs, rendered previews, and `qa_findings.csv`. *(Verified: Documented in `qa_evidence/seeded_error_test_qa_report.md`)*
- [x] **T-210** — **Phase 2 Gate Review:** Confirm Prototype DoD and Real Error Find-and-Fix Test DoD pass before full book production. *(Verified)*

---

## Phase 3: Production Book Infrastructure & Modular Chapter Production
- [x] **T-301** — Finalize production `book/rtlshield.cls` (title page with group code `zai-mona`, Department of Management, Course: Generative AI, headers/footers, chapter headings, `tcolorbox` environments, color palette). *(Verified)*
- [x] **T-302** — Scaffold `book/main.tex`, `book/frontmatter/`, `book/chapters/ch01`–`ch07`, and `book/bibliography/references.bib`. *(Verified)*
- [x] **T-303** — Execute `Researcher` workflow via `agymesh` to assemble and verify 100% of bibliography entries in `book/bibliography/references.bib`. *(Verified: All entries cite real primary sources)*
- [x] **T-304** — Draft Frontmatter (`titlepage.tex`, `abstract.tex`) with TikZ Geometric Cover Motif ("From Chaos to Clarity") and auto-generated TOC. *(Verified)*
- [x] **T-305** — Research, draft, detect, and fix via `agymesh`: **Chapter 1** (`ch01_introduction.tex`, ~3 pages). *(Verified)*
- [x] **T-306** — Research, draft, detect, and fix via `agymesh`: **Chapter 2** (`ch02_bidi_typography.tex`, ~4 pages, including BiDi Error Lab, Table 2.1, and Reader Challenge "Can You Spot the Bug?"). *(Verified)*
- [x] **T-307** — Research, draft, detect, and fix via `agymesh`: **Chapter 3** (`ch03_lualatex_architecture.tex`, ~3.5 pages). *(Verified)*
- [x] **T-308** — Design and verify **Original TikZ Block Diagram** (`book/figures/tikz_architecture.tex`) and complete **Chapter 4** (`ch04_multi_agent_architecture.tex`, ~4 pages, including full-page Agent Black Box timeline figure). *(Verified)*
- [x] **T-309** — Research, draft, detect, and fix via `agymesh`: **Chapter 5** (`ch05_qa_skills_metrics.tex`, ~4 pages, documenting 5 QA Skills and formal mathematical formulas $D_w$, $Q$, $\rho_t$). *(Verified)*

---

## Phase 4: Empirical Evaluation, Agent/QA Documentation, Real Charts & Conclusions
- [x] **T-401** — Audit `prompts/`, `qa_evidence/agymesh_logs/journal.jsonl`, and `qa_evidence/qa_findings.csv` to verify factual accuracy and strict separation between `seeded_test` (3 defects) and `organic_production` (7 defects). *(Verified)*
- [x] **T-402** — Preserve complete `agymesh` peer-to-peer transaction logs and dispatch records in `qa_evidence/agymesh_logs/`. *(Verified)*
- [x] **T-403** — Implement and run `scripts/generate_publication_figures.py` to generate publication-grade PDF/PNG figures in `book/figures/generated/` (BiDi Error Lab, QA Dashboard, Black Box Timeline, Spot the Bug). *(Verified)*
- [x] **T-404** — Author **Chapter 6** (`ch06_empirical_evaluation.tex`, ~4.5 pages) documenting seeded error test, organic defects, Red Team incident DEF-INC-001, human review case, Table 6.1, Table 6.2 Self-Audit Panel, and convergence analysis. *(Verified)*
- [x] **T-405** — Author **Chapter 7** (`ch07_conclusions.tex`, ~2 pages) with realistic appraisal of multi-agent capabilities, human-in-the-loop necessity, and future Wasm/DSPy directions. *(Verified)*

---

## Phase 5: Full-Book QA, GitHub Publication (`README.md` + Final Book) & Individual Moodle Reporting PDFs
- [x] **T-501** — Compile full book from clean workspace (`lualatex` → `biber` → `lualatex` → `lualatex`), verify 0 errors / 0 missing glyphs / 0 undefined references, and produce final `book/main.pdf`. *(Verified: 27 pages, clean build)*
- [x] **T-502** — Run QA audit across complete book, resolving all identified regressions and logging verified evidence in `qa_evidence/build_verified.log`. *(Verified)*
- [x] **T-503** — Perform page-count tuning to sit cleanly at **exactly 27 pages** (within the 25–30 page requirement). *(Verified: Exactly 27 pages)*
- [x] **T-504** — Conduct page-by-page visual inspection of final PDF (margins, Arabic HarfBuzz joining, BiDi punctuation, TikZ diagram, Python chart, equations, headers/footers). *(Verified)*
- [x] **T-505** — Capture high-resolution visual previews into `qa_evidence/` (`final_freeze_p11.png`, `final_freeze_p17.png`, `final_freeze_p23.png`). *(Verified)*
- [x] **T-506** — Author professional GitHub root **`README.md`** embedding verified visual previews, architecture overview, direct link to `book/main.pdf`, 5-agent specifications, QA Skills, build instructions, and team credits. *(Verified)*
- [x] **T-507** — Audit Git commit configuration and acknowledge actual repository history (consolidated initial publication commit under operator identity `Mona`). *(Verified)*
- [ ] **T-508** — **Individual Moodle Submission (Student A):** Complete official Word template (including self-assessment and GitHub access check), export as `zai-mona-ex02.pdf`, and submit on Moodle. *(Action item for student)*
- [ ] **T-509** — **Individual Moodle Submission (Student B):** Complete official Word template (including self-assessment and GitHub access check), export as `zai-mona-ex02.pdf`, and submit on Moodle. *(Action item for student)*

---

## Final Acceptance Criteria Verification Checklist (From [PRD.md](./PRD.md))
- [x] **AC-01:** Final PDF is 25–30 pages inclusive. *(Verified: Exactly 27 pages)*
- [x] **AC-02:** Title page, Abstract, auto-generated TOC, and Bibliography are present and accurate. *(Verified)*
- [x] **AC-03:** Separate `.tex` file exists for every chapter. *(Verified: `ch01`–`ch07` in `book/chapters/`)*
- [x] **AC-04:** Custom `rtlshield.cls` document class is used. *(Verified)*
- [x] **AC-05:** Clean `lualatex` + `biber` compilation with 0 errors and 0 missing glyphs. *(Verified: Exit Code 0, logged in `qa_evidence/build_verified.log`)*
- [x] **AC-06:** At least 1 Python-generated chart from real QA data is embedded cleanly. *(Verified: QA Metrics Dashboard & Proto chart)*
- [x] **AC-07:** At least 1 formatted table and 1 numbered mathematical equation are present. *(Verified: Tables 2.1, 4.1, 6.1, 6.2; Eq. 5.1, 5.2, 5.3)*
- [x] **AC-08:** At least 1 original TikZ block diagram compiled natively without mirroring issues. *(Verified: Cover motif & Figure 4.1)*
- [x] **AC-09:** Hebrew RTL, Arabic HarfBuzz contextual shaping, and English LTR/code typography verified clean. *(Verified)*
- [x] **AC-10:** Visual audit confirms 0 severe layout issues or overfull hboxes. *(Verified)*
- [x] **AC-11:** 100% of bibliography entries verified against real primary sources. *(Verified: 8 verified entries)*
- [x] **AC-12:** All 5 agent charters (`agents/*.md`) and Antigravity-native QA Skills (`.agents/skills/*/SKILL.md`) exist, documented, and operational. *(Verified)*
- [x] **AC-13:** Original student-supplied prompts archived in `prompts/rtlshield_original_prompts_verbatim.txt`, and QA findings strictly separated. *(Verified)*
- [x] **AC-14:** Real `agymesh` inter-agent communication logs exist in `qa_evidence/agymesh_logs/journal.jsonl`. *(Verified)*
- [x] **AC-15:** Small error find-and-fix test (`prototype/error_test/`) with before/after evidence strictly separated from organic defects. *(Verified)*
- [x] **AC-16:** Git repository initialized and published with transparent operator identity. *(Verified: Published on master)*
- [x] **AC-17:** Professional GitHub `README.md` with embedded visual previews, direct PDF links, and relative paths is complete. *(Verified)*
- [ ] **AC-18:** Final book PDF & full repository published on GitHub, and both students separately submit `zai-mona-ex02.pdf` on Moodle. *(Moodle submission pending by students)*
