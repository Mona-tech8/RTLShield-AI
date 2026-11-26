# reply from detector

## detector (agy pid 32904)

# Prototype Pre-Fix Read-Only QA Audit (`organic_production`)

I have completed the read-only QA audit of the 4-page prototype (`main_proto.pdf`, `ch_proto_sample.tex`, `main_proto.tex`, `main_proto.log`, `proto_refs.bib`, and `book/rtlshield.cls`) without modifying any LaTeX source files.

## 1. Saved QA Report & Pre-Fix Evidence Paths

- **Structured QA Report (Markdown):**
  - `C:\Users\ASUS\RTLShield-AI\qa_evidence\prototype_pre_fix_qa_report.md`
- **Structured QA Findings Table (CSV):**
  - `C:\Users\ASUS\RTLShield-AI\qa_evidence\qa_findings.csv`
- **Pre-Fix (`before`-state) Snapshot Copies:**
  - `C:\Users\ASUS\RTLShield-AI\qa_evidence\main_proto_before.pdf`
  - `C:\Users\ASUS\RTLShield-AI\qa_evidence\main_proto_before.log`
  - `C:\Users\ASUS\RTLShield-AI\qa_evidence\ch_proto_sample_before.tex`
  - `C:\Users\ASUS\RTLShield-AI\qa_evidence\rtlshield_before.cls`

---

## 2. Full List of `organic_production` Defects for `fixer`

