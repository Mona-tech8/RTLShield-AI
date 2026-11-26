# Prototype Pre-Fix QA Audit Report (`organic_production`)

- **Auditor:** `detector` (Read-Only QA Auditor)
- **Timestamp:** 2026-11-23T00:25:00+02:00
- **Target Artifact:** `C:\Users\ASUS\RTLShield-AI\prototype\main_proto.pdf` (4 pages, LuaHBTeX 1.24.0 + Biber 2.21)
- **Inspected Sources:**
  - `C:\Users\ASUS\RTLShield-AI\prototype\main_proto.pdf`
  - `C:\Users\ASUS\RTLShield-AI\prototype\ch_proto_sample.tex`
  - `C:\Users\ASUS\RTLShield-AI\prototype\main_proto.tex`
  - `C:\Users\ASUS\RTLShield-AI\prototype\main_proto.log`
  - `C:\Users\ASUS\RTLShield-AI\prototype\proto_refs.bib`
  - `C:\Users\ASUS\RTLShield-AI\book\rtlshield.cls`
- **Saved Pre-Fix Evidence Snapshots (`before` state):**
  - `C:\Users\ASUS\RTLShield-AI\qa_evidence\main_proto_before.pdf`
  - `C:\Users\ASUS\RTLShield-AI\qa_evidence\main_proto_before.log`
  - `C:\Users\ASUS\RTLShield-AI\qa_evidence\ch_proto_sample_before.tex`
  - `C:\Users\ASUS\RTLShield-AI\qa_evidence\rtlshield_before.cls`
  - `C:\Users\ASUS\RTLShield-AI\qa_evidence\qa_findings.csv`

---

## 1. Executive Summary of Findings

All findings below were discovered organically in the initial 4-page prototype build (`error_origin = organic_production`). Zero source files were modified by `detector`.

| Metric | Count |
|---|---|
| Total `organic_production` Defects | 7 |
| **Critical** | 1 |
| **Major** | 3 |
| **Minor** | 3 |

---

## 2. Structured Defect Table (`qa_findings.csv` Schema)

