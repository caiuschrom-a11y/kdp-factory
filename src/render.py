"""Render book content to KDP-ready PDF.

KDP standard sizes:
  6 x 9 inches (most common)
  8.5 x 11 inches (workbooks)
"""

from __future__ import annotations

from pathlib import Path

from reportlab.lib.pagesizes import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch as units_inch
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Frame, KeepTogether,
)


def render_journal_pdf(*, title: str, prompts: list[str], out_path: Path,
                        page_size: tuple[float, float] = (6 * inch, 9 * inch)) -> Path:
    """Generate a lined-journal PDF with one prompt per page."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(out_path), pagesize=page_size,
        leftMargin=0.5 * inch, rightMargin=0.5 * inch,
        topMargin=0.6 * inch, bottomMargin=0.6 * inch,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle("title", parent=styles["Heading1"], alignment=1, spaceAfter=18)
    prompt_style = ParagraphStyle("prompt", parent=styles["Normal"], fontSize=12, leading=16,
                                   spaceAfter=14, alignment=1)

    story: list = [Paragraph(title, title_style), Spacer(1, 0.5 * inch)]

    for i, p in enumerate(prompts, start=1):
        story.append(Paragraph(f"<b>Day {i}</b>", title_style))
        story.append(Paragraph(p, prompt_style))
        # Add ~14 horizontal lines (lined journal effect)
        for _ in range(14):
            story.append(Paragraph("_" * 60, styles["Normal"]))
            story.append(Spacer(1, 0.18 * inch))
        story.append(PageBreak())

    doc.build(story)
    return out_path
