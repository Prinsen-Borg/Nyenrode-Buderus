# Round 4: English. Builds exports/buderus-point-of-view-google.docx: a native Word file (real headings, paragraphs and tables, no text in images)
# from the same HTML as the PoV PDF, for upload to Google Drive with conversion to a Google Doc.
# Diagrams become tables. Run after build_pov.py: python3 exports/src/build_google_docx.py
import os
import re
import sys

from bs4 import BeautifulSoup, NavigableString, Tag
from docx import Document
from docx.enum.section import WD_ORIENT  # noqa: F401
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import EXPORTS, MODEL, m  # noqa: E402

FONT = "IBM Plex Sans"
BLUE = RGBColor(0x0F, 0x62, 0xFE)
GRAY = RGBColor(0x52, 0x52, 0x52)
FLAG = RGBColor(0x8E, 0x6A, 0x00)
TAGCOL = {"c": RGBColor(0x00, 0x2D, 0x9C), "g": RGBColor(0x52, 0x52, 0x52), "": FLAG}

html = open(os.path.join(EXPORTS, "buderus-point-of-view.html"), encoding="utf-8").read()
soup = BeautifulSoup(html, "html.parser")

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Mm(210), Mm(297)
sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = Mm(18), Mm(17), Mm(19), Mm(19)

st = doc.styles["Normal"]
st.font.name = FONT
st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
st.paragraph_format.space_after = Pt(5)
st.paragraph_format.line_spacing = 1.12
for name, size, col in [("Title", 20, RGBColor(0x16, 0x16, 0x16)), ("Heading 1", 13, RGBColor(0x16, 0x16, 0x16)),
                        ("Heading 2", 10.5, RGBColor(0x16, 0x16, 0x16))]:
    s = doc.styles[name]
    s.font.name, s.font.size, s.font.color.rgb = FONT, Pt(size), col
    s.font.bold = name != "Title"
    s.paragraph_format.keep_with_next = True
    s.paragraph_format.space_before = Pt(10 if name == "Heading 1" else 6)
    s.paragraph_format.space_after = Pt(4)
    rpr = s.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), FONT)

# page number field in the footer
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = fp.add_run()
for t, v in (("begin", None), (None, "PAGE"), ("end", None)):
    if t:
        e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t); r._r.append(e)
    else:
        e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = v; r._r.append(e)
r.font.size = Pt(8)


def shade(cell, hex_):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hex_)
    tcPr.append(sh)


def no_split(row):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:cantSplit"); trPr.append(e)


def clean(s):
    return re.sub(r"\s+", " ", s)


def inline(p, node, bold=False, italic=False, size=None, color=None):
    """Add the inline content of node to paragraph p."""
    for ch in node.children if isinstance(node, Tag) else [node]:
        if isinstance(ch, NavigableString):
            t = clean(str(ch))
            if not t:
                continue
            run = p.add_run(t)
            run.bold, run.italic = bold or None, italic or None
            if size:
                run.font.size = Pt(size)
            if color is not None:
                run.font.color.rgb = color
        elif ch.name in ("b", "strong"):
            inline(p, ch, True, italic, size, color)
        elif ch.name in ("i", "em"):
            inline(p, ch, bold, True, size, color)
        elif ch.name == "br":
            p.add_run().add_break()
        elif ch.name == "span" and "tg" in (ch.get("class") or []):
            cls = [c for c in ch["class"] if c != "tg"]
            run = p.add_run(f" [{ch.get_text(strip=True)}]")
            run.font.size = Pt(7.5)
            run.font.color.rgb = TAGCOL[cls[0] if cls else ""]
            run.bold = False
        elif ch.name == "span" and "cite" in (ch.get("class") or []):
            inline(p, ch, bold, italic, size, GRAY)
        else:
            inline(p, ch, bold, italic, size, color)


