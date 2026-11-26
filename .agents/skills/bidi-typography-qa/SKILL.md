---
name: bidi-typography-qa
description: >-
  Audits Hebrew, Arabic, and English LuaLaTeX sources and compiled PDFs for
  RTL/LTR/BiDi directionality errors, unwrapped Latin or URL runs, mirrored
  punctuation, unguarded TikZ diagrams, and broken Arabic HarfBuzz contextual
  shaping. Use whenever validating prototype fixtures, seeded error tests,
  draft chapters, or Fixer patches in RTLShield AI.
---

# BiDi & Multilingual Typography QA (`bidi-typography-qa`)

Audits RTL (Hebrew, Arabic), LTR (English, code, URLs, math, TikZ), and BiDi boundary hygiene in RTLShield AI LuaLaTeX files.

## Boundaries & Tagging
- **Read-only on sources:** Never edit `.tex` or `.cls` files directly; emit a reproducible defect report for `fixer`.
- **Origin tagging:** Tag every defect with `error_origin`:
  - `seeded_test` for intentional validation fixtures under `prototype/error_test/`
  - `organic_production` for real defects found in `prototype/main_proto.tex`, `book/rtlshield.cls`, or `book/chapters/*.tex`

## Inputs
- Target `.tex` file(s) and `book/rtlshield.cls`
- Compiled `.log` file (if built) and rendered `.pdf` page(s)

## Step-by-Step Checks

### 1. LuaLaTeX BiDi & Language Configuration (`rtlshield.cls` / preamble)
- Confirm `babel` loads with native LuaTeX BiDi (`bidi=basic`) and sets `hebrew` as the main language plus `english` and `arabic` providers.
- Confirm Arabic font declaration explicitly specifies `Renderer=HarfBuzz` and `Script=Arabic` (e.g., *Amiri* or *Noto Naskh Arabic*). Missing `Renderer=HarfBuzz` causes disconnected Arabic glyphs (**Critical**).

### 2. Inline LTR Isolation Inside Hebrew RTL Prose
- Inspect every English technical term, acronym, CLI command, filename, version string, or hyphenated token inside Hebrew prose:
  - Must be wrapped in `\en{...}` (or `\texttt{...}` inside an LTR wrapper) — especially when adjacent to `(`, `)`, `[`, `]`, `:`, `/`, `-`, `.`, or digits.
  - Flag bare URLs or file paths not wrapped in `\url{...}` or `\en{...}` (**Major**).
- Verify inline code/CLI blocks use `ltrcode` (or an explicit LTR environment) so slashes, flags (`--config-dir`), and brackets never reorder visually (**Critical** if code order reverses).

### 3. Arabic Script Fidelity & Shaping
- Verify all Arabic phrases use `\ar{...}` or `\begin{arabicsample}` (never bare Arabic inside a Hebrew font that lacks Arabic glyphs or HarfBuzz shaping).
- Check compiled `.log` for `Missing character: There is no ...` in Arabic Unicode ranges (`U+0600`–`U+06FF`, `U+0750`–`U+077F`, `U+FB50`–`U+FDFF`, `U+FE70`–`U+FEFF`).
- Visually confirm in rendered PDF that connected Arabic letters (e.g., بـ / ـبـ / ـب) join cursively and diacritics align cleanly (**Critical** if disconnected or tofu boxes appear).

### 4. Mirrored Punctuation, Parentheses & Numerals
- Check parentheses `(...)`, brackets `[...]`, and quotation marks surrounding mixed Hebrew+English runs (e.g., `(UAX #9)` or `(RTL)`): verify opening/closing orientation does not visually invert or swallow adjacent punctuation.
- Check dates, page ranges, equation references (`\eqref{}`), and negative numbers for unintended digit/sign reversal.

### 5. Math & TikZ Directionality Guardrails
- Confirm all math (`$...$`, `\[...\]`, `equation`, `align`) renders LTR with consistent equation numbering on the expected margin.
- Confirm every `tikzpicture` environment is explicitly wrapped inside an LTR language block (`\begin{otherlanguage}{english} ... \end{otherlanguage}` or equivalent class wrapper) with Hebrew labels localized inside nodes (`\foreignlanguage{hebrew}{...}`). Flag any unguarded `tikzpicture` inside RTL prose (**Critical** — risks inverted arrows/coordinates).

## Severity Rubric
- **Critical (weight 5):** Disconnected Arabic glyphs or missing-glyph boxes; reversed code/CLI/URL text; inverted TikZ arrows/coordinates; broken RTL base direction.
- **Major (weight 2):** Unwrapped English tokens corrupting adjacent Hebrew punctuation/parentheses; missing `\url{}` causing direction jumps; inconsistent math/equation directionality.
- **Minor (weight 1):** Non-corrupting missing `\en{}` wrapper on isolated Latin words; minor spacing polish at RTL/LTR boundaries.

## Required Output Format
Return a Markdown table with exact fields matching `qa_evidence/qa_findings.csv`:
`| defect_id | error_origin | file_or_chapter | line_or_page | category | severity | evidence | recommended_fix |`

Use `category` values: `bidi_isolation`, `arabic_shaping`, `punctuation_mirroring`, `tikz_direction`, or `math_direction`.

## Validation & Skill Evolution
- After `fixer` patches reported defects, re-run checks 1–5 on the rebuilt artifact to confirm 0 Critical/Major defects and zero regressions.
- If a real BiDi or shaping defect was missed by these checks or caused a false positive, propose a concrete rule update for this `SKILL.md` and log it in `qa_evidence/skills_evolution.md`.


### 4. Direct Script Pollution Scanner (DEF-INC-001 Extension)
- Run an automated codepoint scan on all \ar{...} runs and \begin{arabicsample} blocks.
- Ensure that no characters in the Hebrew Unicode block (U+0590–U+05FF) or unisolated Latin block appear inside Arabic environments (e.g., verifying that conjunctions like 'or' use Arabic أو rather than Hebrew או). Any cross-script leakage inside an Arabic shaping block triggers a **Major** violation.
