# Round 4 (10 Dec 2026): all exports in English.
# Shared pieces for the PoV and the decks: data, Carbon-style tokens, and the diagrams.
# One set of diagrams, used in both documents. All figures come from sync/model-v7.json and sync/besluiten.json (round 2).
# Round 1 used model-v6.json; the round-1 exports are kept in exports/round-1/.
import json
import os
import subprocess

SRC = os.path.dirname(os.path.abspath(__file__))
EXPORTS = os.path.dirname(SRC)
ROOT = os.path.dirname(EXPORTS)
MODEL = json.load(open(os.path.join(ROOT, "sync", "model-v7.json"), encoding="utf-8"))
BESLUITEN = json.load(open(os.path.join(ROOT, "sync", "besluiten.json"), encoding="utf-8"))["besluiten"]
# Round 4: the exports are in English; the English wording sits next to the Dutch in sync/besluiten.json.
DECISIONS = [dict(title=b["title_en"], text=b["text_en"]) for b in BESLUITEN]


def m(x, d=1):
    # Round 4: English number format (55.3; 1,200)
    s = f"{abs(x):,.{d}f}"
    return ("−" if x < -1e-9 else "") + s


# IBM Carbon (g10 light): gray 100 / 70 / 60 / 20 / 10, blue 60 / 10, yellow 10 for flags.
FONTFACE = """
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-Light.woff2) format("woff2");font-weight:300}
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-Regular.woff2) format("woff2");font-weight:400}
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-Italic.woff2) format("woff2");font-weight:400;font-style:italic}
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-Medium.woff2) format("woff2");font-weight:500}
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-SemiBold.woff2) format("woff2");font-weight:600}
"""
TOKENS = """
:root{--text-primary:#161616;--text-secondary:#525252;--text-helper:#6f6f6f;--border:#e0e0e0;--border-strong:#8d8d8d;
--layer:#f4f4f4;--layer-2:#e8e8e8;--interactive:#0f62fe;--blue-10:#edf5ff;--blue-20:#d0e2ff;--blue-70:#0043ce;--blue-80:#002d9c;
--flag:#8e6a00;--flag-bg:#fcf4d6;--neg:#a2191f;color-scheme:light}
"""