def cell_fill(cell, node, size=8.5, bold=False):
    cell.paragraphs[0].text = ""
    first = True
    blocks = node.find_all(["li", "p"], recursive=True) if node.find(["ul", "p"]) else None
    if blocks:
        # leading text before the list
        lead = [c for c in node.children if not (isinstance(c, Tag) and c.name in ("ul", "ol", "p"))]
        if any(clean(c.get_text() if isinstance(c, Tag) else str(c)).strip() for c in lead):
            p = cell.paragraphs[0]; first = False
            for c in lead:
                inline(p, c, bold=bold, size=size)
        for li in blocks:
            p = cell.paragraphs[0] if first else cell.add_paragraph()
            first = False
            if li.name == "li":
                p.add_run("• ").font.size = Pt(size)
            inline(p, li, bold=bold, size=size)
    else:
        inline(cell.paragraphs[0], node, bold=bold, size=size)
    for p in cell.paragraphs:
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = 1.1
        for r_ in p.runs:
            if r_.font.size is None:
                r_.font.size = Pt(size)


def html_table(tbl, size=8.5):
    rows = tbl.find_all("tr", recursive=False) or tbl.find_all("tr")
    ncol = max(sum(int(c.get("colspan", 1)) for c in r.find_all(["td", "th"], recursive=False)) for r in rows)
    t = doc.add_table(rows=0, cols=ncol)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_ in rows:
        cells = r_.find_all(["td", "th"], recursive=False)
        row = t.add_row()
        no_split(row)
        ci = 0
        for c in cells:
            span = int(c.get("colspan", 1))
            cell = row.cells[ci]
            if span > 1:
                cell = cell.merge(row.cells[ci + span - 1])
            hdr = c.name == "th"
            cell_fill(cell, c, size=size, bold=hdr or "tot" in (r_.get("class") or []) or "key" in (r_.get("class") or []))
            if hdr:
                shade(cell, "E8E8E8")
            stl = c.get("style", "")
            mm = re.search(r"background:(#[0-9a-fA-F]{6})", stl)
            if mm:
                shade(cell, mm.group(1)[1:])
            if "n" in (c.get("class") or []):
                for p in cell.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            ci += span
    # column widths by content length (text width 172 mm)
    lens = [0.0] * ncol
    for r_ in rows:
        cells = r_.find_all(["td", "th"], recursive=False)
        if len(cells) == ncol:
            for j, c in enumerate(cells):
                lens[j] = max(lens[j], min(len(clean(c.get_text())), 120))
    tot = sum(max(x, 6) ** 0.75 for x in lens)
    widths = [172 * max(x, 6) ** 0.75 / tot for x in lens]
    t.autofit = False
    for row in t.rows:
        for j, w in enumerate(widths):
            if j < len(row.cells):
                row.cells[j].width = Mm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def box(node, fill, size=9.5):
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    c = t.rows[0].cells[0]
    shade(c, fill)
    c.paragraphs[0].text = ""
    inline(c.paragraphs[0], node, size=size)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def caption(text):
    p = doc.add_paragraph()
    run = p.add_run(clean(text)); run.font.size = Pt(8); run.font.color.rgb = GRAY; run.italic = True


