---
name: trilingual-terminology-qa
description: >-
  Audits Hebrew academic prose, technical terminology consistency across
  Hebrew, Arabic, and English, and factual alignment with project evidence in
  RTLShield AI chapters. Use when reviewing draft or revised chapters before
  Detector sign-off.
---

# Trilingual Terminology & Academic Consistency QA (`trilingual-terminology-qa`)

Ensures consistent, publication-grade Hebrew academic writing alongside accurate Arabic and English technical terminology across all chapters of RTLShield AI.

## Boundaries & Tagging
- **Read-only on sources:** Report linguistic, terminology, and consistency defects without editing chapter `.tex` files directly.
- **Origin tagging:** Tag every defect as `seeded_test` (`prototype/error_test/`) or `organic_production` (`prototype/` and `book/`).

## Inputs
- Target chapter `.tex` file(s) (`book/frontmatter/*.tex`, `book/chapters/*.tex`, or `prototype/ch_proto_sample.tex`)
- Reference project docs (`PRD.md`, `TRD.md`) and `qa_evidence/` (for Chapter 6 factual consistency)

## Step-by-Step Checks

### 1. Canonical Project Terminology Consistency
Verify consistent Hebrew phrasing and English technical terms across all chapters:
- Project & group identifiers: `RTLShield AI`, group code `zai-mona`, Bar-Ilan University (`אוניברסיטת בר-אילן`), Dr. Yoram Segal (`ד"ר יורם סגל`).
- Agent names (used consistently throughout prose, tables, and TikZ): `Master`, `Researcher`, `Writer`, `Detector`, `Fixer` (with consistent Hebrew glosses if introduced, e.g., סוכן מאסטר / מתזמר, חוקר, כותב, מאתר, מתקן).
- Core technical terms: `LuaLaTeX`, `HarfBuzz`, `BiDi` (`דו-כיווניות`), `RTL` (`מימין לשמאל`), `LTR` (`משמאל לימין`), `agymesh`, `QA Skills` (`מיומנויות אבטחת איכות`), `TikZ`, `BibLaTeX`/`Biber`.
- Flag inconsistent spelling/transliteration of the same term within or across chapters (**Minor**; **Major** if confusing or contradictory).

### 2. Hebrew Academic Register & Readability
- Check for awkward literal machine-translation phrasing ("תרגומית"), missing definite articles (`ה-`), broken gender/number agreement, or inconsistent register (switching between formal academic Hebrew and casual slang).
- Check that English acronyms/terms are introduced cleanly on first use (e.g., `אלגוריתם הדו-כיווניות של יוניקוד (\en{Unicode Bidirectional Algorithm, UAX \#9})`).

### 3. Arabic & English Example Accuracy
- Verify every Arabic example sentence or word used to demonstrate contextual shaping, diacritics, or BiDi behavior is spelled accurately, grammatically valid, and accurately glossed in Hebrew.
- Verify English snippets, CLI commands, and code tokens match real project paths/names (e.g., `.agents/skills/`, `rtlshield.cls`, `agymesh`).

### 4. Factual & Empirical Honesty Check (Especially Chapter 6)
- Verify no chapter claims that unexecuted runs occurred, mixes `seeded_test` validation defects into `organic_production` book metrics, or cites numbers that contradict `qa_evidence/qa_findings.csv`, `prompts/`, or `qa_evidence/agymesh_logs/` (**Critical**).

## Severity Rubric
- **Critical (weight 5):** Factual misrepresentation (mixing seeded test errors with organic production metrics, citing unlogged results), semantically wrong/corrupted Arabic example, wrong project/course attribution.
- **Major (weight 2):** Contradictory terminology between text, tables, and TikZ diagram; severe Hebrew grammar/clarity errors obscuring technical meaning; inaccurate technical definition.
- **Minor (weight 1):** Minor spelling/typo, slight transliteration inconsistency, stylistic smoothing opportunity.

## Required Output Format
Return a Markdown table matching `qa_evidence/qa_findings.csv`:
`| defect_id | error_origin | file_or_chapter | line_or_page | category | severity | evidence | recommended_fix |`

Use `category` values: `terminology_inconsistency`, `hebrew_style`, `arabic_accuracy`, `english_accuracy`, or `factual_alignment`.

## Validation & Skill Evolution
- Re-check patched passages after `fixer` commits to confirm terminology and register consistency without introducing new BiDi markup errors.
- If a recurring terminology drift or Hebrew/Arabic phrasing pitfall appears across chapters, add it to the canonical glossary check in this `SKILL.md` and log the update in `qa_evidence/skills_evolution.md`.