# ----------------------------- diagrams -----------------------------
# Each diagram is plain HTML/CSS, sized with em so it scales with the container's font-size.
DIAGRAM_CSS = """
.dg{font-family:"IBM Plex Sans",Arial,sans-serif;color:var(--text-primary)}
.dg *{box-sizing:border-box}
/* architecture */
.arch{display:grid;grid-template-columns:7.2em 1fr 8.6em;gap:.35em}
.arch .lv{font-size:.78em;color:var(--text-secondary);padding:.5em .3em;border-top:1px solid var(--border)}
.arch .lv b{display:block;color:var(--text-primary);font-weight:600}
.arch .ly{background:var(--layer);padding:.45em .6em;border-left:3px solid var(--border-strong)}
.arch .ly.grp{border-left-color:var(--interactive)} .arch .ly.dmz{background:var(--blue-10);border-left-color:var(--blue-80)}
.arch .ly.plant{border-left-color:#525252} .arch .ly.line{border-left-color:#161616}
.arch .ly .t{font-weight:600;font-size:.92em} .arch .ly .d{font-size:.8em;color:var(--text-secondary);line-height:1.35}
.arch .chips{display:flex;flex-wrap:wrap;gap:.25em;margin-top:.3em}
.arch .chip{font-size:.72em;background:#fff;border:1px solid var(--border);padding:.1em .45em}
.arch .own{font-size:.75em;padding:.5em .4em;color:var(--text-secondary);border-top:1px solid var(--border)}
.arch .own b{color:var(--text-primary);display:block}
/* roadmap */
.rm{display:grid;grid-template-columns:10.5em repeat(3,1fr);gap:.3em}
.rm .yh{background:var(--blue-80);color:#fff;padding:.4em .6em;font-weight:600;display:flex;justify-content:space-between;align-items:baseline}
.rm .yh span{font-size:.72em;letter-spacing:.05em;text-transform:uppercase;font-weight:500;text-align:right}
.rm .yh.y2{background:var(--blue-70)} .rm .yh.y3{background:#161616}
.rm .tr{background:var(--layer);padding:.4em .55em;font-size:.82em;font-weight:600;line-height:1.2}
.rm .tr i{font-style:normal;color:var(--interactive);margin-right:.4em}
.rm .c{border:1px solid var(--border);padding:.35em .55em;background:#fff}
.rm .c b{display:block;font-size:.86em;font-weight:600;line-height:1.25} .rm .c span{font-size:.74em;color:var(--text-secondary)}
.rm .bt{padding:.35em .55em;font-size:.8em;border-top:2px solid var(--interactive);background:var(--blue-10)}
.rm .bt b{display:block} .rm .bt .g{color:var(--blue-80);font-weight:600;font-size:.9em}
.rm .tr.hd{background:var(--blue-80);color:#fff}
.rm .tr.fund{color:var(--interactive)}
.rm .safe,.gt .safe{grid-column:1/-1;background:#161616;color:#fff;padding:.45em .7em;font-size:.8em;display:flex;justify-content:space-between;gap:1em}
.rm .safe b{letter-spacing:.04em}
.gt{margin-top:.5em}
.gt .safe{background:#161616;color:#fff;padding:.45em .7em;font-size:.8em;display:flex;justify-content:space-between;gap:1em;margin-top:.3em}
.gt-h{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:.25em}
.gt-h b{font-size:1em} .gt-h span{font-size:.78em;color:var(--text-secondary)}
.gt-g{display:grid;grid-template-columns:10.5em repeat(12,1fr);gap:1px;background:var(--border);border:1px solid var(--border)}
.gt .gl{background:var(--layer);padding:.25em .55em;font-size:.82em;font-weight:600;display:flex;align-items:center}
.gt .gy{background:var(--blue-80);color:#fff;text-align:center;font-weight:600;font-size:.82em;padding:.15em}
.gt .gy.y2{background:var(--blue-70)} .gt .gy.y3{background:#161616}
.gt .gq{grid-row:2;background:var(--layer-2);text-align:center;font-size:.72em;color:var(--text-secondary);padding:.1em}
.gt .gc{background:#fff}
.gt .gb{z-index:1;margin:.18em .1em;padding:.15em .4em;font-size:.74em;font-weight:600;display:flex;align-items:center;justify-content:center;text-align:center;line-height:1.15}
.gt .gb.f{background:var(--blue-20);color:var(--blue-80)} .gt .gb.b{background:var(--interactive);color:#fff}
.gt .gb.w{background:var(--flag-bg);color:var(--flag)} .gt .gb.l{background:var(--layer-2);color:#161616}
/* as-is versus target */
.ac{display:grid;grid-template-columns:7.4em 1fr 1.2em 1fr;gap:.3em;align-items:stretch}
.ac .ah{font-weight:600;font-size:.9em;padding:.25em .55em}
.ac .ah.asis{background:#525252;color:#fff} .ac .ah.doel{background:var(--blue-80);color:#fff}
.ac .al{font-size:.8em;color:var(--text-secondary);padding:.35em .2em;border-top:1px solid var(--border)} .ac .al b{display:block;color:var(--text-primary)}
.ac .aa{background:var(--layer);border-left:3px solid #8d8d8d;padding:.35em .55em;font-size:.84em;line-height:1.3}
.ac .aa.miss{background:#fff1f1;border-left-color:#a2191f}
.ac .ad{background:#fff;border:1px solid var(--border);border-left:3px solid var(--interactive);padding:.35em .55em;font-size:.84em;line-height:1.3}
.ac .ad.dmz{background:var(--blue-10);border-left-color:var(--blue-80)}
.ac .ar{display:flex;align-items:center;justify-content:center;color:var(--text-helper)}
/* gate flow */
.gate{display:grid;grid-template-columns:1.25fr .2fr 1fr .2fr 1fr;align-items:stretch;gap:.2em}
.gate .col{display:flex;flex-direction:column;gap:.3em}
.gate .bx{background:var(--layer);padding:.4em .55em;font-size:.8em;line-height:1.3;border-left:3px solid var(--border-strong)}
.gate .bx b{display:block;font-size:1.05em}
.gate .bx.adv{border-left-color:var(--interactive)} .gate .bx.dec{background:var(--blue-10);border-left-color:var(--blue-80)}
.gate .bx.veto{background:var(--flag-bg);border-left-color:var(--flag)}
.gate .ar{display:flex;align-items:center;justify-content:center;color:var(--text-helper);font-size:1.3em}
.gate .out{display:grid;grid-template-columns:1fr 1fr;gap:.25em}
.gate .out div{font-size:.75em;background:#fff;border:1px solid var(--border);padding:.25em .4em;text-align:center;font-weight:500}
/* chart */
.cf text{font-family:"IBM Plex Sans",Arial,sans-serif}
"""


def arch_diagram():
    return """
<div class="dg arch">
  <div class="lv"><b>Level 5</b>External</div>
  <div class="ly"><div class="t">OEMs and service partners · cloud services</div><div class="d">Suppliers only through the central jump host, temporary and logged. A supplier's own tunnel closes only after the jump host has been tested with that supplier.</div></div>
  <div class="own"><b>CISO</b>access and contracts</div>
  <div class="lv"><b>Level 4</b>Group</div>
  <div class="ly grp"><div class="t">Group platform for data and AI (cloud)</div>
    <div class="chips"><span class="chip">MQTT ingest</span><span class="chip">lakehouse and time series</span><span class="chip">ISA-95 data model, one OEE definition</span><span class="chip">MLOps: signed models</span><span class="chip">OEE cockpit</span><span class="chip">Maximo link (2027) · ERP · MES template</span><span class="chip">SOC</span><span class="chip">jump host</span></div></div>
  <div class="own"><b>Group IT</b>builds and runs platform and standards</div>
  <div class="lv"><b>Level 3.5</b>OT-DMZ</div>
  <div class="ly dmz"><div class="t">Industrial DMZ per plant: the only bridge between IT and OT</div><div class="d">Firewall pair (access firewall from Q2), broker, historian replica, staging for models and patches (the edge pulls, the cloud pushes nothing). Zones and conduits per IEC 62443. In all ten plants in 2027.</div></div>
  <div class="own"><b>Group standard</b>CISO approves every conduit</div>
  <div class="lv"><b>Level 3</b>Plant</div>
  <div class="ly plant"><div class="t">Local MES instance · edge cluster · local historian</div><div class="d">Keeps running if the connection drops; the edge buffers data. Passive OT monitoring to the SOC; offline backups of PLC and SCADA configurations; a test rig per line class.</div></div>
  <div class="own"><b>Plant</b>runs within the standard</div>
  <div class="lv"><b>Level 0–2</b>Line</div>
  <div class="ly line"><div class="t">PLC, SCADA and safety systems (SIS) stay local and autonomous</div><div class="d">Zones per process step; the 18 Windows XP lines in their own cell in 2027. AI advises; category B: a fixed PLC function, fail-safe.</div></div>
  <div class="own"><b>Plant / OT</b>plant manager's go/no-go</div>
</div>"""