def rows_table(rows, widths=None, size=8.5, header=True, fills=None):
    t = doc.add_table(rows=0, cols=len(rows[0]))
    t.style = "Table Grid"
    for i, r_ in enumerate(rows):
        row = t.add_row(); no_split(row)
        for j, v in enumerate(r_):
            c = row.cells[j]
            c.paragraphs[0].text = ""
            run = c.paragraphs[0].add_run(v)
            run.font.size = Pt(size)
            run.bold = (header and i == 0) or None
            if header and i == 0:
                shade(c, "E8E8E8")
            if fills and (i, j) in fills:
                shade(c, fills[(i, j)])
            c.paragraphs[0].paragraph_format.space_after = Pt(1)
    if widths:
        for row in t.rows:
            for j, w in enumerate(widths):
                row.cells[j].width = Mm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def figure(fig):
    cap = fig.find("figcaption")
    dg = fig.find(class_="dg")
    if fig.find("svg"):
        B = MODEL["base"]
        rows = [["€m"] + [str(y) for y in MODEL["years"]], ["Net cash flow"] + [m(x) for x in B["net"]], ["Cumulative"] + [m(x) for x in B["cum"]]]
        rows_table(rows)
    elif dg is not None and "arch" in dg["class"]:
        kids = [k for k in dg.find_all("div", recursive=False)]
        rows = [["Level", "Layer", "Owner"]]
        for i in range(0, len(kids), 3):
            lv, ly, own = kids[i:i + 3]
            rows.append([clean(lv.get_text(" ")).strip(), clean(ly.get_text(" · ")).strip(), clean(own.get_text(" ")).strip()])
        rows_table(rows, widths=[22, 118, 32])
    elif dg is not None and "rm" in dg["class"]:
        # round 3: program structure table + rollout plan per quarter (from common.py, same data as the figure)
        from common import ROADMAP_YEARS, ROADMAP_CELLS, roadmap_funding, GANTT, GANTT_MILESTONES, SAFE_LINE
        rows = [["Workstream"] + [f"{y} · {t}" for y, t in ROADMAP_YEARS]]
        for n_, t, cells in ROADMAP_CELLS:
            rows.append([f"{n_} {t}"] + [f"{a}: {b}" for a, b in cells])
        rows.append(["Rollout and funding"] + [f"{a}: {b}" for a, b in roadmap_funding()])
        rows_table(rows, widths=[28, 48, 48, 48], size=8)
        qn = lambda k: f"Q{k % 4 + 1}"
        g = [["Rollout plan", "2027", "2028", "2029"]]
        for label, bars in GANTT:
            per = ["", "", ""]
            for st, sp, txt, _ in bars:
                yr = st // 4
                rng = qn(st) if sp == 1 else f"{qn(st)}–{qn(st + sp - 1)}"
                per[yr] = (per[yr] + "; " if per[yr] else "") + f"{rng}: {txt}"
            g.append([label] + per)
        rows_table(g, widths=[28, 48, 48, 48], size=8)
        p = doc.add_paragraph(); r_ = p.add_run(f"{GANTT_MILESTONES}. {SAFE_LINE[0]}. {SAFE_LINE[1]}."); r_.font.size = Pt(8)
    elif dg is not None and "gate" in dg["class"]:
        cols = dg.find_all(class_="col")
        rows = [["Criteria", "Advice and decision", "Own stop mandate"]]
        cells = []
        for c in cols:
            parts = []
            for bx in c.find_all(class_="bx"):
                parts.append(clean(bx.get_text(": ", strip=True)))
            out = c.find(class_="out")
            if out:
                parts.append("Outcome: " + " · ".join(d.get_text(strip=True) for d in out.find_all("div")))
            cells.append("\n".join(parts))
        rows.append(cells)
        rows_table(rows, widths=[60, 60, 52])
    if cap:
        caption(cap.get_text(" "))


def canvas(div):
    cells = {clean(d.find("b").get_text()): clean(d.get_text(" ")).replace(clean(d.find("b").get_text()), "", 1).strip() for d in div.find_all("div", recursive=False)}
    k = list(cells)
    rows = [["Key partners", "Key activities", "Value proposition", "Relationships", "Customer segments"],
            [cells["Key partners"], cells["Key activities"] + "\n\nKey resources: " + cells["Key resources"], cells["Value proposition"],
             cells["Relationships"] + "\n\nChannels: " + cells["Channels"], cells["Customer segments"]],
            ["Cost structure: " + cells["Cost structure"], "", "Revenue streams (value): " + cells["Revenue streams (value)"], "", ""]]
    del k
    rows_table(rows, size=7.5)


