"""Two-page presenter cheat sheet (A4). Every figure comes from src/data/buca.json (model V7) or decisions.json.
Run: python3 scripts/cheatsheet.py  -> presenter/presenter-cheatsheet.html (then scripts/cheatsheet-pdf.cjs prints the PDF)."""
import json, pathlib, html
APP = pathlib.Path(__file__).resolve().parents[1]
D = json.loads((APP / "src/data/buca.json").read_text())
DEC = json.loads((APP / "src/data/decisions.json").read_text())["decisions"]
RISKS = json.loads((APP / "src/data/risks.json").read_text())["risks"]
m = lambda v: ("−" if v < 0 else "") + f"€{abs(v):.1f}m"
p = lambda v: f"{round(v * 100)}%"
uc = {u["name"]: u["value"] for u in D["usecases"]}
lv = D["levers_full"]
sens = {s["key"]: s for s in D["sensitivity"]}
savings = round(lv["onderhoud"] + lv["kwaliteit"] + lv["energie"], 1)
assert abs(savings + lv["output"] - D["full_runrate"]) < 0.05
WOFF = APP / "node_modules/@ibm/plex-sans/fonts/complete/woff2"
MONO = APP / "node_modules/@ibm/plex-mono/fonts/complete/woff2"

slides = [
    (1, "4", "Signal · Situation · Complication · Recommendation", "The pilot proved nothing about scale; the bottleneck is the boundary between IT and OT, not the AI model."),
    (2, "3", "Headline · four numbers · five decisions", f"{m(D['invest_total'])} in three tranches, {m(D['invest_year'][0])} today; {m(D['full_runrate'])} a year from 2030; payback {D['payback']:.1f} years."),
    (3, "4", "Tranches · cash curve · payback · sellable share", f"Deepest point {m(D['peak_exposure'])} in 2028. Everything hangs on Sales: at 25% sold payback is {sens['verkoopbaar_25']['payback']:.1f} years."),
    (4, "3", "Headline · four use cases add up · Gartner top 3", f"Predictive maintenance and live OEE carry {m(uc['Predictive maintenance'] + uc['Live OEE per line'])} of the {m(D['full_runrate'])} and go live first, Q3 2027."),
    (5, "4", "Value / risk / readiness → gate → Board → vetoes", "No tranche without proof; the plant manager can always say no, the CISO can block."),
    (6, "4", "All ten risks · risk 1 per batch · end 2027 · end 2029", "Five of ten risks have high impact. The baseline moves the cyber risk from high/high to low/medium."),
    (7, "4", "Local levels · OT-DMZ · group platform", "Machine control stays in the plant; only data crosses, through one controlled zone."),
    (8, "3", "Build / buy / borrow · champions", "What touches the machines we build ourselves; a champion in every plant carries adoption."),
    (9, "4", "Quarter grid · baseline · batch 1 · gates", f"Baseline in all ten plants in 2027; 7 plants and {D['structure']['legacy_lines']} legacy lines only after gates 1 and 2."),
    (10, "3", "Five decisions · January / February / March", "Ask for the five decisions; January starts the baseline, March is go/no-go for batch 1."),
]
rows = "".join(f"<tr><td class=n>{n}</td><td class=b>{b}</td><td>{html.escape(w)}</td><td>{html.escape(s)}</td></tr>" for n, b, w, s in slides)
decs = "".join(f"<li><b>{html.escape(d['title'])}</b></li>" for d in DEC)