# Program structure as redesigned by the group (deck slide "Program Structure & Roadmap", 8 Dec 2026).
ROADMAP_YEARS = [("2027", "Build and validate"), ("2028", "Scale and standardise"), ("2029", "Optimise and expand")]
ROADMAP_CELLS = [
    ("01", "Business & use cases", [("Pilot use cases", "Predictive maintenance and live OEE in batch 1 from Q3"),
                                    ("Scale proven use cases", "AI quality inspection"),
                                    ("AI energy optimisation", "New use cases based on value")]),
    ("02", "Architecture & data", [("Starter platform and batch 2 preparation", "OEE definition and Maximo link"),
                                   ("Standard platform building blocks", "MES and data integration"),
                                   ("Optimise the platform", "Legacy integration")]),
    ("03", "IT/OT & security", [("Security baseline in all plants", "OT monitoring, XP isolation, OT-DMZ in all plants, incident response and recovery tests"),
                                ("Segmentation per line", "Safe rollout and NIS2 measures"),
                                ("Migrate legacy lines", "Continuous monitoring")]),
    ("04", "Governance & SAFe", [("Steering Group and agile teams", "Risk appetite and the Board's NIS2 accountability"),
                                 ("Steer the rollout", "Gates: value, risk and readiness"),
                                 ("Value-based portfolio decisions", "Continuous improvement")]),
    ("05", "People & change", [("Skills assessment and champions", "Operators co-design; tabletop exercise"),
                               ("Training and knowledge sharing", "Adoption per batch"),
                               ("Skills and ways of working", "Embed the new way of working")]),
]


def roadmap_funding():
    iy = MODEL["invest_year"]
    return [("10 plants in the security programme", f"Batch 1: pilot + 2 plants, 30 lines · tranche €{m(iy[0])}m"),
            ("Next batches: 7 plants, 72 standard lines", f"€{m(iy[1])}m"),
            ("Legacy batch: 18 lines", f"Isolated since 2027, now migrated · €{m(iy[2])}m")]


# Rollout Gantt per quarter (Q1 2027 = 0 ... Q4 2029 = 11): (row, [(start, span, label, style)]). style: f = foundation, b = batch, w = buffer, l = legacy.
GANTT = [
    ("Security baseline", [(0, 2, "Start Jan · OT-DMZ in 3 plants", "f"), (2, 2, "OT-DMZ in 7 plants", "f")]),
    ("Batch 1", [(2, 1, "Live", "b")]),
    ("Next batches", [(4, 1, "Buffer", "w"), (5, 3, "Rollout", "b")]),
    ("Legacy migration", [(8, 1, "Buffer", "w"), (9, 3, "Planned migration", "l")]),
]
GANTT_MILESTONES = "Board decision: 16 Dec 2026 · Gate 1: Dec 2027 · Gate 2: Dec 2028"
SAFE_LINE = ("SAFe cycle: prioritise, plan the programme increment, build, validate, measure, learn and adjust",
             "Outcome per gate: continue, adjust, scale up or stop")


def roadmap_diagram(compact=False, gantt=True):
    h = ['<div class="dg rm">', '<div class="tr hd">Workstream</div>']
    for i, (y, t) in enumerate(ROADMAP_YEARS):
        h.append(f'<div class="yh{" y" + str(i + 1) if i else ""}">{y}<span>{t}</span></div>')
    for n, t, cells in ROADMAP_CELLS:
        h.append(f'<div class="tr"><i>{n}</i>{t}</div>')
        for a, b in cells:
            h.append(f'<div class="c"><b>{a}</b><span>{b}</span></div>')
    h.append('<div class="tr fund">Rollout and funding</div>')
    for a, b in roadmap_funding():
        h.append(f'<div class="bt"><b>{a}</b>{b}</div>')
    h.append('</div>')
    if gantt:
        h.append(gantt_diagram())
    else:
        h.append(f'<div class="dg rm"><div class="safe"><span>{SAFE_LINE[0]}</span><span>{SAFE_LINE[1]}</span></div></div>')
    return "".join(h)


