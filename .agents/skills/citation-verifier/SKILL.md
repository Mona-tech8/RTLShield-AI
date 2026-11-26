---
name: citation-verifier
description: >-
  Verifies BibLaTeX bibliography files and in-text citations in RTLShield AI to
  ensure zero invented sources, 100% key resolution, complete bibliographic
  metadata, and verified primary source identifiers (DOI, official spec URL,
  or ISBN). Use whenever adding references, auditing drafts, or running final
  book QA.
---

# Bibliography & Citation Verification (`citation-verifier`)

Enforces `AC-11` (100% verified bibliography, zero hallucinated or placeholder citations) across `prototype/proto_refs.bib` and `book/bibliography/references.bib`.

## Boundaries & Tagging
- **Read-only on sources:** Never invent or silently alter bibliography entries; report unverified or malformed entries for `researcher` / `fixer`.
- **Origin tagging:** Tag every defect as `seeded_test` (`prototype/error_test/`) or `organic_production` (`prototype/` and `book/`).

## Inputs
- `.bib` database (`book/bibliography/references.bib` or `prototype/proto_refs.bib`)
- All `.tex` files citing keys (`\cite`, `\parencite`, `\textcite`, `\autocite`, `\footcite`)
- Biber `.blg` log file

## Step-by-Step Checks

### 1. Cross-Reference Integrity (`.tex` ↔ `.bib`)
- Extract every citation key used across all `.tex` files and compare against keys defined in the `.bib` file:
  - Cited key missing from `.bib` → **Critical**.
  - Duplicate key in `.bib` → **Critical**.
  - Uncited orphan entry in `.bib` (unless explicitly justified via `\nocite`) → **Minor**.
- Check `.blg` for `WARN - I didn't find a database entry for ...` or malformed UTF-8 / BibLaTeX field warnings.

### 2. Mandatory Metadata Completeness
For every entry in `.bib`, verify required fields by entry type:
- `@article` / `@inproceedings`: `author`, `title`, `year` (or `date`), `journaltitle`/`booktitle`, plus verifiable `doi` or authoritative `url`.
- `@book`: `author`/`editor`, `title`, `publisher`, `year` (or `date`), plus `isbn` or official URL.
- `@manual` / `@online` / `@report` (e.g., Unicode UAX #9, LuaTeX Manual, `babel` manual): `author`/`organization`, `title`, `year`/`date`, `url`, and `urldate`.
- Missing mandatory fields or placeholder values (`TBD`, `TODO`, `example.com`, `0000`, `Unknown`) → **Critical**.

### 3. Primary-Source Authenticity Audit (Anti-Hallucination Gate)
- Verify each entry represents a **real, identifiable primary source** (exact author spelling, accurate publication year, accurate title, real venue/organization, and authentic DOI/URL/ISBN).
- Flag any citation whose DOI/URL cannot be confirmed, whose author/year/title mismatch known records, or that was introduced by `writer` without `researcher` verification → **Critical**.
- Ensure mixed Hebrew/English bibliography entries preserve proper casing (`{LuaLaTeX}`, `{Unicode}`, `{BiDi}`, `{UAX \#9}`, `{HarfBuzz}`) so BibLaTeX title-casing does not lowercase acronyms (**Minor** / **Major**).

### 4. In-Text Claim Support
- Spot-check that each in-text `\cite{key}` genuinely supports the claim in the surrounding Hebrew sentence (e.g., UAX #9 cited for BiDi algorithm rules, not unrelated multi-agent claims). Mismatched attribution → **Major**.

## Severity Rubric
- **Critical (weight 5):** Unverified/hallucinated source, placeholder metadata, missing `.bib` key for an in-text citation, duplicate `.bib` key, broken/invalid DOI or URL.
- **Major (weight 2):** Missing required BibLaTeX field (year/venue/author), claim-to-citation mismatch, Biber parsing error.
- **Minor (weight 1):** Unprotected acronym casing (`lualatex` instead of `{LuaLaTeX}`), unused `.bib` entry, missing `urldate` on web standard.

## Required Output Format
Return a Markdown table matching `qa_evidence/qa_findings.csv`:
`| defect_id | error_origin | file_or_chapter | line_or_page | category | severity | evidence | recommended_fix |`

Use `category` values: `unverified_source`, `missing_citation_key`, `incomplete_bib_metadata`, `claim_mismatch`, or `bib_formatting`.

## Validation & Skill Evolution
- Re-run after `researcher`/`fixer` updates and a clean `biber` pass to verify 0 Critical/Major defects and 0 Biber warnings.
- If a bibliography formatting or verification edge case slips through, document the new check in this `SKILL.md` and record it in `qa_evidence/skills_evolution.md`.
