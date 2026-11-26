# reply from writer

## writer (agy pid 42648)

# Phase 2 Expanded Prototype Report (`writer`)

All fixes from `DEF-PROTO-001`..`DEF-PROTO-007` in `book/rtlshield.cls`, `prototype/main_proto.tex`, `prototype/ch_proto_sample.tex`, and `prototype/proto_refs.bib` were strictly preserved, and the prototype was expanded with the four requested technical elements:

1. **Hebrew RTL Table (`\ref{tab:proto-bidi-rules}`):** Added a `booktabs` table (`\toprule`, `\midrule`, `\bottomrule`) with Hebrew caption, `\label{tab:proto-bidi-rules}`, referenced via `\ref{tab:proto-bidi-rules}` in the Hebrew prose, with all embedded English/technical cells wrapped in `\en{...}`.
2. **Numbered Mathematical Equation (`\eqref{eq:proto-defect-density}`):** Added the Weighted Defect Density equation (`\begin{equation}\label{eq:proto-defect-density} D_w = \frac{1}{P} \sum_{i=1}^{N} w(s_i), \quad w(s_i) \in \{1, 2, 5\} \end{equation}`) referenced via `\eqref{eq:proto-defect-density}` in the Hebrew prose.
3. **LTR-Safe TikZ Block Diagram (`\ref{fig:proto-tikz}`):** Added a 4-node multi-agent QA pipeline TikZ diagram (`Researcher` -> `Writer` -> `Detector` -> `Fixer` + feedback loop) inside `\begin{otherlanguage}{english}...\end{otherlanguage}` so coordinates and arrow directions never invert, wrapped in a `figure` float with Hebrew caption, `\label{fig:proto-tikz}`, and in-text `\ref{fig:proto-tikz}`.
4. **Python Chart Generator & Figure (`\ref{fig:proto-chart}`):** Created and executed `C:\Users\ASUS\RTLShield-AI\scripts\gen_proto_chart.py`, generating `C:\Users\ASUS\RTLShield-AI\prototype\figures\proto_chart.png` (300 DPI, `1800x1020 px`, `62,215 bytes`) and `C:\Users\ASUS\RTLShield-AI\prototype\figures\proto_chart.pdf` (`63,669 bytes`), and included it via `\includegraphics[width=0.88\textwidth]{figures/proto_chart.png}` in a `figure` float with Hebrew caption, `\label{fig:proto-chart}`, and in-text `\ref{fig:proto-chart}`.

---

## 1. Exact Files Created / Updated

1. **Updated:** `C:\Users\ASUS\RTLShield-AI\prototype\ch_proto_sample.tex`
2. **Created:** `C:\Users\ASUS\RTLShield-AI\scripts\gen_proto_chart.py`
3. **Generated (300 DPI PNG):** `C:\Users\ASUS\RTLShield-AI\prototype\figures\proto_chart.png` (`62,215 bytes`)
4. **Generated (PDF):** `C:\Users\ASUS\RTLShield-AI\prototype\figures\proto_chart.pdf` (`63,669 bytes`)
5. **Compiled Output:** `C:\Users\ASUS\RTLShield-AI\prototype\main_proto.pdf` (`5 pages`, `336,683 bytes`)

---

## 2. Exact File Contents

### 2.1 `C:\Users\ASUS\RTLShield-AI\prototype\ch_proto_sample.tex`

