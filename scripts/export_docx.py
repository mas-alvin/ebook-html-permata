#!/usr/bin/env python3
"""
Convert assembled src/book.html into a clean, richly formatted, fully editable Microsoft Word (.docx)
document stored alongside the PDF in result/. Preserves:
- A5 page layout (148mm x 210mm) & clean footer with dynamic page numbers
- Matching 15.5pt BAB X & Chapter Title headings (Heading 1)
- Unbolded narrative def_alinea paragraphs & italic/inline code spans
- Cardless, borderless VS Code Light Theme syntax-colored code blocks
- Uniform bordered callouts, native styled Word tables, embedded resized screenshots & AI figures
- Giant alphabetical section letters (A, B, C...) for Glosarium A-Z
"""

import argparse
import os
import re
from lxml import html as lhtml
from PIL import Image
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Mm, Pt, RGBColor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

SYN_COLORS = {
    "syn-kw": (RGBColor(0x00, 0x80, 0x00), False),
    "syn-var": (RGBColor(0x18, 0x14, 0x7C), False),
    "syn-str": (RGBColor(0xB8, 0x20, 0x20), False),
    "syn-num": (RGBColor(0x04, 0x51, 0xA5), False),
    "syn-tag": (RGBColor(0xBC, 0x78, 0x00), False),
    "syn-cls": (RGBColor(0x0F, 0x76, 0x6E), False),
    "syn-ann": (RGBColor(0xBC, 0x78, 0x00), False),
    "syn-com": (RGBColor(0x64, 0x74, 0x8B), True),
}

CALLOUT_STYLE = {
    "callout-best": ("F0FDF4", "86EFAC", RGBColor(0x16, 0x65, 0x34)),
    "callout-warn": ("FFFBEB", "FCD34D", RGBColor(0x92, 0x40, 0x0E)),
    "callout-danger": ("FEF2F2", "FCA5A5", RGBColor(0x99, 0x1B, 0x1B)),
    "callout-tip": ("F0F9FF", "7DD3FC", RGBColor(0x03, 0x69, 0xA1)),
}


def _clean_text(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()


def _set_cell_shading(cell, fill_hex: str):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def _set_cell_borders(cell, color_hex: str, sz: str = "6"):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color_hex}"/>'
        f"</w:tcBorders>"
    )
    tcPr.append(borders)


def _set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f"</w:tcMar>"
    )
    tcPr.append(tcMar)


def _add_page_number_field(run):
    fld1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instr = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fld2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fld3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fld1)
    run._r.append(instr)
    run._r.append(fld2)
    run._r.append(fld3)


def _add_p_bottom_border(p, color_hex: str = "CBD5E1", sz: str = "8"):
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="3" w:color="{color_hex}"/>'
        f"</w:pBdr>"
    )
    pPr.append(pBdr)


def _append_inline_runs(p, node, bold=False, italic=False, code=False, forbid_bold=False, base_color=None):
    def emit_text(txt: str):
        if not txt:
            return
        r = p.add_run(txt)
        is_b = False if forbid_bold else bold
        r.bold = is_b
        r.italic = italic
        if code:
            r.font.name = "Consolas"
            r.font.size = Pt(8.5)
            r.font.color.rgb = RGBColor(0x0F, 0x4C, 0x6C)
        elif base_color:
            r.font.color.rgb = base_color

    if node.text:
        t = re.sub(r"\s+", " ", node.text)
        emit_text(t)
    for child in node:
        tag = (child.tag or "").lower() if isinstance(child.tag, str) else ""
        nb, ni, nc = bold, italic, code
        if tag in ("b", "strong") and not forbid_bold:
            nb = True
        elif tag in ("i", "em"):
            ni = True
        elif tag == "code":
            nc = True
        _append_inline_runs(p, child, nb, ni, nc, forbid_bold, base_color)
        if child.tail:
            emit_text(re.sub(r"\s+", " ", child.tail))


def _emit_code_runs(p, node, cur_color=RGBColor(0x11, 0x18, 0x27), cur_italic=False):
    if node.text:
        r = p.add_run(node.text)
        r.font.name = "Consolas"
        r.font.size = Pt(7.8)
        r.italic = cur_italic
        r.font.color.rgb = cur_color
    for child in node:
        cls_list = (child.get("class") or "").split()
        col, it = cur_color, cur_italic
        for c in cls_list:
            if c in SYN_COLORS:
                col, it = SYN_COLORS[c]
                break
        _emit_code_runs(p, child, col, it)
        if child.tail:
            r = p.add_run(child.tail)
            r.font.name = "Consolas"
            r.font.size = Pt(7.8)
            r.italic = cur_italic
            r.font.color.rgb = cur_color