def gantt_diagram():
    q = ['<div class="dg gt">', f'<div class="gt-h"><b>Rollout plan</b><span>{GANTT_MILESTONES}</span></div>',
         '<div class="gt-g">', '<div class="gl hd" style="grid-row:1/3">Rollout phase</div>']
    for i, (y, _) in enumerate(ROADMAP_YEARS):
        q.append(f'<div class="gy y{i + 1}" style="grid-column:{2 + 4 * i}/span 4">{y}</div>')
    for k in range(12):
        q.append(f'<div class="gq" style="grid-column:{2 + k}">Q{k % 4 + 1}</div>')
    for r, (label, bars) in enumerate(GANTT):
        row = r + 3
        q.append(f'<div class="gl" style="grid-row:{row}">{label}</div>')
        for k in range(12):
            q.append(f'<div class="gc" style="grid-row:{row};grid-column:{2 + k}"></div>')
        for start, span, txt, st in bars:
            q.append(f'<div class="gb {st}" style="grid-row:{row};grid-column:{2 + start}/span {span}">{txt}</div>')
    q.append('</div>')
    q.append(f'<div class="safe"><span>{SAFE_LINE[0]}</span><span>{SAFE_LINE[1]}</span></div></div>')
    return "".join(q)


# As-is versus target, per ISA-95 / Purdue level. As-is from working deck v1 slide 3 (group input; system names are a group assumption within the fictional case).
ARCH_COMPARE = [
    ("Level 5 · External", "OEMs come in through their own tunnels (TeamViewer, VPN), not logged",
     "Suppliers only through the central jump host, temporary and logged; tunnels closed after a test"),
    ("Level 4 · Group", "SAP ECC, Teamcenter, a SQL Server 2016 data warehouse, OEE in Excel and Power BI via CSV; no central AI or MLOps",
     "Group data and AI platform: MQTT, lakehouse, ISA-95 data model with one OEE definition, MLOps, OEE cockpit, Maximo link, SOC"),
    ("Level 3.5 · OT-DMZ", "Missing: flat networks, manual CSV/SFTP transfers",
     "An OT-DMZ per plant, the only bridge: firewall pair, broker, staging; the edge pulls, the cloud pushes nothing"),
    ("Level 3 · Plant", "Pilot: Hydra MES + InfluxDB into a stand-alone Azure sandbox; elsewhere Wonderware MES, Maximo, paper and Access",
     "Local MES from a group template, edge and historian; keeps running if the link fails; OT monitoring to the SOC"),
    ("Level 0–2 · Line", "102 standard lines (S7-1500, ControlLogix); 18 legacy lines on Windows XP/7 and S7-300",
     "PLC, SCADA and safety stay local and autonomous; zones per line; XP lines in their own cell in 2027, migrated in 2029"),
]


def arch_compare():
    h = ['<div class="dg ac"><div class="ah"></div><div class="ah asis">Today (as-is)</div><div class="ah"></div><div class="ah doel">Target 2029</div>']
    for lv, a, d in ARCH_COMPARE:
        miss = " miss" if lv.startswith("Level 3.5") else ""
        h.append(f'<div class="al"><b>{lv.split(" · ")[0]}</b>{lv.split(" · ")[1]}</div><div class="aa{miss}">{a}</div><div class="ar">→</div><div class="ad{" dmz" if miss else ""}">{d}</div>')
    h.append('</div>')
    return "".join(h)


def gate_diagram():
    return """
<div class="dg gate">
  <div class="col">
    <div class="bx"><b>Value</b>Finance validates OEE (group definition), accuracy of alerts and work orders; Sales confirms the sellable volume</div>
    <div class="bx"><b>Risk</b>CISO and OT: no OT incident caused by the programme; security baseline done; recovery tested; exceptions with an end date</div>
    <div class="bx"><b>Readiness</b>Plant manager: OT baseline, OT-DMZ, champion, training, maintenance windows</div>
  </div>
  <div class="ar">→</div>
  <div class="col">
    <div class="bx adv"><b>Steering Group advises</b>Operations, Sales, Finance, IT, OT, Security, plants; monthly</div>
    <div class="bx dec"><b>Executive Board decides</b>on the next tranche</div>
    <div class="out"><div>Continue</div><div>Adjust</div><div>Scale up</div><div>Stop</div></div>
  </div>
  <div class="ar">+</div>
  <div class="col">
    <div class="bx veto"><b>Plant manager: go/no-go</b>per plant and per line; no central decision overrides a local stop</div>
    <div class="bx veto"><b>CISO: block</b>if the residual risk exceeds the risk appetite</div>
  </div>
</div>"""


def cashflow_chart(width=520, height=210, fs=11):
    """Single-series bar chart of net cash flow per year (polarity: positive blue, negative gray), direct labels,
    cumulative position shown as a text row under the axis (no second axis)."""
    yrs, net, cum = MODEL["years"], MODEL["base"]["net"], MODEL["base"]["cum"]
    top, bot, left, right = fs + 8, 3 * fs + 22, 8, 8
    lo, hi = min(min(net), 0), max(net)
    ph = height - top - bot
    sy = lambda v: top + (hi - v) / (hi - lo) * ph
    bw = (width - left - right) / len(yrs)
    out = [f'<svg class="cf" viewBox="0 0 {width} {height}" width="100%" role="img" aria-label="Net cash flow per year">']
    y0 = sy(0)
    for i, (y, v) in enumerate(zip(yrs, net)):
        x = left + i * bw + bw * 0.22
        w = bw * 0.56
        y1, y2 = (sy(v), y0) if v >= 0 else (y0, sy(v))
        col = "#0f62fe" if v >= 0 else "#8d8d8d"
        out.append(f'<rect x="{x:.1f}" y="{y1:.1f}" width="{w:.1f}" height="{max(y2-y1,1):.1f}" fill="{col}" rx="2"/>')
        ly = y1 - 4 if v >= 0 else y2 + fs + 1
        out.append(f'<text x="{x+w/2:.1f}" y="{ly:.1f}" font-size="{fs}" text-anchor="middle" fill="#161616" font-weight="600">{m(v)}</text>')
        out.append(f'<text x="{x+w/2:.1f}" y="{height-bot+2*fs+12:.1f}" font-size="{fs}" text-anchor="middle" fill="#525252">{y}</text>')
        out.append(f'<text x="{x+w/2:.1f}" y="{height-bot+3*fs+18:.1f}" font-size="{fs-1}" text-anchor="middle" fill="#525252">cum. {m(cum[i])}</text>')
    out.append(f'<line x1="{left}" x2="{width-right}" y1="{y0:.1f}" y2="{y0:.1f}" stroke="#8d8d8d" stroke-width="1"/>')
    out.append('</svg>')
    return "".join(out)