page1 = f"""
<section class=page>
<header><div><div class=k>Presenter cheat sheet · page 1 of 2</div><h1>Buderus cinematic business case · board, 16 December 2026</h1></div>
<div class=k>Group 3 · Advanced IT no. 15 · Nyenrode</div></header>
<div class=grid2>
<div>
<h2>Before you start</h2>
<ol class=tight>
<li>Open <code>buderus-cinematic.html</code> in Chrome or Edge (offline, one file). Press <b>F</b> for full screen.</li>
<li>Lobby on screen while the jury settles. Clicker: PageDown / PageUp / “.” work as is.</li>
<li>USB backup: <code>fallback/film-1080p.mp4</code> and <code>fallback/keynote.pdf</code>.</li>
</ol>
<h2>Running order · 15 minutes</h2>
<table class=run><tr><td>0:00</td><td>Any key: the <b>film</b> plays 90 s by itself. Stay silent.</td></tr>
<tr><td>1:30</td><td>→ to slide 1. <b>Keynote</b>: about 70 s per slide, one click every ~20 s.</td></tr>
<tr><td>13:30</td><td><b>End card</b>: the five decisions in full. Stays up during Q&amp;A.</td></tr>
<tr><td>Q&amp;A</td><td>→ walks the backups B1 → B7; ← returns to the end card.</td></tr></table>
</div>
<div>
<h2>Keys</h2>
<table class=keys>
<tr><td>→ Space PgDn click</td><td>next build</td><td>F</td><td>full screen</td></tr>
<tr><td>← PgUp Backspace</td><td>previous build</td><td>B or .</td><td>black screen</td></tr>
<tr><td>M</td><td>sections pane (jump anywhere)</td><td>R</td><td>replay this slide</td></tr>
<tr><td>G</td><td>grid of all scenes</td><td>N</td><td>speaker notes</td></tr>
<tr><td>6 Enter</td><td>jump to slide 6</td><td>S</td><td>safe mode (slow laptop)</td></tr>
<tr><td>11 Enter</td><td>end card</td><td>H</td><td>rehearse timer</td></tr>
</table>
<h2>Backups (12–18 + Enter)</h2>
<p class=small>B1 gate criteria · B2 sensitivity · B3 downside and stop at gate 1 · B4 risk limits (decision 4) · B5 roadmap · <b>B6 risk matrix</b> · <b>B7 risks with their COBIT 2019 objectives</b></p>
</div></div>
<h2>Slide by slide</h2>
<table class=slides><tr><th>#</th><th>Clicks</th><th>What appears</th><th>Say this</th></tr>{rows}</table>
<h2>The five decisions (end card)</h2><ol class=dec>{decs}</ol>
</section>"""

qa = [
    ("Of the €57.8m, what is hard saving and what is volume?",
     f"{m(savings)} is saving (maintenance {m(lv['onderhoud'])}, scrap {m(lv['kwaliteit'])}, energy {m(lv['energie'])}); {m(lv['output'])} is margin on extra volume at {p(D['margin'])} margin and {p(D['sellable'])} sold. Sales sits in the Steering Group and confirms the volume at every gate."),
    ("If we stop at gate 1, what is lost?",
     f"{m(D['stop_gate1']['exposure'])}: tranche 1 {m(D['stop_gate1']['spent_tranche1'])} + running costs {m(D['run_year'][0])} − benefits {m(D['benefits'][0])} in 2027. Batch 1 keeps running and the security baseline ({m(D['stop_gate1']['security_baseline'])}) stays (backup B3)."),
    ("And in the downside?",
     f"25% sold, one year later, costs +15%: deepest point {m(min(D['downside']['cum']))} in 2029, payback {D['downside']['payback']:.1f} years. That is why tranches 2 and 3 wait for the gates."),
    ("Are these pilot results?",
     "No. The case gives no pilot figures. Every number is an assumption, labelled as such; gate 1 is where we test them against a measured baseline."),
    ("Why not move everything to the cloud?",
     "Machine control (PLC/SCADA) and MES stay local, so production keeps running if the link fails. Only data goes central, through the OT-DMZ."),
]
qas = "".join(f"<dt>{html.escape(q)}</dt><dd>{html.escape(a)}</dd>" for q, a in qa)