def _resolve_img_path(src: str) -> str | None:
    if not src:
        return None
    clean = src.replace("file://", "")
    cand = os.path.normpath(os.path.join(ROOT, "src", clean))
    if os.path.exists(cand):
        return cand
    cand2 = os.path.normpath(os.path.join(ROOT, clean.lstrip("./")))
    return cand2 if os.path.exists(cand2) else None


def _fit_picture(img_path: str, max_w_mm: float = 114.0, max_h_mm: float = 74.0):
    with Image.open(img_path) as im:
        w, h = im.size
    ratio = h / max(w, 1)
    target_w = max_w_mm
    target_h = target_w * ratio
    if target_h > max_h_mm:
        target_h = max_h_mm
        target_w = target_h / max(ratio, 0.01)
    return Mm(target_w), Mm(target_h)


def _walk_nodes(doc: Document, container):
    for el in container:
        if not isinstance(el.tag, str):
            continue
        tag = el.tag.lower()
        cls_list = (el.get("class") or "").split()
        el_id = el.get("id") or ""

        if "cover-page" in cls_list:
            continue

        if "title-page" in cls_list:
            p_t = doc.add_paragraph()
            p_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_t.paragraph_format.space_before = Pt(28)
            p_t.paragraph_format.space_after = Pt(6)
            bt = el.xpath('.//*[contains(@class,"book-title")]')
            bs = el.xpath('.//*[contains(@class,"book-subtitle")]')
            ed = el.xpath('.//*[contains(@class,"edition-block")]')
            cr = el.xpath('.//*[contains(@class,"credits-block")]')
            if bt:
                r = p_t.add_run(_clean_text(bt[0].text_content()))
                r.bold = True
                r.font.size = Pt(15)
                r.font.color.rgb = RGBColor(0x0F, 0x3A, 0x60)
            if bs:
                p_s = doc.add_paragraph()
                p_s.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r = p_s.add_run(_clean_text(bs[0].text_content()))
                r.italic = True
                r.font.size = Pt(10.5)
            if ed:
                p_e = doc.add_paragraph()
                p_e.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_e.paragraph_format.space_before = Pt(36)
                r = p_e.add_run(_clean_text(ed[0].text_content()))
                r.bold = True
                r.font.size = Pt(10)
            if cr:
                p_c = doc.add_paragraph()
                p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_c.paragraph_format.space_before = Pt(36)
                _append_inline_runs(p_c, cr[0])
            doc.add_page_break()
            continue

        if tag == "section" and "chapter" in cls_list:
            _walk_nodes(doc, el)
            continue

        if "page-break" in cls_list:
            doc.add_page_break()
            _walk_nodes(doc, el)
            continue

        if "chapter-opener" in cls_list:
            badge_el = el.xpath('.//*[contains(@class,"bab-badge-text")]')
            title_el = el.xpath('.//*[contains(@class,"chapter-title")]')
            bab_txt = _clean_text(badge_el[0].text_content()) if badge_el else ""
            title_txt = _clean_text(title_el[0].text_content()) if title_el else ""
            h = doc.add_heading(level=1)
            h.paragraph_format.page_break_before = True
            h.paragraph_format.space_before = Pt(0)
            h.paragraph_format.space_after = Pt(8)
            h.paragraph_format.keep_with_next = True
            r = h.add_run(f"{bab_txt}  {title_txt}".strip())
            r.bold = True
            r.font.name = "Liberation Serif"
            r.font.size = Pt(15.5)
            r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
            _add_p_bottom_border(h, "0F4C6C", "10")
            continue

        if "toc-list" in cls_list:
            for row in el.xpath('.//*[contains(@class,"toc-row")]'):
                t_el = row.xpath('.//*[contains(@class,"toc-title")]')
                pg_el = row.xpath('.//*[contains(@class,"toc-pg")]')
                title_txt = _clean_text(t_el[0].text_content()) if t_el else ""
                pg_txt = _clean_text(pg_el[0].text_content()) if pg_el else ""
                is_ch = "toc-ch" in (row.get("class") or "").split()
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(3 if is_ch else 0)
                p.paragraph_format.space_after = Pt(1.5)
                if not is_ch:
                    p.paragraph_format.left_indent = Mm(4.5)
                r1 = p.add_run(f"{title_txt}  ")
                r1.bold = is_ch
                r1.font.size = Pt(8.8 if is_ch else 8.4)
                r2 = p.add_run(f".... {pg_txt}")
                r2.bold = is_ch
                r2.font.size = Pt(8.4)
                r2.font.color.rgb = RGBColor(0x0F, 0x4C, 0x6C)
            continue

        if tag == "h1" and "section-heading-center" in cls_list:
            p = doc.add_heading(level=1)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(8)
            r = p.add_run(_clean_text(el.text_content()))
            r.bold = True
            r.font.name = "Liberation Sans"
            r.font.size = Pt(14)
            r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
            continue

        if tag == "h2":
            h = doc.add_heading(level=2)
            h.paragraph_format.space_before = Pt(8)
            h.paragraph_format.space_after = Pt(3.5)
            h.paragraph_format.keep_with_next = True
            r = h.add_run(_clean_text(el.text_content()))
            r.bold = True
            r.font.name = "Liberation Serif"
            r.font.size = Pt(11.4)
            r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
            continue

        if tag == "h3":
            h = doc.add_heading(level=3)
            h.paragraph_format.space_before = Pt(7)
            h.paragraph_format.space_after = Pt(2.5)
            h.paragraph_format.keep_with_next = True
            is_sum = ("summary-heading" in cls_list or "exercise-heading" in cls_list)
            r = h.add_run(_clean_text(el.text_content()))
            r.bold = True
            r.font.name = "Liberation Serif" if is_sum else "Liberation Sans"
            r.font.size = Pt(11 if is_sum else 9.8)
            r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A) if is_sum else RGBColor(0x0F, 0x4C, 0x6C)
            continue

        if tag == "p":
            is_def = "def-alinea" in cls_list
            p = doc.add_paragraph()
            align_style = (el.get("style") or "").lower()
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if "right" in align_style else WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_after = Pt(4.5)
            p.paragraph_format.line_spacing = 1.32
            _append_inline_runs(p, el, forbid_bold=is_def)
            continue

        if tag in ("ul", "ol"):
            is_ol = tag == "ol"
            for idx, li in enumerate(el.xpath("./li"), 1):
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.left_indent = Mm(6)
                p.paragraph_format.first_line_indent = Mm(-4)
                p.paragraph_format.space_after = Pt(2.5)
                p.paragraph_format.line_spacing = 1.28
                prefix = f"{idx}. " if is_ol else "• "
                r_pre = p.add_run(prefix)
                r_pre.bold = True
                _append_inline_runs(p, li)
            continue

        if "callout" in cls_list:
            bg_hex, bdr_hex, title_col = CALLOUT_STYLE["callout-tip"]
            for c in cls_list:
                if c in CALLOUT_STYLE:
                    bg_hex, bdr_hex, title_col = CALLOUT_STYLE[c]
                    break
            tbl = doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            cell = tbl.cell(0, 0)
            cell.width = Mm(118)
            _set_cell_shading(cell, bg_hex)
            _set_cell_borders(cell, bdr_hex, sz="6")
            _set_cell_margins(cell, top=90, bottom=90, left=140, right=140)
            ct = el.xpath('.//*[contains(@class,"callout-title")]')
            p0 = cell.paragraphs[0]
            p0.paragraph_format.space_after = Pt(2)
            if ct:
                r = p0.add_run(_clean_text(ct[0].text_content()))
                r.bold = True
                r.font.size = Pt(8.9)
                r.font.color.rgb = title_col
            for c_el in el.xpath("./p|./ul|./ol"):
                ctag = c_el.tag.lower()
                if ctag == "p":
                    p1 = cell.add_paragraph()
                    p1.paragraph_format.space_after = Pt(1.5)
                    p1.paragraph_format.line_spacing = 1.28
                    _append_inline_runs(p1, c_el)
                else:
                    for li_i, li in enumerate(c_el.xpath("./li"), 1):
                        p1 = cell.add_paragraph()
                        p1.paragraph_format.left_indent = Mm(4)
                        p1.paragraph_format.first_line_indent = Mm(-3)
                        p1.paragraph_format.space_after = Pt(1.5)
                        p1.paragraph_format.line_spacing = 1.25
                        rp = p1.add_run(f"{li_i}. " if ctag == "ol" else "• ")
                        rp.bold = True
                        _append_inline_runs(p1, li)
            sp = doc.add_paragraph()
            sp.paragraph_format.space_before = Pt(0)
            sp.paragraph_format.space_after = Pt(3)
            continue

        if "code-wrap" in cls_list:
            cap = el.xpath('.//*[contains(@class,"code-caption")]')
            if cap:
                pc = doc.add_paragraph()
                pc.paragraph_format.space_before = Pt(4)
                pc.paragraph_format.space_after = Pt(2)
                pc.paragraph_format.keep_with_next = True
                rc = pc.add_run(_clean_text(cap[0].text_content()))
                rc.bold = True
                rc.font.size = Pt(8.5)
                rc.font.color.rgb = RGBColor(0x0F, 0x4C, 0x6C)
            pre_code = el.xpath('.//pre[contains(@class,"code-block")]')
            pre_term = el.xpath('.//pre[contains(@class,"term-block")]')
            if pre_code:
                # Cardless, borderless colored code block
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Mm(3)
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.line_spacing = 1.18
                _emit_code_runs(p, pre_code[0])
            elif pre_term:
                tbl = doc.add_table(rows=1, cols=1)
                cell = tbl.cell(0, 0)
                cell.width = Mm(118)
                _set_cell_shading(cell, "0F172A")
                _set_cell_borders(cell, "334155", sz="4")
                _set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
                pt = cell.paragraphs[0]
                pt.paragraph_format.space_after = Pt(0)
                pt.paragraph_format.line_spacing = 1.18
                rt = pt.add_run(pre_term[0].text_content().strip())
                rt.font.name = "Consolas"
                rt.font.size = Pt(7.8)
                rt.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
            note = el.xpath('.//*[contains(@class,"output-note")]')
            if note:
                pn = doc.add_paragraph()
                pn.paragraph_format.left_indent = Mm(3)
                pn.paragraph_format.space_after = Pt(4)
                _append_inline_runs(pn, note[0], italic=True, base_color=RGBColor(0x33, 0x41, 0x55))
            continue

        if tag == "table" and "book-table" in cls_list:
            rows_el = el.xpath(".//tr")
            if not rows_el:
                continue
            ncols = len(rows_el[0].xpath("./th|./td"))
            tbl = doc.add_table(rows=len(rows_el), cols=max(ncols, 1))
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            for r_i, tr in enumerate(rows_el):
                cells = tr.xpath("./th|./td")
                is_hdr = bool(tr.xpath("./th"))
                for c_i, td in enumerate(cells):
                    if c_i >= ncols:
                        break
                    wcell = tbl.cell(r_i, c_i)
                    _set_cell_borders(wcell, "CBD5E1", sz="4")
                    _set_cell_margins(wcell, top=60, bottom=60, left=90, right=90)
                    if is_hdr:
                        _set_cell_shading(wcell, "0F4C6C")
                    elif r_i % 2 == 1:
                        _set_cell_shading(wcell, "F8FAFC")
                    p = wcell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.2
                    _append_inline_runs(
                        p,
                        td,
                        bold=is_hdr,
                        base_color=RGBColor(0xFF, 0xFF, 0xFF) if is_hdr else RGBColor(0x11, 0x18, 0x27),
                    )
            sp = doc.add_paragraph()
            sp.paragraph_format.space_after = Pt(3)
            continue

        if "figure-block" in cls_list:
            img_el = el.xpath(".//img")
            diag_el = el.xpath('.//*[contains(@class,"diagram-card")]')
            cap_el = el.xpath('.//*[contains(@class,"figure-caption")]')
            if img_el:
                img_path = _resolve_img_path(img_el[0].get("src") or "")
                if img_path:
                    is_ss = "ss-img" in (img_el[0].get("class") or "").split()
                    mw = 80.0 if is_ss else 112.0
                    mh = 76.0 if is_ss else 70.0
                    pw, ph = _fit_picture(img_path, max_w_mm=mw, max_h_mm=mh)
                    pi = doc.add_paragraph()
                    pi.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    pi.paragraph_format.space_before = Pt(4)
                    pi.paragraph_format.space_after = Pt(2)
                    pi.paragraph_format.keep_with_next = True
                    pi.add_run().add_picture(img_path, width=pw, height=ph)
            elif diag_el:
                hdr = diag_el[0].xpath('.//*[contains(@class,"diagram-hdr")]')
                boxes = diag_el[0].xpath('.//*[contains(@class,"diag-box")]')
                tbl = doc.add_table(rows=2 if hdr else 1, cols=max(len(boxes), 1))
                tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
                if hdr:
                    hcell = tbl.cell(0, 0)
                    for c_i in range(1, max(len(boxes), 1)):
                        hcell.merge(tbl.cell(0, c_i))
                    _set_cell_shading(hcell, "F1F5F9")
                    _set_cell_borders(hcell, "CBD5E1", sz="6")
                    _set_cell_margins(hcell, top=60, bottom=60, left=100, right=100)
                    phdr = hcell.paragraphs[0]
                    phdr.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    phdr.paragraph_format.space_after = Pt(0)
                    rh = phdr.add_run(_clean_text(hdr[0].text_content()))
                    rh.bold = True
                    rh.font.size = Pt(8.5)
                    rh.font.color.rgb = RGBColor(0x0F, 0x4C, 0x6C)
                row_idx = 1 if hdr else 0
                for idx, bx in enumerate(boxes):
                    bc = tbl.cell(row_idx, idx)
                    _set_cell_shading(bc, "F8FAFC")
                    _set_cell_borders(bc, "93C5FD", sz="6")
                    _set_cell_margins(bc, top=70, bottom=70, left=80, right=80)
                    pb = bc.paragraphs[0]
                    pb.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    pb.paragraph_format.space_after = Pt(0)
                    _append_inline_runs(pb, bx)
            if cap_el:
                pc = doc.add_paragraph()
                pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pc.paragraph_format.space_before = Pt(1.5)
                pc.paragraph_format.space_after = Pt(5)
                _append_inline_runs(pc, cap_el[0], italic=True, base_color=RGBColor(0x33, 0x41, 0x55))
            continue

        if "glossary-group" in cls_list:
            _walk_nodes(doc, el)
            continue

        if "glossary-letter" in cls_list:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(_clean_text(el.text_content()))
            r.bold = True
            r.font.name = "Liberation Sans"
            r.font.size = Pt(17)
            r.font.color.rgb = RGBColor(0x0F, 0x3A, 0x60)
            _add_p_bottom_border(p, "CBD5E1", "8")
            continue

        if "glossary-entry" in cls_list:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.left_indent = Mm(2)
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.line_spacing = 1.28
            _append_inline_runs(p, el)
            continue

        if "index-topics" in cls_list:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.32
            _append_inline_runs(p, el)
            continue

        # Fallback wrapper div (e.g., break-inside container around latihan_bab)
        _walk_nodes(doc, el)