def render_pdf(html_path, pdf_path, extra=""):
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          "await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);"
          "await p.pdf({path:process.argv[2],preferCSSPageSize:true,printBackground:true});await b.close();})();")
    env = dict(os.environ)
    env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    subprocess.run(["node", "-e", js, html_path, pdf_path], check=True, env=env)


def screenshot_pages(html_path, out_prefix, width, height, selector=".slide"):
    """Screenshot every element matching selector (one PNG per slide), at 2x for people to see."""
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
          "const p=await b.newPage({viewport:{width:+process.argv[3],height:+process.argv[4]},deviceScaleFactor:2});"
          "await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);"
          "const els=await p.$$(process.argv[5]);for(let i=0;i<els.length;i++){await els[i].screenshot({path:process.argv[2]+'-'+String(i+1).padStart(2,'0')+'.png'});}"
          "await b.close();})();")
    env = dict(os.environ)
    env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    subprocess.run(["node", "-e", js, html_path, out_prefix, str(width), str(height), selector], check=True, env=env)




def besluiten_html(cls="dec"):
    return f'<ol class="{cls}">' + "".join(f"<li><span><b>{b['title']}.</b> {b['text']}</span></li>" for b in DECISIONS) + "</ol>"


# ----------------------------- shared tables -----------------------------
# One AI-autonomy table, identical in paper and deck (English rendering of sync/02-governance-risk.md §2.8).
AI_ROWS = [
    ("Predictive maintenance: failure risk per machine", "A · advises", "Maintenance planner confirms or rejects; a confirmed alert becomes a work order in Maximo; the technician carries it out in a planned window", "No: people always do maintenance"),
    ("Live OEE per line", "A · informs", "Shift leader and plant management act on it", "No: no action of its own"),
    ("AI quality inspection: reject a product", "A · advises (2028)", "Operator rejects, repairs or releases", "Yes, in 2029 at the earliest: an automatic reject gate through the PLC, per line at go-live"),
    ("AI energy optimisation: switch standby and peaks", "A · advises (2029)", "Shift leader chooses when to switch", "Yes, only for climate, lighting and standby of non-production equipment; compressed air is production and stays A; per line at go-live"),
    ("Maintenance assistant (language model on manuals and history)", "A · informs", "Technician", "No: never for machine control"),
    ("New use cases (2029 roadmap)", "A · advises by default", "Per use case", "Only via the route below"),
]
AI_RULE = ("<b>Rule.</b> AI advises; a person decides and acts (category A). In category B the AI never writes to the PLC itself: OT/Engineering builds the action "
           "as a fixed PLC function with hard limits, and the AI only gives a release signal through one monitored write connection per line (edge, cell firewall, "
           "a few fixed tags, double-signed models). If the signal fails or a value is out of bounds, the PLC ignores it and runs on the local setting. "
           "Only for reversible actions, never on safety systems (SIS), and after at least three months of evidence in category A. The business owner applies; the "
           "safety officer, the OT change board and the CISO each give binding approval (decision 4); the plant manager then decides per line, when the use case "
           "goes into production on that line. The plant manager or the CISO can always return to A; the PLC function is then switched off.")


def ai_table(cls=""):
    rows = "".join(f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in AI_ROWS)
    return (f'<table class="{cls}"><tr><th>AI action</th><th>Category now</th><th>Who decides and acts</th><th>To B?</th></tr>{rows}</table>')


# Exposure windows for risk 1 (cyber attack via the IT/OT boundary), likelihood / impact at the end of each period.
# Round 3: impact drops to medium by end 2029, once segmentation per line, tested recovery and the XP migration are in place.
EXPOSURE = [
    ("Batch 1 (pilot + 2)", ["high / high", "medium / high", "low / high", "low / high", "low / medium"]),
    ("Next batches (7)", ["high / high", "medium / high", "medium / high", "low / high", "low / medium"]),
    ("18 XP lines", ["high / high", "medium / high", "medium / high", "medium / high", "low / medium"]),
]
EXPOSURE_COLS = ["Dec 2026", "end Q3 2027", "end 2027", "end 2028", "end 2029"]
LEVEL_COLOR = {"high": "#fff1f1", "medium": "#fcf4d6", "low": "#defbe6"}


