# RTLShield AI — Automated QA Summary

- **Overall Status:** `PASS` (5/5 automated checks passed)
- **Scope Note:** Generated strictly from live repository checks and preserved evidence (`qa_evidence/qa_findings.csv`, `qa_evidence/build_verified.log`, `qa_evidence/agymesh_logs/journal.jsonl`). Historical QA reports remain untouched.

## 1. Automated Verification Matrix

| Check | Status | Summary | Warnings | Errors |
|---|---|---|---|---|
| README Link Validation | `PASS` | Checked 113 links across 7 file(s): 107 local, 6 external, 0 anchors; 0 error(s), 0 warning(s). | 0 | 0 |
| Project Structure Verification | `PASS` | Verified 58/58 required files, 5/5 QA skills, 9 main.tex inputs, 8/8 cited BibLaTeX keys; 0 error(s). | 0 | 0 |
| Final PDF & Build Log Validation | `PASS` | main.pdf: 27 pages (budget 25-30), producer=LuaTeX-1.24.0; log fatal=0, missing_glyphs=0, overfull>6pt=0. | 0 | 0 |
| Agent Journal Analysis | `PASS` | 157 events (149 send, 8 join); kinds={'ping': 28, 'reply': 73, 'meshcheck': 4, 'task': 44}; 5/5 active senders; paired replies=73/73. | 0 | 0 |
| Unicode & BiDi Validation | `PASS` | Scanned rtlshield.cls + 14 .tex files: 460 \en{}, 3 \ar{}, 2 arabicsample, 3 tikzpicture; 0 error(s), 1 warning(s). | 1 | 0 |

## 2. Empirical Defect Registry (`qa_evidence/qa_findings.csv`)

Following Chapter 5 & Chapter 6 weights (`Critical = 3.0`, `Major = 1.5`, `Minor = 0.5`, `lambda = 0.10`), `organic_production` and `seeded_test` findings are reported separately:

| Origin | Baseline Pages | Total | Closed | Open | Critical | Major | Minor | Initial $D_w$ | Current $D_w$ | Current $Q$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `organic_production` | 4 | 7 | 7 | 0 | 1 | 3 | 3 | 2.250 | 0.000 | 100.00 |
| `seeded_test` | 3 | 3 | 3 | 0 | 2 | 1 | 0 | 2.500 | 0.000 | 100.00 |

## 3. Final Book & Build Log Snapshot

- **Compiled Book (`book/main.pdf`):** 27 pages (AC-01 budget: 25-30), Producer `LuaTeX-1.24.0`
- **Prototype PDFs:** `prototype/main_proto.pdf` (5 pages), `prototype/error_test/error_test.pdf` (3 pages)
- **Archived Build Log (`qa_evidence/build_verified.log`):** fatal=0, missing_glyphs=0, undefined_refs=0, overfull>6pt=0

## 4. `agymesh` Communication Journal Metrics

- **Total Records:** 157 (149 `send`, 8 `join`)
- **Message Kinds:** `{'ping': 28, 'reply': 73, 'meshcheck': 4, 'task': 44}`
- **Messages Sent by Agent:** `{'master': 60, 'detector': 26, 'researcher': 17, 'fixer': 22, 'writer': 24}`
- **Paired Replies:** 73/73

## 5. Diagnostics (Warnings & Errors)

- **WARN (Unicode & BiDi Validation):** book/chapters/ch06_empirical_evaluation.tex:44: Arabic character(s) wrapped inside \en{...} rather than \ar{...}
