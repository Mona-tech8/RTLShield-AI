# RTLShield AI: Original Human Prompts Archive

This directory contains the authoritative archive of original human prompts for the **RTLShield AI** project (Group `zai-mona`, Bar-Ilan University, Assignment 02).

---

## 1. Authoritative Prompt Source

Per the explicit confirmation and submission of the student authors:
- The sole authorized file for the original human prompt archive is [`rtlshield_original_prompts_verbatim.txt`](./rtlshield_original_prompts_verbatim.txt).
- This file was supplied directly by the students and is preserved **strictly verbatim** without paraphrase, reordering, deduplication, synthetic additions, or modifications.

---

## 2. Directory Layout & Document Role

- [`prompts/README.md`](./README.md) — This archival index, provenance statement, and navigational guide.
- [`prompts/rtlshield_original_prompts_verbatim.txt`](./rtlshield_original_prompts_verbatim.txt) — The complete, verbatim original human prompt sequence as authored and provided by the students.

---

## 3. Numbered Navigation Index to Verbatim Prompts

The original prompt entries within [`rtlshield_original_prompts_verbatim.txt`](./rtlshield_original_prompts_verbatim.txt) are separated by delimiter lines (`___` or `__`) and document the progressive human-in-the-loop steering throughout the project lifecycle:

1. **Entry 1 (Lines 1–43):** Initial Project Planning Lead role assignment; project scope, group definition (`zai-mona`), technical constraints, and creation of `PRD.md`, `TRD.md`, `PLAN.md`, and `TODO.md`.
2. **Entry 2 (Lines 45–61):** Planning review and enhancement directives; addition of professional GitHub README, multi-agent communication via `agymesh`, and error find-and-fix prototype requirements.
3. **Entry 3 (Lines 63–75):** Planning alignment directives; Moodle submission clarification (GitHub book + individual reporting PDF), `agymesh` schema matching, and relative link standardization.
4. **Entry 4 (Lines 77–89):** Re-issued planning alignment prompt matching Entry 3 (preserved exactly as submitted).
5. **Entry 5 (Lines 91–99):** Final planning refinements; `zai-mona-ex02.pdf` naming, `prompts/` directory addition, and strict segregation between seeded test errors and organic production defects.
6. **Entry 6 (Lines 101–113):** Multi-agent team configuration directive; preparing the 5-agent team (`master`, `researcher`, `writer`, `detector`, `fixer`) based on `agy-multi-agent-mesh`.
7. **Entry 7 (Lines 115–128):** Agent team configuration directive (preserved verbatim as provided).
8. **Entry 8 (Lines 129–139):** Security and path validation review; removing `--dangerously-skip-permissions` from `setup.json`, validating paths, and ensuring toolchain safety.
9. **Entry 9 (Lines 141–149):** Git initialization and creation of the five reusable Antigravity QA Skills in `.agents/skills/`.
10. **Entry 10 (Lines 151–159):** Prototype construction directive; Researcher citation verification for Unicode UAX #9 Revision 51, and initial LuaLaTeX multilingual prototype generation.
11. **Entry 11 (Lines 161–171):** Prototype review and initial BiDi defect resolution; addressing line-breaking in "RTLShield AI" and running the `Detector` $\to$ `Fixer` $\to$ `Detector` loop.
12. **Entry 12 (Lines 173–182):** Prototype expansion directive; adding RTL table, numbered equation, TikZ diagram, and Python chart.
13. **Entry 13 (Lines 183–191):** Seeded error test directive; introducing 3 intentional defects into `prototype/error_test/` and executing autonomous repair.
14. **Entry 14 (Lines 193–202):** Prototype completion directive (preserved verbatim as provided).
15. **Entry 15 (Lines 203–211):** Seeded error test coordination directive (preserved verbatim as provided).
16. **Entry 16 (Lines 213–221):** Seeded error verification audit; addressing PDF tool handling, continuing via `.tex`/`.log` analysis, and confirming repair.
17. **Entry 17 (Lines 223–234):** Production book authorization; launching the 25–30 page modular Hebrew LuaLaTeX book production across the agent mesh.
18. **Entry 18 (Lines 235–252):** Production book review; detailed physical page audit (equations, verbatim transcripts, bibliography URLs, paths) and QA Skill inventory correction.
19. **Entry 19 (Lines 253–262):** Surgical correction pass; Chapter 2 Arabic glyph corrections, journal formatting, and bibliography URL wrapping.
20. **Entry 20 (Lines 263–279):** Bibliography layout refinement; right-aligning Hebrew headers, RTL list alignment, and preserving LTR reference content.
21. **Entry 21 (Lines 281–293):** Documentation improvement on `zainab-documentation`; adding Quick Start Guide, Glossary, QA Checklist, and image captions to `README.md`.
22. **Entry 22 (Lines 295–303):** Final review of `README.md` documentation changes and read-only Git checks on `zainab-documentation`.
23. **Entry 23 (Lines 305–311):** Staging `README.md` and committing documentation updates on `zainab-documentation`.
24. **Entry 24 (Lines 313–322):** Verifying GitHub remote/account (`zainabmresat-cloud`) and pushing `zainab-documentation` for PR creation.
25. **Entry 25 (Lines 324–348):** Read-only technical audit of `zainab-qa-automation` for 9 planned QA automation capabilities.
26. **Entry 26 (Lines 350–388):** Initial QA automation implementation directive (`scripts/qa/`, `pypdf`, `pytest`, GitHub Actions, RTL issue template).
27. **Entry 27 (Lines 390–414):** Scoped QA automation planning directive on `zainab-qa-automation` avoiding duplication and preserving existing evidence.
28. **Entry 28 (Lines 416–443):** Implementation directive for QA validators, automated summary generator, unified runner, `pytest` suite, CI workflow, issue template, and `README.md` documentation.
29. **Entry 29 (Lines 445–459):** Final technical verification directive across unit tests, individual QA scripts, unified runner, negative input checks, CI workflow, and Git diff status.
30. **Entry 30 (Lines 461–470):** Concise verification summary directive reporting exact executed unit test counts, script results, exit codes, and workflow review status.

---

## 4. Provenance & Autonomous Execution Log Trail

While this directory records the authentic human steering inputs, all autonomous multi-agent transactions (JSON-RPC dispatches, responses, agenda tracking, and tool execution logs) remain preserved and verifiable in [`qa_evidence/agymesh_logs/journal.jsonl`](../qa_evidence/agymesh_logs/journal.jsonl).

### Disclosure of Early Interactive Sessions
In accordance with Dr. Yoram Segal's Assignment 02 integrity guidelines:
1. **Interactive Bootstrap Sessions (Phase 1):** Early exploratory environment setup commands (e.g. initial virtual environment path trials, `team.json` syntax tests, and CLI dry-runs) were conducted interactively in terminal sessions prior to daemonized journal recording and are summarized above rather than retrospectively simulated.
2. **Steering Prompts:** All substantive human-in-the-loop steering requests are preserved in [`rtlshield_original_prompts_verbatim.txt`](./rtlshield_original_prompts_verbatim.txt) and indexed in Section 3 above. Zero synthetic prompts or unrecorded student identities have been backfilled.