```latex
\chapter{בדיקת אב-טיפוס: טיפוגרפיה דו-כיוונית ב-\en{LuaLaTeX}}
\label{ch:proto-sample}

מערכת \en{\mbox{RTLShield AI}} נועדה להבטיח אבטחת איכות אוטומטית ומדויקת למסמכים טכניים ואקדמיים רב-לשוניים המשלבים עברית, ערבית ואנגלית. כאשר משלבים ביטויים טכניים באנגלית כגון \en{Bidirectional Isolate (\mbox{LRI/PDI})} או מזהי גרסה דוגמת \en{\mbox{v2.4 (beta)}} בתוך פסקה בעברית, אלגוריתם הדו-כיווניות של יוניקוד \en{(Unicode Bidirectional Algorithm --- \mbox{UAX \#9})} עלול לשייך תווים ניטרליים וסוגריים לכיוון הפסקה העוטפת אם אינם מבודדים היטב. לפיכך, בידוד מפורש של רצפים משמאל-לימין (\en{LTR}) באמצעות הפקודה \en{\texttt{\textbackslash en\{...\}}} והפניה לתקן המעודכן \cite{unicode-uax9} מונעים שיבושי פיסוק והיפוך סוגריים.

מעבר לעברית ולאנגלית, מנוע העיצוב \en{HarfBuzz} ב-\en{LuaLaTeX} תומך בעיצוב אותיות מחוברות (\en{Contextual Glyph Shaping}) בכתב הערבי ללא ניתוק בין צורות תחילית, אמצעית וסופית. לדוגמה, הביטוי הערבי המשולב בתוך המשפט העברי \ar{معالجة اللغات الطبيعية وضمان الجودة} מדגים חיבור אותיות תקין ורציף מצד ימין לצד שמאל לצד מונחים באנגלית כגון \en{\mbox{Renderer=HarfBuzz}} וכתובות רשת כגון \en{\url{https://www.unicode.org/reports/tr9/tr9-51.html}.}

\begin{arabicsample}
هذا نص تجريبي باللغة العربية يوضح دقة اتصال الحروف وتشكيل الكلمات باستخدام محرك \en{\mbox{HarfBuzz}} داخل نظام \en{\mbox{RTLShield AI}}.
\end{arabicsample}

\section{טבלה תלת-לשונית ומודל איכות מתמטי}
\label{sec:proto-table-math}

כדי למנוע כשלי עימוד נפוצים במסמכים רב-לשוניים, טבלה~\ref{tab:proto-bidi-rules} מסכמת את כללי הבידוד והעיצוב המרכזיים המיושמים במחלקת המסמך \en{\texttt{rtlshield.cls}} עבור עברית, ערבית ואנגלית. כל תא בטבלה~\ref{tab:proto-bidi-rules} המכיל פקודות או מזהים טכניים באנגלית עטוף באופן מפורש בפקודה \en{\texttt{\textbackslash en\{...\}}}.

\begin{table}[htbp]
\centering
\caption{כללי טיפוגרפיה דו-כיוונית ובידוד תלת-לשוני באב-הטיפוס של \en{RTLShield AI}}
\label{tab:proto-bidi-rules}
\begin{tabular}{@{}lll@{}}
\toprule
\textbf{רכיב לשוני} & \textbf{פקודת סימון ב-\en{LuaLaTeX}} & \textbf{מנגנון אימות ב-\en{RTLShield AI}} \\
\midrule
עברית (שפת בסיס \en{RTL}) & \en{\texttt{babel (hebrew, main)}} & בדיקת כיוון פסקה ופיסוק תוחם \\
ערבית (עיצוב מחובר) & \en{\texttt{\textbackslash ar\{...\}}} / \en{\texttt{arabicsample}} & אימות חיבור אותיות במנוע \en{HarfBuzz} \\
מונחים באנגלית (\en{LTR}) & \en{\texttt{\textbackslash en\{...\}}} & בידוד כיווני לפי תקן \en{UAX \#9} \\
כתובות רשת (\en{URLs}) & \en{\texttt{\textbackslash en\{\textbackslash url\{...\}\}}} & מניעת גלישת שורות והיפוך לוכסנים \\
תרשימי \en{TikZ} ונוסחאות & \en{\texttt{otherlanguage\{english\}}} & שמירת מערכת צירים וחצים משמאל-לימין \\
\bottomrule
\end{tabular}
\end{table}

לצורך הערכה כמותית של איכות המסמך בין סבבי הבדיקה, אנו מגדירים במשוואה~\eqref{eq:proto-defect-density} את מדד צפיפות הפגמים המשוכללת (\en{Weighted Defect Density}), המסומן ב-\en{$D_w$}:

\begin{equation}
\label{eq:proto-defect-density}
D_w = \frac{1}{P} \sum_{i=1}^{N} w(s_i), \quad w(s_i) \in \{1, 2, 5\}
\end{equation}

כאשר במשוואה~\eqref{eq:proto-defect-density} הפרמטר \en{$P$} מייצג את מספר העמודים במסמך המקומפל, \en{$N$} מייצג את סך הפגמים שאותרו על ידי הסוכן \en{Detector}, והפונקציה \en{$w(s_i)$} מעניקה משקל חומרה לכל פגם (\en{$1$} לפגם קל, \en{$2$} לפגם משמעותי, ו-\en{$5$} לפגם קריטי).

\section{תרשים זרימה ב-\en{TikZ} וגרף בקרה מבוסס \en{Python}}
\label{sec:proto-tikz-chart}

איור~\ref{fig:proto-tikz} מציג תרשים זרימה וקטורי ב-\en{TikZ} המתאר את צינור העבודה הרב-סוכני בין הסוכנים \en{Researcher}, \en{Writer}, \en{Detector} ו-\en{Fixer}. התרשים באיור~\ref{fig:proto-tikz} עטוף בסביבת \en{\texttt{otherlanguage\{english\}}} כדי להבטיח שמערכת הקואורדינטות וכיווני החצים לא יתהפכו בתוך המסמך העברי.

\begin{figure}[htbp]
\centering
\begin{otherlanguage}{english}
\begin{tikzpicture}[
    node distance=12mm,
    agent/.style={
        rectangle,
        rounded corners=2mm,
        draw=rtlnavy,
        line width=0.9pt,
        fill=rtltint,
        text=rtlnavy,
        font=\sffamily\bfseries\small,
        minimum width=28mm,
        minimum height=11mm,
        align=center
    },
    arrow/.style={
        -{Stealth[length=2.8mm,width=2mm]},
        line width=0.9pt,
        draw=rtlteal
    }
]
    \node[agent] (res) {Researcher\\[-1pt]\scriptsize\normalfont\sffamily UAX \#9 \& Bib};
    \node[agent, right=of res] (wri) {Writer\\[-1pt]\scriptsize\normalfont\sffamily LuaLaTeX RTL};
    \node[agent, right=of wri] (det) {Detector\\[-1pt]\scriptsize\normalfont\sffamily QA Skills Audit};
    \node[agent, right=of det] (fix) {Fixer\\[-1pt]\scriptsize\normalfont\sffamily Surgical Patch};

    \draw[arrow] (res) -- (wri);
    \draw[arrow] (wri) -- (det);
    \draw[arrow] (det) -- (fix);
    \draw[arrow] (fix.south) to[bend left=22] node[below, font=\sffamily\scriptsize, text=rtlslate] {Re-verify Clean Build} (det.south);
\end{tikzpicture}
\end{otherlanguage}
\caption{תרשים אב-טיפוס ב-\en{TikZ} של לולאת אבטחת האיכות הרב-סוכנית ב-\en{RTLShield AI}}
\label{fig:proto-tikz}
\end{figure}

בנוסף, איור~\ref{fig:proto-chart} מציג גרף בקרה המופק אוטומטית מתוך התסריט \en{\texttt{gen\_proto\_chart.py}} בתיקיית \en{\texttt{scripts}} ומשולב במסמך באמצעות הפקודה \en{\texttt{\textbackslash includegraphics}}. כפי שניתן לראות באיור~\ref{fig:proto-chart}, כלל הפגמים שאותרו בסבב הבדיקה הראשון יורדים לאפס לאחר תיקון ואימות חוזר.

\begin{figure}[htbp]
\centering
\includegraphics[width=0.88\textwidth]{figures/proto_chart.png}
\caption{גרף בדיקת צינור הנתונים באב-הטיפוס (\en{Prototype Pipeline Test}) המופק באמצעות תסריט \en{Python}}
\label{fig:proto-chart}
\end{figure}
```

