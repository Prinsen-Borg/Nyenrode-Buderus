# Round 4 (model V7, English): a print edition of the Point of View in a fuller IBM Carbon (g10) style.
# Same text, figures and appendices as build_pov.py; only the layout changes:
# dark Carbon cover with contents, running header and "page n of N" footer, Carbon data tables
# with repeating headers, numbered section heads, and page-break rules so figures, tables and headings do not split.
# Builds exports/buderus-point-of-view-carbon.html and .pdf (A4). Does not touch the files of build_pov.py.
# Run from anywhere: python3 exports/src/build_pov_carbon.py
import os
import re
import sys

SRC = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SRC)

# Reuse every piece of content from build_pov.py: run it up to (not including) its page/render step.
_src = open(os.path.join(SRC, "build_pov.py"), encoding="utf-8").read()
_src = _src[:_src.index("\ndef page(")]
ns = {"__file__": os.path.join(SRC, "build_pov.py"), "__name__": "build_pov_content"}
exec(compile(_src, "build_pov.py", "exec"), ns)

from common import EXPORTS, render_pdf  # noqa: E402

D, B, m, yrs, INV = ns["D"], ns["B"], ns["m"], ns["yrs"], ns["INV"]
body, appendix = ns["body"], ns["appendix"]

# ----------------------------------------------------------------------------- section list for the cover
sections = re.findall(r'<h2><span class="no">(\d+)</span>(.*?)</h2>', body)
appx = re.findall(r'<h2>([A-J]) · (.*?)</h2>', appendix)


def plain(s):
    return re.sub(r"<[^>]+>", "", s)


toc = "".join(f'<li><span>{n.zfill(2)}</span>{plain(t)}</li>' for n, t in sections)
toc_appx = " · ".join(f"{k} {plain(t).split(':')[0]}" for k, t in appx)

# Section numbers as Carbon-style two-digit labels.
body = re.sub(r'<h2><span class="no">(\d+)</span>', lambda mo: f'<h2><span class="no">{mo.group(1).zfill(2)}</span>', body)
appendix = re.sub(r'<h2>([A-J]) · ', r'<h2><span class="no">\1</span>', appendix)

cover = f"""
<section class="cv">
<div class="cv-top">
  <div class="cv-grid"></div>
  <div class="cv-k">Point of View&nbsp;&nbsp;/&nbsp;&nbsp;Case 3&nbsp;&nbsp;/&nbsp;&nbsp;Digital transformation at Buderus</div>
  <h1>One digital foundation,<br>local control</h1>
  <p>How Buderus should organise IT/OT governance so that data analytics, AI and IoT become a structural part of production and maintenance, with grip on safety, continuity and scalability.</p>
  <div class="cv-kpi">
    <div><b>{INV}</b><span>investment in three tranches; only tranche 1 is released now</span></div>
    <div><b>€{m(D['full_runrate'])}m</b><span>benefits a year at full rollout (assumption)</span></div>
    <div><b>{yrs(B['payback'])}</b><span>payback, base case</span></div>
    <div><b>5</b><span>decisions for the Executive Board</span></div>
  </div>
</div>
<div class="cv-bot">
  <div class="cv-meta">
    <div><i>To</i>Bert Smit (CEO) and the Executive Board, with Hubert Zwiers (CFO); for information: Supervisory Board</div>
    <div><i>From</i>Louw Fokker, CIO</div>
    <div><i>Prepared by</i>Group 3 · Advanced IT Program no. 15 · Nyenrode Business University</div>
    <div><i>For decision</i>Executive Board meeting of 16 December 2026</div>
  </div>
  <div class="cv-toc"><i>Contents</i><ol>{toc}</ol><p><b>Appendices</b> {toc_appx}</p></div>
  <div class="cv-foot">Fictional case for teaching purposes. Buderus, the people and all company data are fictional; public figures serve only as a plausibility check and are listed with their source in appendix I. Business case version 7.</div>
</div>
</section>"""

