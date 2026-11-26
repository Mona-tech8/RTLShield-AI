# RTLShield AI: Robust Bidirectional Typography & Autonomous Multi-Agent QA for LuaLaTeX

[![Bar-Ilan University](https://img.shields.io/badge/Bar--Ilan%20University-Dept.%20of%20Management-1B365D.svg)](https://www.biu.ac.il/)
[![Course](https://img.shields.io/badge/Course-Generative%20AI-0D9488.svg)](https://github.com/DrYoramSegal/agy-multi-agent-mesh)
[![Engine](https://img.shields.io/badge/Engine-LuaLaTeX%20%2B%20HarfBuzz-blue.svg)](https://luatex.org/)
[![Mesh](https://img.shields.io/badge/agymesh-5%20Agents%20Active-D97706.svg)](./agymesh/)
[![QA Status](https://img.shields.io/badge/Detector%20QA-100%25%20Verified-0D9488.svg)](./qa_evidence/)

> **Group Code:** `zai-mona`  
> **Course:** Generative Artificial Intelligence (בינה מלאכותית יוצרת), Bar-Ilan University, Dept. of Management  
> **Academic Advisor:** Dr. Yoram Segal  
> **Core Theme:** *"RTLShield AI — From Chaos to Clarity"*  
> **Deliverable:** 27-page Hebrew academic book ([`book/main.pdf`](./book/main.pdf)) compiled with LuaLaTeX and Biber.  
> **Official Repository:** [https://github.com/Mona-tech8/RTLShield-AI](https://github.com/Mona-tech8/RTLShield-AI)

---

## 1. Overview & Visual Editorial Highlights

**RTLShield AI** addresses the complex challenges of bidirectional (BiDi) typesetting in academic publishing, where right-to-left (RTL) Hebrew and Arabic prose intertwine with left-to-right (LTR) English citations, URLs, code snippets, mathematical formulas, and TikZ architecture diagrams.

Our project introduces **"The Book That Audits Itself"**, featuring:
- **Two-Column BiDi Error Lab:** Side-by-side diagnostic cards comparing corrupted BiDi runs with isolated LTR and HarfBuzz-shaped corrections.
- **Reader Challenge ("Can You Spot the Bug?"):** Forensic examination of trailing period inversion (`DEF-PROTO-001`) and Arabic font boundary failure (`DEF-INC-001`).
- **Agent Black Box Communication Timeline:** Full-page visual mapping of genuine `agymesh` peer-to-peer event transactions.
- **Empirical Multi-Agent Mesh:** Five specialized AGY mesh agents working over peer-to-peer JSON-RPC.
- **Reproducible Self-Audit Panel:** Live verification matrix confirming 0 fatal errors, 0 missing glyphs, and exact page budget compliance.

### Team Collaboration & Shared-Device Workflow

We collaborated on the RTLShield AI project through Zoom meetings and shared working sessions, using a single laptop and GitHub account to manage and publish the project.

As a result, the Git commit history reflects our shared development environment rather than separate GitHub contributions from each student.

Both team members are responsible for understanding the complete project and will be prepared to explain its implementation, technical decisions, and results during the course examination.

---

## 2. Rendered Visual Previews (From the 27-Page Book)

| Physical Page 11: Reader Challenge & Arabic Hygiene | Physical Page 17: Agent Black Box Timeline | Physical Page 23: What AI Missed & Self-Audit |
|:---:|:---:|:---:|
| ![Page 11 Preview](./qa_evidence/final_freeze_p11.png) | ![Page 17 Preview](./qa_evidence/final_freeze_p17.png) | ![Page 23 Preview](./qa_evidence/final_freeze_p23.png) |
| *Figure 2.2: "Can You Spot the BiDi Bug?"* | *Figure 4.2: Full-page Agent Black Box timeline* | *Human Review Incident & Table 6.2 Self-Audit* |

---

## 3. Five-Agent Mesh Architecture (`agymesh`)

The project runs an autonomous mesh configured in [`agymesh/team.json`](./agymesh/team.json) and coordinated via `agymesh.exe`:

| Agent | PID | Specialization | Assigned Tools & Skills | Authentic Deliverable |
|---|---|---|---|---|
| **`master`** | 32196 | Task orchestration, agenda scheduling | `agymesh wait, send, ping-all` | Mesh agenda, run synchronization |
| **`researcher`** | 42200 | Primary source verification & metadata | `citation-verifier` | Verified BibLaTeX keys in `references.bib` |
| **`writer`** | 39376 | Modular Hebrew LaTeX authoring | `rtlshield.cls, tikz` | 7 Modular chapters in `book/chapters/` |
| **`detector`** | 42204 | Visual & structural QA audit | `visual-pdf-audit, bidi-typography-qa` | Audit reports & `qa_findings.csv` |
| **`fixer`** | 36608 | Surgical minimal code remediation | `lualatex, biber` | Minimal diff patches & verified fixes |

---

## 4. Empirical Evaluation & Red Team Case File

### Methodological Segregation
We maintain a strict separation between:
1. **Seeded Error Tests (`DEF-SEED-001..003`):** 3 intentional defects in `prototype/error_test/` (unwrapped LTR token, unjoined Arabic sentence, missing BibLaTeX key) resolved in a single atomic iteration ($\rho = 100\%$). Documented in [`qa_evidence/seeded_error_test_qa_report.md`](./qa_evidence/seeded_error_test_qa_report.md).
2. **Organic Production Findings (`DEF-PROTO-001..007`):** 7 genuine defects detected during prototype and document class development, documented in [`qa_evidence/qa_findings.csv`](./qa_evidence/qa_findings.csv).

### Red Team Incident Case File: DEF-INC-001 (Arabic Font Boundary Failure)
- **Symptom:** Arabic sentence rendered as detached, isolated letterforms without cursive joining.
- **Root Cause:** Standard LuaLaTeX completed with `Exit Code 0` alongside non-fatal font warnings (`Missing character in font...`) because glyph codepoints were valid Unicode. However, the default Hebrew font (`David`) lacks Arabic GSUB tables, causing HarfBuzz to fallback without cursive shaping.
- **Surgical Patch:** Wrapped the run in `\ar{...}` pointing to `Arial` under `Script=Arabic`.
- **Skill Evolution:** Upgraded `.agents/skills/bidi-typography-qa` with codified rules and verification guidelines for unisolated Arabic Unicode ranges (`U+0600..U+06FF`) and cross-script leakage checks.

### What Our AI Missed: The Silent Cross-Script Leakage
A subtle Hebrew conjunction "או" (`U+05D0 + U+05D5`) was accidentally inserted into an Arabic paragraph. Because LuaLaTeX used fallback shaping without crashing, automated tools initially overlooked it. Human-in-the-loop review identified the foreign letterforms, leading to a surgical fix (`أو`, `U+0623 + U+0648`) and an upgraded script pollution detector in `.agents/skills/bidi-typography-qa`.

---

## 5. Compliance & Prompt Preservation Disclosure

To uphold academic integrity and empirical transparency:
- **Authentic Journal Records:** All agent communication timestamps, task IDs, and peer responses are preserved in [`qa_evidence/agymesh_logs/journal.jsonl`](./qa_evidence/agymesh_logs/journal.jsonl).
- **Human Prompt Archive:** Located in [`prompts/README.md`](./prompts/README.md) with transparent disclosure of early unrecorded setup sessions. No synthetic prompts have been retrofitted.
- **Zero Hallucinated Metrics:** Token efficiency is documented as architectural context scoping (passing filtered diffs rather than monolithic log files), without unmeasured numerical benchmarks.

---

## 6. How to Build the Book

```powershell
# Navigate to the book directory from the project root
Set-Location book

# Compile using LuaLaTeX and Biber
lualatex --interaction=nonstopmode main.tex
biber main
lualatex --interaction=nonstopmode main.tex
```

Verified output: `main.pdf` (**Exactly 27 pages**, 0 fatal errors, 0 missing glyphs, 0 undefined citations).
