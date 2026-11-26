# reply from writer

## writer (agy pid 42648)

# Direct Mesh Exchange: `writer` <-> `researcher`

## 1. Exact Message Sent by `writer` to `researcher`

```text
Please provide the official Unicode UAX #9 reference (including BibLaTeX metadata and URL) and one practical BiDi guideline for RTLShield AI.
```

---

## 2. Exact Reply Received from `researcher`

# Official Unicode UAX #9 Reference & BiDi Guideline for RTLShield AI

## 1. Verified BibLaTeX Citation

```bibtex
@techreport{unicode-uax9,
  author      = {Davis, Mark and Lanin, Aharon and Glass, Andrew},
  title       = {Unicode Standard Annex \#9: Unicode Bidirectional Algorithm},
  institution = {The Unicode Consortium},
  type        = {Unicode Standard Annex},
  number      = {9},
  year        = {2024},
  note        = {Revision 48, Unicode Version 16.0.0},
  url         = {https://www.unicode.org/reports/tr9/}
}
```

- **Authors / Editors:** Mark Davis, Aharon Lanin, Andrew Glass
- **Title:** Unicode Standard Annex #9: Unicode Bidirectional Algorithm
- **Standard / Venue:** The Unicode Consortium (Unicode Standard Annex #9)
- **Canonical Latest URL:** `https://www.unicode.org/reports/tr9/` (Revision 48 permalink: `https://www.unicode.org/reports/tr9/tr9-48.html`)

## 2. Practical BiDi Guideline for RTLShield AI

**Always Prefer Explicit Directional Isolates (`LRI`/`RLI`/`FSI` + `PDI` or `\textenglish{...}` / `<bdi>`) Over Unisolated Embeddings for Inline LTR Tokens in RTL Sentences.**

When embedding inline Left-to-Right (LTR) technical tokens—such as paths, code identifiers, version numbers with punctuation, mathematical expressions, or paired brackets (e.g., `v2.4 (beta)` or `foo/bar.py:42`)—inside Right-to-Left (RTL) Hebrew or Arabic paragraphs, weak and neutral characters (`W`, `N`, `ON`, `ET`, `CS`) adjacent to the embedded span can be captured by the surrounding RTL paragraph embedding level under UAX #9 rules (`N1`–`N2` and `W1`–`W7`), causing trailing punctuation, parentheses, or numbers to jump to the wrong side of the token.

- **Rule for RTLShield AI Detectors & Fixers:** Flag unisolated inline LTR spans that contain or border neutral/weak characters (punctuation, brackets, hyphens, colons, slashes, or numbers) inside an RTL context. Wrap each span in an explicit directional isolate—using Unicode isolate controls (`U+2066` `LRI` ... `U+2069` `PDI`), HTML `<bdi dir="ltr">...</bdi>`, or LuaLaTeX/`babel` explicit language/direction switches (`\textenglish{...}` / `\foreignlanguage{english}{...}`)—so that the embedded span appears to the surrounding RTL paragraph as a single neutral object (`U+FFFC`-like behavior in UAX #9) and never corrupts neighboring RTL word order or bracket pairing (`BPA`).

---
_agymesh 1.11 - © 2026 Dr. Yoram Segal, Gal Technologies Artificial Intelligence Ltd. All rights reserved._
