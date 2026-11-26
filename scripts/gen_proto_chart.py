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