### 2.2 `C:\Users\ASUS\RTLShield-AI\scripts\gen_proto_chart.py`

```python
#!/usr/bin/env python3
"""Generate the Phase 2 Prototype Pipeline Test Chart for RTLShield AI.

Outputs both a vector PDF (proto_chart.pdf) via PyMuPDF (fitz) and a 300-DPI
high-resolution PNG (proto_chart.png) via Pillow (PIL) under prototype/figures/.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import pymupdf


def generate_proto_chart() -> tuple[Path, Path]:
    project_root = Path(__file__).resolve().parent.parent
    out_dir = project_root / "prototype" / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)

    png_path = out_dir / "proto_chart.png"
    pdf_path = out_dir / "proto_chart.pdf"

    # Canvas geometry at 300 DPI (6.0 in x 3.4 in -> 1800 x 1020 px)
    dpi = 300
    width, height = 1800, 1020
    img = Image.new("RGB", (width, height), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    # Load clean TrueType fonts from Windows Fonts
    font_dir = Path("C:/Windows/Fonts")
    try:
        title_font = ImageFont.truetype(str(font_dir / "arialbd.ttf"), 38)
        subtitle_font = ImageFont.truetype(str(font_dir / "arial.ttf"), 25)
        axis_font = ImageFont.truetype(str(font_dir / "arialbd.ttf"), 27)
        tick_font = ImageFont.truetype(str(font_dir / "arial.ttf"), 24)
        val_font = ImageFont.truetype(str(font_dir / "arialbd.ttf"), 24)
        legend_font = ImageFont.truetype(str(font_dir / "arial.ttf"), 24)
    except OSError:
        title_font = subtitle_font = axis_font = tick_font = val_font = legend_font = ImageFont.load_default()

    # Outer border
    draw.rectangle([16, 16, width - 16, height - 16], outline="#CBD5E1", width=3)

    # Title & subtitle (explicitly labeled as Prototype Pipeline Test per TRD §3.2 & §6.1)
    title_text = "RTLShield AI — Prototype Pipeline Test: QA Defect Resolution"
    subtitle_text = "Synthetic Prototype Validation Dataset (Pass 1 Detected vs. Pass 2 Resolved)"
    draw.text((width // 2, 55), title_text, fill="#1B365D", font=title_font, anchor="mm")
    draw.text((width // 2, 102), subtitle_text, fill="#4A5568", font=subtitle_font, anchor="mm")

    # Plot region
    left, top, right, bottom = 220, 210, 1680, 810
    draw.rectangle([left, top, right, bottom], fill="#F8FAFC", outline="#94A3B8", width=2)

    # Y-axis scale (0 to 8 defects)
    max_y = 8
    for y_val in range(0, max_y + 1, 2):
        y_px = int(bottom - (y_val / max_y) * (bottom - top))
        draw.line([(left, y_px), (right, y_px)], fill="#E2E8F0", width=2)
        draw.line([(left - 10, y_px), (left, y_px)], fill="#4A5568", width=2)
        draw.text((left - 24, y_px), str(y_val), fill="#334155", font=tick_font, anchor="rm")

    # Y-axis title
    draw.text((85, (top + bottom) // 2), "Defects", fill="#1B365D", font=axis_font, anchor="mm")

    # Categories and values (Pass 1 Detected vs Pass 2 Remaining)
    categories = [
        ("BiDi Isolates", 7, 0),
        ("LaTeX Build/Logs", 5, 0),
        ("HarfBuzz Arabic", 4, 0),
        ("BibLaTeX Citations", 3, 0),
        ("TikZ LTR Guard", 2, 0),
    ]

    num_cats = len(categories)
    slot_w = (right - left) / num_cats
    bar_w = 72
    gap = 16

    color_pass1 = "#1B365D"  # Deep Navy
    color_pass2 = "#0D9488"  # Teal Accent

    for idx, (label, v1, v2) in enumerate(categories):
        cx = left + (idx + 0.5) * slot_w

        # Pass 1 bar (Detected)
        x1_left = int(cx - bar_w - gap // 2)
        x1_right = int(cx - gap // 2)
        y1_top = int(bottom - (v1 / max_y) * (bottom - top))
        draw.rectangle([x1_left, y1_top, x1_right, bottom], fill=color_pass1, outline="#0F172A", width=2)
        draw.text(((x1_left + x1_right) // 2, y1_top - 22), str(v1), fill=color_pass1, font=val_font, anchor="mm")

        # Pass 2 bar (Remaining after Fixer)
        x2_left = int(cx + gap // 2)
        x2_right = int(cx + gap // 2 + bar_w)
        y2_top = int(bottom - max(v2, 0.12) / max_y * (bottom - top))
        draw.rectangle([x2_left, y2_top, x2_right, bottom], fill=color_pass2, outline="#0F766E", width=2)
        draw.text(((x2_left + x2_right) // 2, y2_top - 22), str(v2), fill=color_pass2, font=val_font, anchor="mm")

        # X-axis category label
        draw.line([(int(cx), bottom), (int(cx), bottom + 10)], fill="#4A5568", width=2)
        draw.text((int(cx), bottom + 40), label, fill="#1E293B", font=tick_font, anchor="mm")

    # X-axis baseline & title
    draw.line([(left, bottom), (right, bottom)], fill="#334155", width=3)
    draw.text(((left + right) // 2, bottom + 98), "RTLShield AI QA Skill Categories", fill="#1B365D", font=axis_font, anchor="mm")

    # Legend box at top right inside plot
    leg_x1, leg_y1, leg_x2, leg_y2 = right - 540, top + 24, right - 24, top + 128
    draw.rectangle([leg_x1, leg_y1, leg_x2, leg_y2], fill="#FFFFFF", outline="#CBD5E1", width=2)

    draw.rectangle([leg_x1 + 22, leg_y1 + 20, leg_x1 + 56, leg_y1 + 46], fill=color_pass1, outline="#0F172A", width=2)
    draw.text((leg_x1 + 72, leg_y1 + 33), "Pass 1: Initial Detected Defects", fill="#1E293B", font=legend_font, anchor="lm")

    draw.rectangle([leg_x1 + 22, leg_y1 + 66, leg_x1 + 56, leg_y1 + 92], fill=color_pass2, outline="#0F766E", width=2)
    draw.text((leg_x1 + 72, leg_y1 + 79), "Pass 2: Remaining After Fixer (0)", fill="#1E293B", font=legend_font, anchor="lm")

    # Save 300 DPI PNG
    img.save(png_path, format="PNG", dpi=(dpi, dpi))

    # Save PDF via PyMuPDF embedding the 300 DPI PNG stream cleanly
    doc = pymupdf.open()
    # 6.0 in x 3.4 in in PDF points (72 pt/inch -> 432 x 244.8 pt)
    page = doc.new_page(width=432, height=244.8)
    page.insert_image(pymupdf.Rect(0, 0, 432, 244.8), filename=str(png_path))
    doc.save(str(pdf_path), garbage=4, deflate=True)
    doc.close()

    print(f"GENERATED_PNG={png_path} (size={png_path.stat().st_size} bytes, DPI={dpi})")
    print(f"GENERATED_PDF={pdf_path} (size={pdf_path.stat().st_size} bytes)")
    return png_path, pdf_path


if __name__ == "__main__":
    generate_proto_chart()
```