CARBON = """
/* ---- page frame ---- */
@page{size:A4;margin:20mm 18mm 18mm 18mm;
  @top-left{content:"Buderus · Point of View";font:500 7.5pt "IBM Plex Sans",Arial,sans-serif;color:#525252;letter-spacing:.02em;vertical-align:bottom;padding-bottom:3mm}
  @top-right{content:"Group 3 · Executive Board, 16 December 2026";font:400 7.5pt "IBM Plex Sans",Arial,sans-serif;color:#6f6f6f;vertical-align:bottom;padding-bottom:3mm}
  @bottom-left{content:"Fictional case for teaching purposes";font:400 7pt "IBM Plex Sans",Arial,sans-serif;color:#8d8d8d;vertical-align:top;padding-top:3mm}
  @bottom-right{content:counter(page) " / " counter(pages);font:500 7.5pt "IBM Plex Sans",Arial,sans-serif;color:#161616;vertical-align:top;padding-top:3mm}}
@page cover{margin:0;@top-left{content:none}@top-right{content:none}@bottom-left{content:none}@bottom-right{content:none}}
body{font-size:9.5pt;line-height:1.47}

/* ---- cover (Carbon g100 band over g10) ---- */
.cv{page:cover;height:297mm;width:210mm;display:flex;flex-direction:column;break-after:page;overflow:hidden}
.cv-top{background:#161616;color:#f4f4f4;padding:30mm 18mm 14mm;position:relative;flex:0 0 auto}
.cv-grid{position:absolute;inset:0;background-image:linear-gradient(#262626 1px,transparent 1px),linear-gradient(90deg,#262626 1px,transparent 1px);background-size:12mm 12mm;background-position:-1px -1px;opacity:.9}
.cv-top>*{position:relative}
.cv-top::after{content:"";position:absolute;left:18mm;top:22mm;width:18mm;height:2px;background:#0f62fe}
.cv-k{font-size:8pt;letter-spacing:.12em;text-transform:uppercase;color:#78a9ff}
.cv h1{font-weight:300;font-size:40pt;line-height:1.08;color:#fff;margin:9mm 0 6mm;letter-spacing:-.01em}
.cv-top p{font-size:12.5pt;line-height:1.45;color:#c6c6c6;max-width:150mm;margin:0;font-weight:300}
.cv-kpi{display:grid;grid-template-columns:repeat(4,1fr);margin-top:14mm;border-top:1px solid #393939}
.cv-kpi div{padding:4mm 4mm 0 0;border-right:1px solid #393939;margin-right:4mm}
.cv-kpi div:last-child{border-right:0}
.cv-kpi b{display:block;font-weight:300;font-size:22pt;color:#fff;line-height:1.1}
.cv-kpi span{display:block;font-size:7.8pt;color:#a8a8a8;margin-top:1.5mm;line-height:1.35}
.cv-bot{flex:1;background:#fff;padding:11mm 18mm 12mm;display:grid;grid-template-columns:62mm 1fr;grid-template-rows:1fr auto;gap:0 10mm}
.cv-meta div{font-size:9pt;line-height:1.4;padding:2.4mm 0;border-top:1px solid #e0e0e0}
.cv-meta i,.cv-toc i{display:block;font-style:normal;font-size:7pt;letter-spacing:.1em;text-transform:uppercase;color:#6f6f6f;margin-bottom:.8mm}
.cv-toc{border-top:1px solid #e0e0e0;padding-top:2.4mm}
.cv-toc ol{list-style:none;margin:1mm 0 3mm;padding:0}
.cv-toc li{display:grid;grid-template-columns:9mm 1fr;font-size:8.8pt;line-height:1.35;padding:1.6mm 0;border-bottom:1px solid #f4f4f4}
.cv-toc li span{color:#0f62fe;font-weight:500}
.cv-toc p{font-size:7.8pt;color:#525252;line-height:1.45;margin:0}
.cv-foot{grid-column:1/-1;font-size:7.6pt;color:#6f6f6f;border-top:1px solid #e0e0e0;padding-top:2.5mm;align-self:end}

/* ---- type ---- */
.eyebrow{font-size:7.5pt;letter-spacing:.1em;color:#0f62fe;font-weight:500}
h1{font-weight:300;font-size:21pt;line-height:1.18;letter-spacing:-.005em}
h2{font-weight:400;font-size:13.5pt;line-height:1.25;margin:5.5mm 0 2mm;padding-top:2mm;border-top:1px solid #161616;display:grid;grid-template-columns:9mm 1fr;break-after:avoid}
h2 .no{color:#0f62fe;font-weight:500;font-size:9pt;margin:0;padding-top:1.3mm;letter-spacing:.04em}
h3{font-weight:600;font-size:10pt;margin:4.5mm 0 1.2mm;break-after:avoid}
h3+p,h2+p{break-before:avoid}
p{orphans:3;widows:3}
.meta{font-size:8pt;border-top:0;border-bottom:1px solid #e0e0e0;padding:0 0 2mm;margin:2mm 0 5mm}
.thesis{background:#edf5ff;border-left:3px solid #0f62fe;padding:3.2mm 4.5mm;font-size:9.9pt;line-height:1.48}
.flag{background:#fcf4d6;border-left:3px solid #f1c21b;padding:2.5mm 4mm}
.cite{color:#525252}

/* ---- Carbon data table ---- */
table{font-size:8.3pt;margin:1.5mm 0 3mm;border-top:0}
thead{display:table-header-group}
th{background:#e0e0e0;color:#161616;font-weight:600;padding:1.6mm 2.2mm;border-bottom:0}
td{padding:1.1mm 2.2mm;border-bottom:1px solid #e0e0e0}
tbody tr:nth-child(even) td{background:#fafafa}
tr{break-inside:avoid}
tr.tot td{border-top:1px solid #161616;background:#f4f4f4}

/* ---- figures ---- */
figure{break-inside:avoid;margin:3mm 0 3.5mm;padding:2.5mm 0 0;border-top:1px solid #e0e0e0;background:#fff}
figcaption{font-size:7.6pt;color:#525252;margin-top:2mm}
ol.dec li::before{content:counter(d,decimal-leading-zero);font-size:8.5pt;padding-top:.3mm}
ol.dec li{grid-template-columns:8mm 1fr;break-inside:avoid}

/* ---- appendices ---- */
.appx>.eyebrow{margin-top:0}
.appx h2{font-size:12pt}
.appx td{padding:.85mm 2mm} .appx th{padding:1.3mm 2mm}
.bam,.canvas,.flag,.thesis{break-inside:avoid}
.appx h2 .no{font-size:10pt;padding-top:.6mm}
"""