| defect_id | error_origin | file_or_chapter | line_or_page | category | severity | evidence | recommended_fix |
|---|---|---|---|---|---|---|---|
| `DEF-PROTO-001` | `organic_production` | `prototype/ch_proto_sample.tex` (`prototype/main_proto.pdf`) | Line 9 / Page 3 | `bidi_isolation` | **Major** | In the `arabicsample` paragraph on Page 3 (`داخل نظام \en{RTLShield AI}.`), LuaLaTeX breaks `\en{RTLShield AI}` across lines at the end of the RTL line into `RTL-` on line 1 and `.Shield AI` on line 2, and the trailing Arabic sentence period `.` visually jumps to the left of `Shield AI` (`.Shield AI`) instead of sitting at the RTL sentence terminus to the left of the full unsplit token. | Prevent line-breaking/hyphenation inside the canonical project identifier `\en{RTLShield AI}` (e.g., define `\en` in `book/rtlshield.cls` with `\mbox{\foreignlanguage{english}{#1}}` or an unbreakable LTR box for short proper nouns, or wrap `\en{\mbox{RTLShield AI}}`) so `RTLShield AI` stays intact on one line and the trailing RTL period sits cleanly at the left end of the phrase. |
| `DEF-PROTO-002` | `organic_production` | `prototype/ch_proto_sample.tex` (`book/rtlshield.cls`, `prototype/main_proto.log`) | Line 6 / Page 3 (Log lines 2027–2031) | `bidi_isolation` | **Major** | Bare `\url{https://www.unicode.org/reports/tr9/tr9-51.html}.` inside Hebrew RTL prose triggers `Overfull \hbox (0.6633pt too wide) in paragraph at lines 6--7`, uses the Hebrew TT font (`\TU/CourierNew(1)` with `Script=Hebrew,Language=Hebrew`) instead of the English LTR TT font (`Consolas`), splits across lines into `https://www.unicode.org/reports/tr9/` and `.tr9-51.html` (right-aligned in RTL with the trailing Hebrew period attached as a leading dot `.tr9-51.html`). | In `book/rtlshield.cls`, pass `[hyphens]{url}` (or configure `\Urlmuskip = 0mu plus 2mu`) and wrap `\url` in explicit English LTR isolation (e.g., redefine or provide `\enurl{...}` using `\foreignlanguage{english}{\url{#1}}` or hook `\url` into `english` locale) so URLs render in the LTR monospace font (`Consolas`), wrap cleanly without `Overfull \hbox`, and keep trailing Hebrew punctuation isolated. |
| `DEF-PROTO-003` | `organic_production` | `book/rtlshield.cls` (`prototype/main_proto.tex`) | `rtlshield.cls` line 63 / `main_proto.tex` line 6 / Page 1 & Page 3 | `punctuation_mirroring` | **Major** | Because `\newcommand{\en}[1]{\foreignlanguage{english}{#1}}` only switches Babel locale without creating an explicit Unicode BiDi isolate (`LRI`..`PDI` or `\mbox`), neutral punctuation and spaces at RTL/LTR boundaries suffer BiDi reordering: on Page 1 title `\title{אב-טיפוס ראשוני: \en{RTLShield AI}}` renders with an anomalous gap before the colon (`RTLShield AI : אב-טיפוס ראשוני`), and in `ch_proto_sample.tex` line 4 `(\en{Unicode Bidirectional Algorithm --- UAX \#9})` breaks across lines 3–4 on Page 3 where the closing parenthesis and `#9` interact across the RTL line break. | Upgrade `\en{...}` (and `\ar{...}`) in `book/rtlshield.cls` or configure `babel` with `bidi=basic` isolate semantics / `\babelprovide` so inline LTR runs are directionally isolated from adjacent RTL colons, periods, and parentheses, and prevent mid-token hyphenation on short technical identifiers (`Renderer=HarfBuzz` broke as `Ren-derer=Harf-Buzz` on Page 3 line 8). |
| `DEF-PROTO-004` | `organic_production` | `prototype/proto_refs.bib` (`prototype/ch_proto_sample.tex`) | `proto_refs.bib` lines 13–23 / `ch_proto_sample.tex` line 4 | `unverified_source` | **Critical** | `proto_refs.bib` contains `@techreport{unicode-uax9-rev52, year={2026}, date={2026-09-01}, note={Revision 52, Unicode Version 18.0.0}, url={https://www.unicode.org/reports/tr9/tr9-52.html}}` which is an uncited, unverified/future-dated entry (`Unicode Version 18.0.0`, Sept 2026) alongside the real Revision 51 (`unicode-uax9`, Unicode 17.0.0, Aug 2025), and both entries lack `urldate`. Furthermore, `ch_proto_sample.tex` line 4 cites `\cite{unicode-uax9}` twice in the same sentence (`[1] ... [1]`). | Remove the unverified/orphan `unicode-uax9-rev52` entry from `prototype/proto_refs.bib`, add `urldate = {2026-11-22}` and protective braces `{Unicode Standard Annex \#9: Unicode Bidirectional Algorithm}` to `unicode-uax9`, and remove the redundant duplicate `\cite{unicode-uax9}` in `ch_proto_sample.tex` line 4. |
| `DEF-PROTO-005` | `organic_production` | `prototype/main_proto.tex` (`prototype/main_proto.log`) | `main_proto.tex` lines 12–15 / Log line 2021 / Pages 1–4 | `structure_layout` | **Minor** | `main_proto.log` line 2021 emits `warning (pdf backend): ignoring duplicate destination with the name 'page.1'` because `\maketitle` resets or shares page counter `1` with the TOC page (PDF Page 1 is unnumbered page 1, PDF Page 2 is numbered `1`, PDF Page 3 is numbered `2`, PDF Page 4 is numbered `3`). | Use `\frontmatter` before `\maketitle` and `\tableofcontents` and `\mainmatter` before `\input{ch_proto_sample}` (or `hypertexnames=false` / `\pagenumbering{roman}` in front matter) to eliminate the duplicate `page.1` PDF destination warning and align logical vs. physical page numbering. |
| `DEF-PROTO-006` | `organic_production` | `book/rtlshield.cls` (`prototype/main_proto.log`) | `rtlshield.cls` lines 20–41 / Log lines 44–45, 1473–1474, 1967–1987 | `build_error` | **Minor** | Build log reports 3 class/package hygiene warnings: (1) `LaTeX Warning: You have requested document class '../book/rtlshield', but the document class provides 'rtlshield'`, (2) `Package biblatex Warning: 'babel/polyglossia' detected but 'csquotes' missing`, and (3) `Package fontspec Info: Language 'Hebrew' not explicitly supported within font 'David'/'Times New Roman'/'Arial'/'Courier New'` because default `\babelfont{rm/sf/tt}` falls back to main language `hebrew` script tags before `[english]` overrides. | Load `\RequirePackage{csquotes}` in `book/rtlshield.cls` (or `main_proto.tex`) before `biblatex`, and clean up `\babelfont` declarations so default/language font tags do not trigger unnecessary missing-script warnings. |
| `DEF-PROTO-007` | `organic_production` | `book/rtlshield.cls` | Lines 83–92 | `build_error` | **Minor** | In `book/rtlshield.cls`, `\newtcolorbox{promptbox}[1][Prompt]{..., title={#1}, ..., #1}` passes `#1` both as `title={#1}` and as a raw `tcolorbox` key `#1` on line 91. When `\begin{promptbox}` is invoked with its default `[Prompt]` or a custom title string, `pgfkeys` will fail with `Package pgfkeys Error: I do not know the key '/tcb/Prompt'`. | Fix `promptbox` definition in `book/rtlshield.cls` to `\newtcolorbox{promptbox}[2][]{..., title={#2}, ..., #1}` (or remove the duplicate `#1` key on line 91) before `promptbox` is used in chapters. |