page2 = f"""
<section class=page>
<header><div><div class=k>Presenter cheat sheet · page 2 of 2</div><h1>The story in plain words</h1></div><div class=k>All figures: business case V7, labelled assumptions</div></header>
<div class=grid2>
<div>
<h2>What OEE means</h2>
<p><b>OEE, overall equipment effectiveness</b>, is the share of planned production time in which a line makes good products at full speed. It multiplies three things:</p>
<p class=formula>OEE = availability × performance × quality</p>
<ul class=tight><li><b>Availability</b>: was the line running, or stopped by a breakdown or changeover?</li>
<li><b>Performance</b>: when running, was it at its rated speed?</li>
<li><b>Quality</b>: how much came out right first time, without scrap or rework?</li></ul>
<p>Our assumption: OEE rises from <b>{p(D['oee']['base'])} to {p(D['oee']['target'])}</b> (group definition). That is <b>{D['oee']['capacity']*100:.1f}% more output</b> from the same lines, without a new factory. For comparison, the average in discrete manufacturing is about 67% and world class is 85% (public source: WorkTrek, 2025; vendor data, indicative).</p>
<h2>How the value adds up · {m(D['full_runrate'])} a year from 2030</h2>
<table class=val>
<tr><td>Extra output: {D['oee']['capacity']*100:.1f}% more capacity × {p(D['sellable'])} sold × {p(D['margin'])} margin on €2.0bn revenue</td><td>{m(lv['output'])}</td></tr>
<tr><td>Lower maintenance cost (−10%)</td><td>{m(lv['onderhoud'])}</td></tr>
<tr><td>Less scrap (−20%)</td><td>{m(lv['kwaliteit'])}</td></tr>
<tr><td>Less energy (−8%)</td><td>{m(lv['energie'])}</td></tr>
<tr class=tot><td>Benefits a year (after running costs of {m(D['run_year'][3])}: net {m(D['net'][3])})</td><td>{m(D['full_runrate'])}</td></tr></table>
<p class=small>Investment {m(D['invest_total'])} ({m(D['invest_year'][0])} / {m(D['invest_year'][1])} / {m(D['invest_year'][2])}); payback {D['payback']:.1f} years; NPV over five years {m(D['npv5'])} at 8%. <b>The volume carries the case</b>: at 25% sold the NPV is {m(sens['verkoopbaar_25']['npv5'])}, at 0% {m(sens['verkoopbaar_0']['npv5'])}.</p>
</div>
<div>
<h2>The innovations we deploy</h2>
<ol class=inno>
<li><b>Predictive maintenance</b> · {m(uc['Predictive maintenance'])} · live Q3 2027.<br>Sensors on the machines report vibration, temperature and current; a model spots a failure before it happens and the planner turns the alert into a work order in Maximo. Value: fewer breakdowns, so more running time (availability) — {m(D['pdm_split']['margin'])} — and cheaper planned repairs — {m(D['pdm_split']['maintenance'])}.</li>
<li><b>Live OEE per line</b> · {m(uc['Live OEE per line'])} · live Q3 2027.<br>Every line shows its OEE in real time, with the reason for every stop and slowdown. Teams fix the biggest losses first. Value: more output from the same lines (performance).</li>
<li><b>AI quality inspection</b> · {m(uc['AI quality inspection'])} · from 2028.<br>Cameras and a vision model catch defects at the line; a person decides, and later a fixed PLC function may reject automatically. Value: less scrap and rework (quality).</li>
<li><b>AI energy optimisation</b> · {m(uc['AI energy optimisation'])} · from 2029.<br>The model shifts energy-heavy steps and idle loads. Value: a lower energy bill.</li>
<li><b>The foundation that makes it scale</b>: one group data and AI platform, edge computing and an OT-DMZ in every plant, a central jump host for suppliers. It earns nothing by itself, but without it none of the four is safe to run on 120 lines.</li></ol>
<p class=small>Gartner 2026, our top 3: <b>Physical AI</b> (condition monitoring), <b>AI Security Platforms</b> (secure models on 120 lines), <b>Domain-Specific Language Models</b> (maintenance knowledge; never for machine control).</p>
</div></div>
<h2>Likely questions</h2><dl class=qa>{qas}</dl>
</section>"""