def exposure_table(cls=""):
    def c(v):
        return f'<td style="background:{LEVEL_COLOR[v.split(" /")[0]]}">{v}</td>'
    head = "".join(f"<th>{x}</th>" for x in EXPOSURE_COLS)
    rows = "".join(f"<tr><td>{n}</td>{''.join(c(v) for v in vs)}</tr>" for n, vs in EXPOSURE)
    return f'<table class="{cls}"><tr><th>Likelihood / impact, risk 1</th>{head}</tr>{rows}</table>'


# Risk matrix (likelihood, impact: group assessment before measures), shared by PoV appendix F and deck appendix A4.
RISKS = [
    ("1", "Cyber attack via the IT/OT boundary", "high", "high", "Security baseline 2027: monitoring, OT-DMZ, jump host, XP cells", "Managed Security (APO13), Managed Security Services (DSS05)"),
    ("2", "Production stop caused by a connection or change", "medium", "high", "Local control, test per zone, go/no-go, IT→OT chain", "Managed Operations (DSS01), Managed IT Changes (BAI06)"),
    ("3", "Benefits not provable or volume not sold", "medium", "high", "Gates; Sales confirms the sellable share", "Ensured Benefits Delivery (EDM02), Managed Portfolio (APO05)"),
    ("4", "Legacy lines cannot be connected safely", "high", "medium", "Isolate in 2027, migrate in 2029 through read-only gateways", "Managed Requirements Definition (BAI02), Managed IT Changes (BAI06)"),
    ("5", "OT incident without a tested way back", "medium", "high", "Offline backups, recovery tests, incident process, tabletop", "Managed Service Requests and Incidents (DSS02), Managed Continuity (DSS04)"),
    ("6", "Too few skills, no adoption", "medium", "medium", "Champions, learning path per batch, operators co-design", "Managed Human Resources (APO07), Managed Organizational Change (BAI05)"),
    ("7", "Unreliable data or AI action", "medium", "medium", "Data quality, accuracy as a gate criterion, AI autonomy table", "Managed Data (APO14), Managed Business Process Controls (DSS06)"),
    ("8", "NIS2 duties not met, or met too late", "medium", "high", "Duties accepted now, precautionary registration, reporting process from January, category check in Q1, Board training", "Ensured Governance Framework Setting and Maintenance (EDM01), Managed Compliance With External Requirements (MEA03)"),
    ("9", "Too little OT capacity in 2027", "high", "medium", "Planning per plant, partner capacity contracted in Q1, time-bound risk acceptance", "Managed Portfolio (APO05), Managed Projects (BAI11)"),
    ("10", "Dependence on one platform supplier", "low", "medium", "Open standards, own data model, exit requirements", "Managed Vendors (APO10), Managed Risk (APO12)"),
]


# External sources (second check on 10 December 2026; the outcome is recorded in context/sources.md, not shown in the deck).
# (source, used for, host)
SOURCES = [
    ("Deloitte (2024), <i>Predictive maintenance</i>", "Maintenance cost −5 to −10%", "deloitte.com"),
    ("Manufacturing Digital (n.d.), P&amp;G AI inspection", "Scrap −10 to −20% with AI inspection (company claim, for some products)", "manufacturingdigital.com"),
    ("IEA (2025), <i>Energy and AI</i>", "Up to 8% energy saving from AI in light industry by 2035, in the widespread-adoption scenario", "iea.org"),
    ("WorkTrek (2025), <i>Debunking 7 myths about OEE</i>", "OEE benchmark: average ≈ 67% in discrete manufacturing, world class 85%", "worktrek.com"),
    ("KPMG (2026), <i>Cost of capital study 2026</i>", "Discount rate 8% (average WACC 7.9%, DACH sample)", "kpmg.com"),
    ("Gartner (2025), Top strategic technology trends 2026", "Our top 3: Physical AI, AI Security Platforms, Domain-Specific Language Models", "gartner.com"),
    ("Government of the Netherlands (2026), Cyber Security Act", "NIS2 applies in the Netherlands since 15 Aug 2026", "rijksoverheid.nl"),
    ("Directive (EU) 2022/2555, art. 23; ENISA", "Incident reporting within 24 h / 72 h / 1 month", "eur-lex.europa.eu"),
    ("Directive (EU) 2022/2555, annex II, art. 3", "Buderus as an 'important entity' (manufacturer of electrical equipment and machinery)", "eur-lex.europa.eu"),
    ("Eversheds Sutherland (2024)", "Size test under NIS2", "eversheds-sutherland.com"),
    ("Siemens (2024), <i>True cost of downtime</i>", "Downtime ≈ 11% of revenue in large manufacturers (context only)", "siemens.com"),
    ("Microsoft, lifecycle pages", "Windows XP unsupported since 2014, SQL Server 2016 since 14 July 2026", "learn.microsoft.com"),
    ("IEC/ISA 62443-3-2", "Zones and conduits in OT", "isa.org"),
    ("ISACA (2018), COBIT 2019", "Names of the governance and management objectives", "isaca.org"),
    ("Ariston Group (2026), <i>FY 2025 results</i>", "Plausibility of revenue (€2.7bn) and of the 47% gross margin", "aristongroup.com"),
    ("BDR Thermea Group (2026), <i>Annual review 2025</i>", "Plausibility of revenue (€1.9bn)", "bdrthermeagroup.com"),
]


