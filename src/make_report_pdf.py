"""Create a PDF copy of REPORT.md with embedded figures."""

from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
REPORT_MD = ROOT / "REPORT.md"
REPORT_PDF = ROOT / "REPORT.pdf"


def clean_inline(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("**", "")
        .replace("`", "")
    )


def table_from_lines(lines: list[str]) -> Table:
    rows = []
    for line in lines:
        cells = [clean_inline(c.strip()) for c in line.strip().strip("|").split("|")]
        if set(cells[0].replace("-", "").replace(":", "")) == set() if cells else False:
            continue
        if all(set(c.replace("-", "").replace(":", "").strip()) == set() for c in cells):
            continue
        rows.append(cells)
    if len(rows) > 1 and all(set(c.replace("-", "").replace(":", "").strip()) == set() for c in rows[1]):
        rows.pop(1)
    max_cols = max(len(r) for r in rows)
    for row in rows:
        row.extend([""] * (max_cols - len(row)))
    table = Table(rows, repeatRows=1)
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eef2")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#1f2933")),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#b7c2cc")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 6.7),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 3),
                ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ]
        )
    )
    return table


def build_pdf() -> None:
    styles = getSampleStyleSheet()
    styles["Title"].fontSize = 18
    styles["Heading1"].fontSize = 14
    styles["Heading2"].fontSize = 11
    styles["BodyText"].fontSize = 8.7
    styles["BodyText"].leading = 11

    doc = SimpleDocTemplate(
        str(REPORT_PDF),
        pagesize=letter,
        rightMargin=0.55 * inch,
        leftMargin=0.55 * inch,
        topMargin=0.55 * inch,
        bottomMargin=0.55 * inch,
    )
    story = []
    table_buf: list[str] = []

    def flush_table() -> None:
        nonlocal table_buf
        if table_buf:
            story.append(table_from_lines(table_buf))
            story.append(Spacer(1, 8))
            table_buf = []

    for raw in REPORT_MD.read_text().splitlines():
        line = raw.rstrip()
        if line.startswith("|"):
            table_buf.append(line)
            continue
        flush_table()
        if not line:
            story.append(Spacer(1, 5))
            continue
        if line.startswith("# "):
            story.append(Paragraph(clean_inline(line[2:]), styles["Title"]))
            story.append(Spacer(1, 8))
        elif line.startswith("## "):
            story.append(Paragraph(clean_inline(line[3:]), styles["Heading1"]))
            story.append(Spacer(1, 5))
        elif line.startswith("### "):
            story.append(Paragraph(clean_inline(line[4:]), styles["Heading2"]))
            story.append(Spacer(1, 4))
        elif line.startswith("!["):
            path = line.split("](", 1)[1].rstrip(")")
            image_path = ROOT / path
            if image_path.exists():
                story.append(Image(str(image_path), width=6.6 * inch, height=3.3 * inch, kind="proportional"))
                story.append(Spacer(1, 8))
        elif line.startswith("- "):
            story.append(Paragraph("- " + clean_inline(line[2:]), styles["BodyText"]))
        elif line.startswith("```"):
            continue
        else:
            story.append(Paragraph(clean_inline(line), styles["BodyText"]))
    flush_table()
    doc.build(story)


if __name__ == "__main__":
    build_pdf()
    print(REPORT_PDF)