---

## 3. Detailed Analysis of the Three Requested Focus Areas

### Focus Area (1): Page 3 Arabic Paragraph Splitting `RTLShield AI` into `RTL-` and `.Shield AI`
- **Source (`prototype/ch_proto_sample.tex` lines 8–10):**
  ```latex
  \begin{arabicsample}
  هذا نص تجريبي باللغة العربية يوضح دقة اتصال الحروف وتشكيل الكلمات باستخدام محرك \en{HarfBuzz} داخل نظام \en{RTLShield AI}.
  \end{arabicsample}
  ```
- **Visual & Log Observation (Page 3 bottom):**
  - The Arabic cursive shaping itself via `Renderer=HarfBuzz` (`Arial`, `script=arab`) is **connected and intact** (no disconnected glyphs or tofu boxes).
  - However, `\en{RTLShield AI}` falls right at the left edge of the first line of the `arabicsample` RTL paragraph. Because `\en{...}` is defined simply as `\foreignlanguage{english}{#1}`, TeX applies English hyphenation rules (`\l@english`) to `RTLShield` and hyphenates it mid-acronym after `RTL-`!
  - Line 1 ends on the far left with `RTL-`.
  - Line 2 wraps the remainder `Shield AI` followed by the Arabic paragraph's final period `.`. Because the base paragraph direction is RTL (`otherlanguage{arabic}`), the trailing neutral period `.` is placed to the **left** of the LTR run `Shield AI`, producing `.Shield AI` right-aligned on the second line.
- **Root Cause & Fix:** Proper nouns, brand identifiers (`RTLShield AI`, `HarfBuzz`, `LuaLaTeX`), and short inline `\en{...}` tokens inside RTL paragraphs should not hyphenate across lines (`\mbox` or `\babelhyphen{nobreak}` / `hyphenrules{nohyphenation}` inside `\en{...}`). Keeping `\en{RTLShield AI}` unsplit causes the entire token to move together to line 2 (or stay on line 1), and keeps the sentence-final period in its natural RTL end-of-sentence position to the left of the complete phrase.

### Focus Area (2): URL Line Wrapping / Overflow and Directional Isolation
- **Source (`prototype/ch_proto_sample.tex` line 6):**
  ```latex
  ...לצד מונחים באנגלית כגון \en{Renderer=HarfBuzz} וכתובות רשת כגון \url{https://www.unicode.org/reports/tr9/tr9-51.html}.
  ```