css = f"""
@font-face {{ font-family: Plex; font-weight: 400; src: url('file://{WOFF}/IBMPlexSans-Regular.woff2'); }}
@font-face {{ font-family: Plex; font-weight: 600; src: url('file://{WOFF}/IBMPlexSans-SemiBold.woff2'); }}
@font-face {{ font-family: Plex; font-weight: 300; src: url('file://{WOFF}/IBMPlexSans-Light.woff2'); }}
@font-face {{ font-family: PlexMono; src: url('file://{MONO}/IBMPlexMono-Regular.woff2'); }}
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font: 400 8.6pt/1.32 Plex, sans-serif; color: #161616; }}
.page {{ width: 210mm; height: 297mm; padding: 11mm 12mm 10mm; overflow: hidden; page-break-after: always; }}
header {{ display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2px solid #0f62fe; padding-bottom: 2.5mm; margin-bottom: 1mm; }}
h1 {{ font: 300 16pt/1.15 Plex; margin: 1mm 0 0; }}
h2 {{ font: 600 9.4pt Plex; margin: 3.6mm 0 1.4mm; color: #0f62fe; }}
.k {{ font: 7.4pt PlexMono, monospace; color: #6f6f6f; }}
.grid2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 7mm; }}
p {{ margin: 0 0 1.6mm; }} .small {{ font-size: 7.8pt; color: #393939; }}
code {{ font: 7.8pt PlexMono, monospace; background: #f4f4f4; padding: 0 1mm; }}
ol.tight, ul.tight {{ margin: 0; padding-left: 4.5mm; }} li {{ margin-bottom: .8mm; }}
table {{ border-collapse: collapse; width: 100%; }}
td, th {{ padding: 1.1mm 1.4mm; vertical-align: top; border-bottom: 1px solid #e0e0e0; text-align: left; }}
th {{ font: 600 7.6pt Plex; color: #525252; border-bottom: 1px solid #8d8d8d; }}
.run td:first-child {{ font-family: PlexMono; width: 13mm; color: #0f62fe; }}
.keys td:nth-child(odd) {{ font-family: PlexMono; font-size: 7.6pt; white-space: nowrap; color: #0f62fe; }}
.slides td.n {{ font-family: PlexMono; color: #0f62fe; width: 5mm; }} .slides td.b {{ width: 11mm; text-align: center; }}
.slides td:nth-child(3) {{ width: 56mm; color: #525252; }}
ol.dec {{ margin: 0; padding-left: 4.5mm; columns: 5; column-gap: 3mm; }} ol.dec li {{ break-inside: avoid; }}
.formula {{ font: 10pt PlexMono, monospace; background: #edf5ff; padding: 1.8mm 2.5mm; border-left: 3px solid #0f62fe; }}
.val td:last-child {{ font-family: PlexMono; text-align: right; white-space: nowrap; }}
.val tr.tot td {{ font-weight: 600; border-top: 1.5px solid #161616; border-bottom: 0; }}
ol.inno {{ margin: 0; padding-left: 4.5mm; }} ol.inno li {{ margin-bottom: 1.8mm; }}
dl.qa {{ display: grid; grid-template-columns: 1fr 1fr; gap: 1.5mm 7mm; margin: 0; }}
dl.qa dt {{ font-weight: 600; grid-column: auto; }} dl.qa dd {{ margin: 0 0 1.5mm; }}
dl.qa {{ display: block; columns: 2; column-gap: 7mm; }} dl.qa dt {{ break-after: avoid; }} dl.qa dd {{ break-inside: avoid; }}
"""
out = APP / "presenter/presenter-cheatsheet.html"
out.write_text(f"<!doctype html><html lang=en><head><meta charset=utf-8><title>Presenter cheat sheet · Buderus</title><style>{css}</style></head><body>{page1}{page2}</body></html>")
print("written", out)