| Defect ID | `error_origin` | Severity | Location | Category | Evidence | Recommended Fix for `fixer` |
|---|---|---|---|---|---|---|
| `DEF-PROTO-001` | `organic_production` | **Major** | `prototype/ch_proto_sample.tex` (line 9) / `main_proto.pdf` (Page 3, bottom Arabic block) | `bidi_isolation` | Inside `\begin{arabicsample}`, `داخل نظام \en{RTLShield AI}.` hits the left margin of line 1 and hyphenates `RTLShield` mid-word into `RTL-` at the left end of line 1 and `.Shield AI` on line 2. Because the paragraph base direction is RTL (`arabic`), the sentence-final period `.` jumps visually to the left of `Shield AI` (`.Shield AI`). (Note: Arabic cursive shaping itself via `Renderer=HarfBuzz` is connected and intact.) | Prevent mid-token line breaking/hyphenation inside `\en{RTLShield AI}` (e.g., wrap short inline `\en{...}` proper nouns in `\mbox{...}` or disable hyphenation inside `\en` via `\newcommand{\en}[1]{\leavevmode\hbox{\foreignlanguage{english}{#1}}}` or `\babelhyphen{nobreak}` / `\mbox{RTLShield AI}`) so `RTLShield AI` stays together on one line and the trailing period sits naturally at the left end of the complete phrase. |
| `DEF-PROTO-002` | `organic_production` | **Major** | `prototype/ch_proto_sample.tex` (line 6) / `book/rtlshield.cls` (line 50) / `main_proto.log` (lines 2027–2031) / `main_proto.pdf` (Page 3, para 2) | `bidi_isolation` | Bare `\url{https://www.unicode.org/reports/tr9/tr9-51.html}.` inside Hebrew RTL prose triggers `Overfull \hbox (0.6633pt too wide) in paragraph at lines 6--7`, renders in the Hebrew monospace font (`\TU/CourierNew(1)` with `script=hebr;language=IWR`) instead of the English LTR monospace font (`Consolas`), and wraps across lines into `https://www.unicode.org/reports/tr9/` and `.tr9-51.html` (right-aligned on the RTL line with the trailing Hebrew sentence period attached to the left of `tr9-51.html`). | In `book/rtlshield.cls`, load `\RequirePackage[hyphens]{url}` (and set `\Urlmuskip=0mu plus 2mu`), and wrap `\url` in explicit English LTR isolation (e.g., redefine `\url` or wrap `\en{\url{...}}` / `\foreignlanguage{english}{\url{...}}`) so URLs render in `Consolas` (`script=latn`), break cleanly without `Overfull \hbox`, and isolate the trailing Hebrew sentence period. |
| `DEF-PROTO-003` | `organic_production` | **Major** | `book/rtlshield.cls` (line 63) / `prototype/main_proto.tex` (line 6) / `prototype/ch_proto_sample.tex` (lines 4, 6) / `main_proto.pdf` (Pages 1, 3) | `punctuation_mirroring` | Because `\newcommand{\en}[1]{\foreignlanguage{english}{#1}}` only switches locale without isolating boundaries or suppressing hyphenation on technical tokens: (a) on Page 3 para 2 line 3, `\en{Renderer=HarfBuzz}` hyphenates awkwardly across lines as `Ren-derer=Harf-Buzz`; (b) on Page 1 title `\title{אב-טיפוס ראשוני: \en{RTLShield AI}}`, the colon exhibits an anomalous visual gap (`RTLShield AI : אב-טיפוס ראשוני`); (c) on Page 3 para 1 lines 3–4, `(\en{Unicode Bidirectional Algorithm --- UAX \#9})` wraps across the RTL line break right at `--- UAX #9)`. | Strengthen `\en{...}` in `book/rtlshield.cls` (e.g., disable hyphenation inside `\en` via `\hyphenrules{nohyphenation}` or use `\mbox` for unbreakable tokens like `Renderer=HarfBuzz` and `RTLShield AI`, and ensure clean BiDi boundary isolation around colons and parenthetical English terms). |
| `DEF-PROTO-004` | `organic_production` | **Critical** | `prototype/proto_refs.bib` (lines 13–23) / `prototype/ch_proto_sample.tex` (line 4) | `unverified_source` | `prototype/proto_refs.bib` contains an unverified/future-dated orphan entry `@techreport{unicode-uax9-rev52, year={2026}, date={2026-09-01}, note={Revision 52, Unicode Version 18.0.0}, url={https://www.unicode.org/reports/tr9/tr9-52.html}}`, both entries in `proto_refs.bib` lack `urldate`, and `ch_proto_sample.tex` line 4 cites `\cite{unicode-uax9}` twice in the very same sentence (`[1] ... [1]`). | Remove the unverified `unicode-uax9-rev52` entry from `prototype/proto_refs.bib`, add `urldate = {2026-11-22}` to `unicode-uax9`, and remove the redundant second `\cite{unicode-uax9}` in `prototype/ch_proto_sample.tex` line 4. |
| `DEF-PROTO-005` | `organic_production` | **Minor** | `prototype/main_proto.tex` (lines 12–15) / `main_proto.log` (line 2021) | `structure_layout` | `main_proto.log` line 2021 emits `warning (pdf backend): ignoring duplicate destination with the name 'page.1'` because `\maketitle` and `\tableofcontents` both use page number `1` (causing physical PDF pages 1–4 to be numbered unnumbered, 1, 2, 3). | Add `\frontmatter` before `\maketitle` and `\mainmatter` before `\input{ch_proto_sample}` in `prototype/main_proto.tex` so frontmatter uses Roman numerals (`i`, `ii`) and chapter 1 starts at page `1` with zero duplicate PDF destinations. |
| `DEF-PROTO-006` | `organic_production` | **Minor** | `book/rtlshield.cls` (lines 20–41) / `main_proto.log` (lines 44, 1473–1474) | `build_error` | Build log warnings: (1) `Package biblatex Warning: 'babel/polyglossia' detected but 'csquotes' missing`, (2) `LaTeX Warning: You have requested document class '../book/rtlshield', but the document class provides 'rtlshield'`, and (3) `fontspec` info messages that `Language 'Hebrew' not explicitly supported` on default `\babelfont{rm/sf/tt}` (`Times New Roman`, `Arial`, `Courier New`). | Load `\RequirePackage{csquotes}` in `book/rtlshield.cls` and clean up `\babelfont` declarations. |
| `DEF-PROTO-007` | `organic_production` | **Minor** | `book/rtlshield.cls` (lines 83–92) | `build_error` | `\newtcolorbox{promptbox}[1][Prompt]{..., title={#1}, ..., #1}` passes `#1` both to `title={#1}` and as a raw `tcolorbox` key `#1` on line 91, which will cause a fatal `pgfkeys` error (`/tcb/Prompt` unknown) as soon as `promptbox` is instantiated. | Update `promptbox` in `book/rtlshield.cls` to `\newtcolorbox{promptbox}[2][]{..., title={#2}, ..., #1}` (or remove the trailing `#1` on line 91). |

---

## 3. QA Skill Detection Gaps Identified

1. **`bidi-typography-qa` (Hyphenation of `\en{...}` tokens inside RTL paragraphs):** Wrapping a proper noun or technical parameter in `\en{...}` (`\foreignlanguage{english}{#1}`) is necessary but not sufficient when the token lands at the end of an RTL line, because TeX hyphenates `RTLShield` (`RTL-` / `.Shield AI`) and `Renderer=HarfBuzz` (`Ren-derer=Harf-Buzz`). The skill should explicitly check for mid-token hyphenation of `\en{...}` terms at RTL line wraps.
2. **`bidi-typography-qa` (Bare `\url{...}` inside Babel RTL main language):** The skill currently treats `\url{...}` or `\en{...}` as interchangeable alternatives for URLs. In LuaLaTeX + Babel with `hebrew` as main language, `\url{...}` outside an `english` wrapper inherits the Hebrew monospace font (`CourierNew(1)` with `script=hebr`) and allows trailing RTL sentence punctuation to attach to the left of the wrapped URL tail (`.tr9-51.html`). `\url{...}` must be enclosed in an English LTR context.

---
_agymesh 1.11 - © 2026 Dr. Yoram Segal, Gal Technologies Artificial Intelligence Ltd. All rights reserved._