# ----------------------------- English text for the model (sync/model-v7.json holds the Dutch originals) -----------------------------
LABEL = {"casus": "case", "case": "case", "groep": "group", "aanname": "assumption"}
USECASE = {"Voorspellend onderhoud": "Predictive maintenance", "Live OEE": "Live OEE per line",
           "AI-kwaliteitscontrole": "AI quality inspection", "AI-energieoptimalisatie": "AI energy optimisation"}
UC = {USECASE[k]: v for k, v in MODEL["usecase_runrate"].items()}

BASIS = [  # same order as MODEL["basis"]
    ("10 plants, 120 lines (102 standard, 18 legacy)", "group", "Concept business case (v1) and working deck; working hypothesis, to be confirmed by the OT baseline"),
    ("Revenue of all plants €2.0bn", "assumption", "Own estimate; plausible next to Ariston (€2.7bn) and BDR Thermea (€1.9bn) (Ariston Group, 2026; BDR Thermea Group, 2026)"),
    ("OEE 65% → 70% (group definition)", "assumption", "Average OEE ≈ 67% in discrete manufacturing, world class 85%, vendor data (WorkTrek, 2025); +5 points is our own, ambitious estimate: 70% is above the average; chosen because demand rises with the energy transition (case); cautious case +3 points as sensitivity"),
    ("Sellable share 60%", "assumption", "Own estimate based on rising demand (case); cautious case 50% as sensitivity; Sales owns it and validates it before gate 1"),
    ("Gross margin 47%", "assumption", "Derived from Ariston: materials 45.3% + services 18.2% of revenue (Ariston Group, 2026); to be confirmed by Finance"),
    ("Maintenance −10% on €40m", "assumption", "Benchmark −5 to −10% maintenance cost (Deloitte, 2024); base amount own estimate"),
    ("Scrap −20% on €40m", "assumption", "Benchmark −10 to −20% scrap with AI inspection (Manufacturing Digital, n.d.); base amount own estimate"),
    ("Energy −8% on €30m", "assumption", "IEA (2025): up to ≈ 8% energy saving from AI in light industry by 2035, in the widespread-adoption scenario (International Energy Agency, 2025); base amount own estimate"),
    ("Discount rate 8%", "assumption", "Average WACC 7.9%, KPMG Cost of capital study 2026, DACH sample (KPMG, 2026)"),
    ("Go-live effects 25% / 37.5% / 37.5%", "assumption", "Own estimate after replanning: batch 1 Q3 2027, next batches Q2–Q4 2028, legacy Q2–Q4 2029"),
    ("Segmentation cost (bottom-up)", "assumption", "Own estimate: hardware, €1,200 per engineering day, supplier, downtime €0.0013m per line hour"),
    ("Cost of OT monitoring, XP isolation, incident response, IT→OT transfer, NIS2", "assumption", "Own estimate; no public benchmark found"),
]
assert len(BASIS) == len(MODEL["basis"])

GATES = [
    dict(gate="Gate 1", when="December 2027", releases="tranche 2", batch="next batches (7 plants, 72 lines)",
         value=["OEE baseline with the group definition in all 10 plants", "Accuracy of maintenance alerts ≥ 70% over ≥ 3 months (batch 1)",
                "≥ 60% of confirmed alerts become a work order in Maximo (in the pilot plant: in its own maintenance system until Maximo is connected)", "OEE on batch 1 lines ≥ +1 point against the baseline",
                "Sales confirms the 2028 volume plan with a sellable share ≥ 50%; Finance validates"],
         risk=["No OT incident caused by the programme, shown by OT monitoring in all 10 plants",
               "18 XP lines isolated, or a signed time-bound risk acceptance with compensating measures",
               "OT-DMZ live in all 10 plants; OEM tunnels closed where the jump host has been tested",
               "Recovery of PLC configuration tested on ≥ 95% of batch 1 lines within the recovery time; tabletop held",
               "Open exceptions within the risk appetite, each with an end date; NIS2 improvement plan adopted"],
         readiness=["Per plant in the next batch: OT baseline, OT-DMZ accepted by the A&amp;SB, champion appointed",
                    "Maintenance windows planned; Maximo link available", "≥ 80% of batch 1 shifts trained", "Go/no-go from every plant manager"]),
    dict(gate="Gate 2", when="December 2028", releases="tranche 3", batch="legacy batch (18 lines)",
         value=["OEE on batch 1 lines ≥ +2 points, lines of the next batches ≥ +1 point", "Realised 2028 benefits ≥ 80% of plan (Finance)",
                "Accuracy of AI quality alerts ≥ 90%", "Sales confirms the 2029 volume plan"],
         risk=["No OT incident caused by the programme", "Target security level (IEC 62443 SL-T) reached in the zones of all live plants; pen test per plant",
               "OEM tunnels closed in all plants", "Recovery tested on all live lines", "Legacy migration design approved by the A&amp;SB"],
         readiness=["Gateway design tested per legacy line", "Shifts on the legacy lines trained", "Go/no-go per legacy line"]),
]
for _g, _m in zip(GATES, MODEL["gates"]):
    _g["amount"] = _m["amount"]

GATE_OUTCOMES = [
    ("Scale up", "All three criteria met", "The Board releases the next tranche; the next batch starts"),
    ("Continue", "Current batch on track, evidence not yet complete", "Current batch continues; no new tranche; reassessment within three months"),
    ("Adjust", "One criterion not met, cause known", "Scope or design is adjusted; new proposal to the Board; tranche stays closed"),
    ("Stop", "Value or risk structurally not met", "No new tranche; running batches keep running; tranches spent are sunk; the security baseline stays"),
]