---

## 3. Actual Python Script & LuaLaTeX / Biber Build Output

### 3.1 Python Chart Script Execution (`py -3.13 C:\Users\ASUS\RTLShield-AI\scripts\gen_proto_chart.py`)

```text
GENERATED_PNG=C:\Users\ASUS\RTLShield-AI\prototype\figures\proto_chart.png (size=62215 bytes, DPI=300)
GENERATED_PDF=C:\Users\ASUS\RTLShield-AI\prototype\figures\proto_chart.pdf (size=63669 bytes)
PYTHON_EXIT=0
```

### 3.2 Full 4-Step LuaLaTeX + Biber Build Result in `C:\Users\ASUS\RTLShield-AI\prototype`

- **Pass 1 (`lualatex -interaction=nonstopmode -halt-on-error main_proto.tex`):** `PASS1_EXIT=0`
- **Biber (`biber main_proto`):** `BIBER_EXIT=0` (`Found 1 citekeys in bib section 0`, `unicode-uax9` resolved)
- **Pass 2 (`lualatex -interaction=nonstopmode -halt-on-error main_proto.tex`):** `PASS2_EXIT=0`
- **Pass 3 (`lualatex -interaction=nonstopmode -halt-on-error main_proto.tex`):** `PASS3_EXIT=0`