def bam(div):
    qs = div.find_all(class_="q")
    rows = [["", "Stable", "Responsive"],
            ["Specific", clean(qs[0].get_text(": ", strip=True)), clean(qs[1].get_text(": ", strip=True))],
            ["Generic", clean(qs[2].get_text(": ", strip=True)), clean(qs[3].get_text(": ", strip=True))]]
    rows_table(rows, widths=[22, 75, 75])


def walk(container):
    for el in container.children:
        if not isinstance(el, Tag):
            continue
        cls = el.get("class") or []
        if el.name == "section" and "cover" in cls:
            band = el.find(class_="band")
            p = doc.add_paragraph(); r_ = p.add_run(clean(band.find(class_="k").get_text()).upper()); r_.font.size = Pt(9); r_.font.color.rgb = BLUE
            doc.add_paragraph(clean(band.find("h1").get_text()), style="Title")
            p = doc.add_paragraph(); r_ = p.add_run(clean(band.find("p").get_text())); r_.font.size = Pt(13)
            cells = el.find(class_="grid").find_all("div", recursive=False)
            for i in range(0, len(cells), 2):
                p = doc.add_paragraph()
                r_ = p.add_run(clean(cells[i].get_text()).upper() + "   "); r_.font.size = Pt(8.5); r_.font.color.rgb = GRAY
                p.add_run(clean(cells[i + 1].get_text())).font.size = Pt(10.5)
            p = doc.add_paragraph(); r_ = p.add_run(clean(el.find(class_="foot").get_text())); r_.font.size = Pt(8); r_.font.color.rgb = GRAY
            p = doc.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE)
        elif el.name == "section":
            p = doc.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE)
            walk(el)
        elif "eyebrow" in cls:
            p = doc.add_paragraph(); r_ = p.add_run(clean(el.get_text()).upper()); r_.font.size = Pt(7.5); r_.font.color.rgb = GRAY
        elif el.name == "h1":
            doc.add_paragraph(clean(el.get_text()), style="Title")
        elif el.name == "h2":
            h = doc.add_paragraph(style="Heading 1")
            no = el.find(class_="no")
            if no:
                rr = h.add_run(no.get_text() + "  "); rr.font.color.rgb = BLUE
                no.extract()
            h.add_run(clean(el.get_text()))
        elif el.name == "h3":
            doc.add_paragraph(clean(el.get_text()), style="Heading 2")
        elif "meta" in cls:
            p = doc.add_paragraph()
            for s in el.find_all("span"):
                r_ = p.add_run(clean(s.get_text()) + "   "); r_.font.size = Pt(8.5); r_.font.color.rgb = GRAY
        elif "thesis" in cls:
            box(el, "EDF5FF", 10)
        elif "flag" in cls:
            box(el, "FCF4D6", 9)
        elif el.name == "p":
            p = doc.add_paragraph()
            small = "font-size:8" in (el.get("style") or "") or "cite" in cls
            inline(p, el, size=8 if small else None)
        elif el.name == "ol":
            for i, li in enumerate(el.find_all("li", recursive=False), 1):
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Mm(6); p.paragraph_format.first_line_indent = Mm(-6)
                rr = p.add_run(f"{i}\t"); rr.bold = True; rr.font.color.rgb = BLUE
                inline(p, li)
        elif el.name == "table":
            html_table(el, size=8 if ("sm" in cls or container.name == "section") else 8.5)
        elif el.name == "figure":
            figure(el)
        elif "canvas" in cls:
            canvas(el)
        elif "bam" in cls:
            bam(el)
        elif "two" in cls:
            walk_two(el)
        elif el.name == "div":
            walk(el)


def walk_two(el):
    for d in el.find_all("div", recursive=False):
        walk(d)


walk(soup.body)
out = os.path.join(EXPORTS, "buderus-point-of-view-google.docx")
doc.save(out)
print("ok", out)