PRINT_JS = """
<script>
// Put the header row of every table in a <thead>, so Chromium repeats it on each page a table runs over.
document.querySelectorAll('table').forEach(t=>{
  const first=t.querySelector('tr'); if(!first||!first.querySelector('th')||t.tHead) return;
  const rows=[...t.rows]; const th=t.createTHead(); th.appendChild(first);
  const tb=t.tBodies[0]||t.createTBody(); rows.slice(1).forEach(r=>{ if(r.parentNode!==tb) tb.appendChild(r); });
});
// Keep a heading with the block that follows it.
const small=e=>e&&(['FIGURE','DIV'].includes(e.tagName)||(e.tagName==='TABLE'&&e.rows.length<=12));
document.querySelectorAll('h2,h3').forEach(h=>{
  const n=h.nextElementSibling; if(!n) return;
  const grp=[h];
  if(small(n)) grp.push(n);
  else if(h.closest('.appx')&&n.tagName==='P'&&small(n.nextElementSibling)) grp.push(n,n.nextElementSibling);
  else return;
  const w=document.createElement('div'); w.style.breakInside='avoid'; h.before(w); w.append(...grp);
});
// Grids do not honour break-inside on their own: give them a block wrapper.
document.querySelectorAll('.bam,.canvas').forEach(g=>{
  if(g.parentElement.style.breakInside==='avoid') return;
  const w=document.createElement('div'); w.style.breakInside='avoid'; g.before(w); w.append(g);
});
// Appendix G opens with a long table: start it on a new page rather than leave one row behind.
document.querySelectorAll('.appx h2').forEach(h=>{ if(h.textContent.startsWith('G')) (h.parentElement.style.breakInside==='avoid'?h.parentElement:h).style.breakBefore='page'; });
</script>"""

html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Buderus Point of View · print edition</title><style>{ns['CSS']}{CARBON}</style></head>
<body>{cover}{body}{appendix}{PRINT_JS}</body></html>"""

out_html = os.path.join(EXPORTS, "buderus-point-of-view-carbon.html")
out_pdf = os.path.join(EXPORTS, "buderus-point-of-view-carbon.pdf")
open(out_html, "w", encoding="utf-8").write(html)
render_pdf(out_html, out_pdf)

import pypdf  # noqa: E402
pages = pypdf.PdfReader(out_pdf).pages
n_body = next(i for i, pg in enumerate(pages) if "APPENDICES · OUTSIDE THE PAGE COUNT" in pg.extract_text().upper()) - 1
print(f"body pages: {n_body}, total pages: {len(pages)}")
