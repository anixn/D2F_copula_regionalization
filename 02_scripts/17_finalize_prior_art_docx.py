#!/usr/bin/env python3
"""Post-process the pandoc-rendered prior-art brief for readability.

- A4 landscape, 2 cm margins (the white-space matrix has 12 columns)
- Calibri 10 pt body, tighter table text
- header row repeats across pages
- update the TOC field so Word/LibreOffice can populate it

Usage:
    python 02_scripts/17_finalize_prior_art_docx.py
"""

from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

ROOT = Path(__file__).resolve().parents[1]
DOCX = ROOT / "05_documents" / "prior_art_search.docx"


def set_cell_margins(table, top=40, bottom=40, left=70, right=70) -> None:
    tbl_pr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for tag, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tbl_pr.append(mar)


def repeat_header(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    tr_pr.append(el)


def main() -> None:
    if not DOCX.exists():
        raise SystemExit(f"Missing {DOCX}; run pandoc first")

    doc = Document(DOCX)

    for section in doc.sections:
        section.orientation = WD_ORIENT.LANDSCAPE
        section.page_width = Cm(29.7)
        section.page_height = Cm(21.0)
        section.left_margin = Cm(2.0)
        section.right_margin = Cm(2.0)
        section.top_margin = Cm(1.8)
        section.bottom_margin = Cm(1.8)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10)
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.05

    for name, size in (("Heading 1", 16), ("Heading 2", 13), ("Heading 3", 11.5)):
        try:
            style = doc.styles[name]
        except KeyError:
            continue
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.color.rgb = None

    for table in doc.tables:
        table.autofit = True
        set_cell_margins(table)
        if table.rows:
            repeat_header(table.rows[0])
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    para.paragraph_format.space_after = Pt(0)
                    para.paragraph_format.line_spacing = 1.0
                    for run in para.runs:
                        run.font.size = Pt(8)

    # Ask Word to refresh the TOC field on open.
    settings = doc.settings.element
    update = OxmlElement("w:updateFields")
    update.set(qn("w:val"), "true")
    settings.append(update)

    doc.save(DOCX)
    print(f"Finalised {DOCX}")


if __name__ == "__main__":
    main()