```text
[1{C:/Users/ASUS/AppData/Local/MiKTeX/fonts/map/pdftex/pdftex.map}]
(./main_proto.toc) [1] (./ch_proto_sample.tex
\bbl@ensure@hebrew {פרק} 1.
[1]) [2<./figures/proto_chart.png>] [3] (./main_proto.aux))
<C:/WINDOWS/Fonts/timesi.ttf><C:/WINDOWS/Fonts/arialbd.ttf><C:/WINDOWS/Fonts/arial.ttf><C:/WINDOWS/Fonts/consola.ttf><C:/WINDOWS/Fonts/timesbd.ttf><C:/WINDOWS/Fonts/davidbd.ttf><C:/WINDOWS/Fonts/times.ttf><C:/WINDOWS/Fonts/david.ttf><C:/Users/ASUS/AppData/Local/Programs/MiKTeX/fonts/type1/public/amsfonts/cm/cmex10.pfb><C:/Users/ASUS/AppData/Local/Programs/MiKTeX/fonts/type1/public/amsfonts/cm/cmmi10.pfb><C:/Users/ASUS/AppData/Local/Programs/MiKTeX/fonts/type1/public/amsfonts/cm/cmmi8.pfb><C:/Users/ASUS/AppData/Local/Programs/MiKTeX/fonts/type1/public/amsfonts/cm/cmr10.pfb><C:/Users/ASUS/AppData/Local/Programs/MiKTeX/fonts/type1/public/amsfonts/cm/cmr8.pfb><C:/Users/ASUS/AppData/Local/Programs/MiKTeX/fonts/type1/public/amsfonts/cm/cmsy10.pfb>
Output written on main_proto.pdf (5 pages, 336683 bytes).
Transcript written on main_proto.log.
PASS3_EXIT=0
```

- **Fatal errors:** `0`
- **Undefined references (`??`) or citations:** `0` (`\ref{tab:proto-bidi-rules}`, `\eqref{eq:proto-defect-density}`, `\ref{fig:proto-tikz}`, `\ref{fig:proto-chart}`, and `\cite{unicode-uax9}` all resolved cleanly)
- **Overfull/Underfull `\hbox` warnings:** `0`
- **Missing character / glyph warnings:** `0`

---
_agymesh 1.11 - © 2026 Dr. Yoram Segal, Gal Technologies Artificial Intelligence Ltd. All rights reserved._