def export_docx(html_file: str, out_docx: str, footer_title: str):
    with open(html_file, "r", encoding="utf-8") as f:
        doc_html = f.read()

    tree = lhtml.fromstring(doc_html)
    body = tree.find("body")

    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = "Liberation Serif"
    normal.font.size = Pt(9.6)
    normal.font.color.rgb = RGBColor(0x11, 0x18, 0x27)

    # Section 1: Cover page full bleed
    sec1 = doc.sections[0]
    sec1.page_width = Mm(148)
    sec1.page_height = Mm(210)
    sec1.top_margin = Mm(0)
    sec1.bottom_margin = Mm(0)
    sec1.left_margin = Mm(0)
    sec1.right_margin = Mm(0)

    cover_imgs = body.xpath('.//*[contains(@class,"cover-page")]//img')
    if cover_imgs:
        cpath = _resolve_img_path(cover_imgs[0].get("src") or "")
        if cpath:
            pc = doc.add_paragraph()
            pc.paragraph_format.space_before = Pt(0)
            pc.paragraph_format.space_after = Pt(0)
            pc.add_run().add_picture(cpath, width=Mm(147.8), height=Mm(209.5))

    # Section 2: Book body A5 with footer
    sec2 = doc.add_section()
    sec2.page_width = Mm(148)
    sec2.page_height = Mm(210)
    sec2.top_margin = Mm(13)
    sec2.bottom_margin = Mm(16)
    sec2.left_margin = Mm(14)
    sec2.right_margin = Mm(14)
    sec2.footer.is_linked_to_previous = False
    fp = sec2.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_f1 = fp.add_run(f"{footer_title}   |   ")
    r_f1.font.size = Pt(8)
    r_f1.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    r_f2 = fp.add_run()
    r_f2.font.size = Pt(8)
    r_f2.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    _add_page_number_field(r_f2)

    _walk_nodes(doc, body)

    os.makedirs(os.path.dirname(out_docx), exist_ok=True)
    doc.save(out_docx)
    print(f"Word DOCX exported: {out_docx} ({os.path.getsize(out_docx) // 1024} KB)")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--html", default=os.path.join(ROOT, "src", "book.html"))
    parser.add_argument("--out", default=os.path.join(ROOT, "result", "BUKU AJAR CSS PERMATA.docx"))
    parser.add_argument("--footer", default="CSS FUNDAMENTAL UNTUK PEMULA")
    args = parser.parse_args()
    export_docx(args.html, args.out, args.footer)


if __name__ == "__main__":
    main()