- **Visual & Log Observation (Page 3, paragraph 2, lines 4–5; `main_proto.log` lines 2027–2031):**
  - `main_proto.log` reports:
    ```text
    Overfull \hbox (0.6633pt too wide) in paragraph at lines 6--7
    \TU/David(0)/m/n/10.95 באנגלית כגון \TU/TimesNewRoman(1)/m/n/10.95 Ren-derer=Harf-Buzz \TU/David(0)/m/n/10.95 וכתובות רשת כגון []$\TU/CourierNew(1)/m/n/10.95 https://www.unicode.org/reports/tr9/
    ```
  - Notice two critical details in the log:
    1. `\en{Renderer=HarfBuzz}` hyphenated awkwardly as `Ren-derer=Harf-Buzz` across lines 3–4 of paragraph 2.
    2. Because `\url{...}` is invoked directly inside Hebrew RTL text without an `\en{...}` / `\foreignlanguage{english}{...}` wrapper, it typesets using `\TU/CourierNew(1)` (the Hebrew `tt` font with `script=hebr;language=IWR`) rather than the English `tt` font (`Consolas`, `script=latn;language=ENG`), overflows the line by `0.6633pt`, and wraps `tr9-51.html` onto the next RTL line where the trailing Hebrew sentence period `.` attaches to the left of `tr9-51.html` as `.tr9-51.html`.
- **Root Cause & Fix:** Load `url` with `[hyphens]` before `hyperref`, and wrap `\url{...}` in `english` language context in `book/rtlshield.cls` (e.g., via `\AtBeginDocument` or a patched `\url` / `\en{\url{...}}`) so URLs always use the English LTR monospace font (`Consolas`) and isolate their internal punctuation from the surrounding Hebrew sentence period.

### Focus Area (3): Mixed Hebrew-English Punctuation and BiDi Isolation Across the Prototype
- **Page 1 Title (`prototype/main_proto.tex` line 6):**
  - `\title{אב-טיפוס ראשוני: \en{RTLShield AI}}` renders on Page 1 with the colon detached and shifted toward the LTR token (`RTLShield AI : אב-טיפוס ראשוני`) because the colon `:` and space before `\foreignlanguage{english}{RTLShield AI}` interact at the RTL/LTR boundary.
- **Page 3 Paragraph 1 (`prototype/ch_proto_sample.tex` line 4):**
  - `(\en{Unicode Bidirectional Algorithm --- UAX \#9})` wraps across lines 3–4 of Paragraph 1. While the opening and closing parentheses render with correct orientation, the em-dash `---` and `#9` split across the RTL line break right before `\cite{unicode-uax9}`.
  - Line 4 also contains two identical `\cite{unicode-uax9}` citations in the same sentence (`[1] ... [1]`).

---

## 4. QA Skill Detection Gap Analysis (`skills_evolution.md` Candidates)

1. **`bidi-typography-qa` Skill Gap — Hyphenation of Short `\en{...}` Technical Tokens Inside RTL Paragraphs:**
   - Current `bidi-typography-qa/SKILL.md` Check 2 requires wrapping English terms in `\en{...}`, which `ch_proto_sample.tex` actually did (`\en{RTLShield AI}` and `\en{Renderer=HarfBuzz}`). Yet both broke badly (`RTL-` / `.Shield AI` and `Ren-derer=Harf-Buzz`) because `\foreignlanguage{english}{#1}` enables English hyphenation inside an RTL paragraph without grouping compound identifiers or disabling hyphenation on short tokens.
   - **Recommended Skill Update:** Add a rule to `bidi-typography-qa` Check 2 & Check 3 requiring `\en{...}` in `rtlshield.cls` to suppress hyphenation on short/proper tokens (or use `\mbox` / `\babelhyphen{nobreak}`) and explicitly audit PDF line ends for split English acronyms (`-` at left margin of an RTL line).
2. **`bidi-typography-qa` Skill Gap — `\url{...}` Font/Locale Inheritance in Babel RTL:**
   - Current `bidi-typography-qa/SKILL.md` Check 2 states: *"Flag bare URLs or file paths not wrapped in `\url{...}` or `\en{...}`"*, implying `\url{...}` alone is sufficient. In LuaLaTeX + Babel (`hebrew` main), bare `\url{...}` without `\foreignlanguage{english}` inherits the Hebrew monospace font (`CourierNew(1)` with `script=hebr`) and allows trailing RTL punctuation to attach visually as `.tr9-51.html`.
   - **Recommended Skill Update:** Update `bidi-typography-qa` Check 2 to require that `\url` either be automatically wrapped in `\foreignlanguage{english}` inside `rtlshield.cls` or explicitly wrapped as `\en{\url{...}}`.