INVEST_LINES = [  # same order as MODEL["invest_lines"]
    "Central data and AI platform: starter platform, building blocks, optimisation",
    "OT-DMZ in 10 plants, segmentation per line, edge and secure remote access (bottom-up)",
    "Passive OT monitoring in 10 plants (asset inventory, network visibility, no active intervention)",
    "Cell isolation of the 18 XP legacy lines",
    "OT incident response and recovery: offline backups, recovery tests, playbook, tabletop",
    "Secure IT → OT transfer: signing, staging and a test rig per line class",
    "NIS2: baseline, reporting process, training of the Board and management",
    "Sensors and line connection (30 / 72 / 18 lines, ≈ €0.1m per line)",
    "AI cameras for quality (≈ 60 stations)",
    "Energy metering, 10 plants",
    "People and change: training, champions, programme",
    "OT baseline and asset inventory, 10 plants",
    "OEE definition, baseline in 10 plants and benefit measurement (Finance)",
    "Maximo link (2027) and MES group template with data integration (2028)",
    "Legacy migration: read-only gateways (18 lines × €0.15m)",
    "Security and continuity tests per batch, pen test, privacy check",
]
assert len(INVEST_LINES) == len(MODEL["invest_lines"])
INCIDENT_NOTE = "10 production days of downtime in one plant; revenue €2.0bn / 10 plants / 250 days × 47% margin. Own estimate."


# Glossary (round 4): every term a board member without IT/OT background meets in the deck and the paper.
GLOSSARY = [
    ("IT / OT", "IT = office and business systems (ERP, e-mail, data). OT = operational technology: the systems that run and control the machines in the plants."),
    ("OT-DMZ", "A secured buffer zone between the office network and the plant network; the only place where data may cross. Also called an industrial DMZ."),
    ("Flat network", "A plant network without internal walls: one infected computer can reach every machine."),
    ("Jump host", "One central, logged entry point through which suppliers get temporary remote access, instead of their own tunnels."),
    ("PLC / SCADA / SIS", "PLC = the controller of a machine; SCADA = the screens operators use to watch and steer a line; SIS = the separate safety system."),
    ("MES", "Manufacturing execution system: the plant system that plans and records production orders."),
    ("Edge", "A small computer in the plant that collects machine data, keeps working offline and sends data up."),
    ("OEE", "Overall equipment effectiveness = availability × performance × quality. 100% means a line runs all planned time, at full speed, without defects."),
    ("Sellable share", "The part of the extra output (from a higher OEE) that Sales can actually sell; only that part earns margin."),
    ("Pilot", "The sensor pilot at one plant described in the case: online monitoring of installations and products. The case gives no figures."),
    ("Batch", "Plants or lines that go live together: batch 1 (pilot + 2 plants), next batches (7 plants), legacy batch (18 lines)."),
    ("Gate / tranche", "A Board review in December 2027 and 2028. A tranche is the part of the €55.3m that the Board releases at a gate; tranche 1 today."),
    ("NPV / payback", "Net present value of all cash flows at an 8% discount rate; payback = years until the cumulative cash flow turns positive."),
    ("NIS2", "EU cyber security law (Directive 2022/2555), in Dutch law since 15 August 2026; it makes the Board accountable and requires incident reports."),
    ("CISO", "Chief Information Security Officer: owns security, incidents and NIS2 reports, and can block a rollout."),
    ("A&amp;SB", "Architecture &amp; Security Board: keeps the group standards and decides on exceptions."),
    ("Steering Group (SG)", "Digital Operations Steering Group: Operations, Sales, Finance, IT, OT, Security and the plants; advises the Board at each gate."),
    ("XP lines", "18 legacy lines whose computers run Windows XP (some Windows 7), which no longer get security updates."),
    ("SAFe / release train / PI", "Scaled Agile Framework, the change method management chose; a release train is a team of teams; PI planning = quarterly joint planning."),
    ("ISA-95 / Purdue levels", "Standard layering of factory systems, from the machine (level 0) to the company (level 4)."),
    ("MQTT / OPC UA", "Open standards to send machine data; they avoid lock-in to one supplier."),
    ("Lakehouse / MLOps", "Central store for large amounts of data; MLOps = the controlled way to build, test, sign and deploy AI models."),
    ("SOC / CSIRT / MFA", "SOC = security operations centre that watches alerts 24/7; CSIRT = the national team that receives NIS2 reports; MFA = log-in with a second factor."),
    ("Maximo", "The maintenance management system in which work orders are made."),
    ("COBIT 2019", "ISACA framework of governance and management objectives (codes such as APO13 or BAI06), used to give each risk an owner."),
    ("IEC 62443", "International standard for OT security: zones, conduits and target security levels (SL-T)."),
    ("Category A / B", "A = AI advises, a person acts. B = after proof, a fixed PLC function acts automatically on an AI release signal."),
    ("OEM / WACC / V7", "OEM = original equipment manufacturer, the machine supplier; WACC = weighted average cost of capital; V7 = version 7 of our business case."),
    ("Labels", "case = stated in the case description; group = group input still to be confirmed; assumption = our own estimate with its basis."),
]
