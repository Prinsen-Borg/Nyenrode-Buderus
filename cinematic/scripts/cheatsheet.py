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
    (1, "5", "Pitch: why now · what · why it matters · how", "Competitors are not waiting: four innovations make each heat pump cheaper to build and serve, so we can price to win volume."),
    (2, "3", "Headline · four numbers · five decisions", f"{m(D['invest_total'])} in three tranches, {m(D['invest_year'][0])} today; {m(D['full_runrate'])} a year from 2030; payback {D['payback']:.1f} years."),
    (3, "4", "Tranches · cash curve · payback · sellable share", f"Deepest point {m(D['peak_exposure'])} in 2028. Everything hangs on Sales: at 25% sold payback is {sens['verkoopbaar_25']['payback']:.1f} years."),
    (4, "3", "Headline · four use cases add up · Gartner top 3", f"Predictive maintenance and live OEE carry {m(uc['Predictive maintenance'] + uc['Live OEE per line'])} of the {m(D['full_runrate'])} and go live first, Q3 2027."),
    (5, "4", "Value / risk / readiness → gate → Board → vetoes", "No tranche without proof; the plant manager can always say no, the CISO can block."),
    (6, "5", "Ten risks + legend · risk 1 per batch · 2027 · 2029 · bridge to 05", "Five of ten risks have high impact. The baseline moves the cyber risk from high/high to low/medium."),
    (7, "5", "As-is limitations · local levels · OT-DMZ · group platform", "First what must be fixed (flat networks, supplier tunnels, XP lines, CSV, sandbox); then: machine control stays local, only data crosses."),
    (8, "4", "Build / buy / borrow · champions · org chart", "What touches the machines we build ourselves; a champion in every plant carries adoption."),
    (9, "6", "Grid · baseline · batch 1 · gates · governance · SAFe", f"Baseline in all ten plants in 2027; 7 plants and {D['structure']['legacy_lines']} legacy lines only after gates 1 and 2. Last click: who steers."),
    (10, "3", "Five decisions · January / February / March", "Ask for the five decisions; January starts the baseline, March is go/no-go for batch 1."),
]
FEW = {1: 1, 2: 1, 3: 2, 4: 1, 5: 1, 6: 3, 7: 2, 8: 2, 9: 3, 10: 1}  # few-clicks version: clicks per slide
rows = "".join(f"<tr><td class=n>{n}</td><td class=b>{b}/{FEW[n]}</td><td>{html.escape(w)}</td><td>{html.escape(s)}</td></tr>" for n, b, w, s in slides)
decs = "".join(f"<li><b>{html.escape(d['title'])}</b></li>" for d in DEC)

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

page1 = f"""
<section class=page>
<header><div><div class=k>Presenter cheat sheet · page 2 of 2</div><h1>Running the presentation</h1></div>
<div class=k>Group 3 · Advanced IT no. 15 · Nyenrode</div></header>
<div class=grid2>
<div>
<h2>Before you start</h2>
<ol class=tight>
<li>Open <code>buderus-cinematic.html</code> in Chrome or Edge (offline, one file). Press <b>F</b> for full screen.</li>
<li>Lobby on screen while the jury settles; a clicker works as is.</li>
<li>USB backup: <code>fallback/film-1080p.mp4</code> and <code>fallback/keynote.pdf</code>.</li>
</ol>
<h2>Running order · 15 minutes</h2>
<table class=run><tr><td>0:00</td><td>Any key: the <b>film</b> plays 1:00 by itself. Stay silent.</td></tr>
<tr><td>1:00</td><td>→ to slide 1. <b>Keynote</b>: about 70 s per slide, one click every ~20 s. C: few clicks / one per slide.</td></tr>
<tr><td>13:00</td><td><b>End card</b>: the five decisions in full. Stays up during Q&amp;A.</td></tr>
<tr><td>Q&amp;A</td><td>→ walks the backups B1 → B7; ← returns to the end card.</td></tr></table>
</div>
<div>
<h2>Keys</h2>
<table class=keys>
<tr><td>→ Space PgDn click</td><td>next build</td><td>F</td><td>full screen</td></tr>
<tr><td>← PgUp Backspace</td><td>previous build</td><td>B or .</td><td>black screen</td></tr>
<tr><td>M</td><td>sections pane</td><td>R</td><td>replay slide</td></tr>
<tr><td>G</td><td>all scenes</td><td>N</td><td>notes</td></tr>
<tr><td>6 Enter</td><td>jump to slide 6</td><td>S</td><td>safe mode</td></tr>
<tr><td>11 Enter</td><td>end card</td><td>H</td><td>rehearse</td></tr>
</table>
<h2>Backups (12–18 + Enter)</h2>
<p class=small>B1 gate criteria · B2 sensitivity · B3 downside and stop at gate 1 · B4 risk limits (decision 4) · B5 roadmap · <b>B6 risk matrix</b> · <b>B7 risks with their COBIT 2019 objectives</b></p>
</div></div>
<h2>Slide by slide</h2>
<table class=slides><tr><th>#</th><th>Clicks/few</th><th>What appears</th><th>Say this</th></tr>{rows}</table>
<h2>Likely questions</h2><dl class=qa>{qas}</dl>
</section>"""


page2 = f"""
<section class=page>
<header><div><div class=k>Presenter cheat sheet · page 1 of 2</div><h1>Buderus · the story in plain words</h1></div><div class=k>Board · 16 December 2026</div></header>
<div class=ms><h2 style="margin-top:0">Management summary</h2>
<p><b>Situation.</b> Buderus makes heating products: gas boilers, heat pumps, hot-water tanks and their controls, in ten plants on 120 lines (public source for the product mix; plant and line count are our assumption). The heat-pump market is turning and competitors are not waiting: they add capacity and cut prices (dramatised scenario; this is a fictional case). To grow the market, every heat pump must cost less to build and to serve. A pilot at one plant used sensor data to monitor installations and products online (case).</p>
<p><b>Complication.</b> The pilot does not scale by itself. OT is business-critical, plant networks are flat, {D['structure']['legacy_lines']} legacy lines cannot be connected safely as they are, and suppliers come in through their own tunnels. Copying the pilot everywhere turns one success into 120 new risks; letting every plant choose gives ten platforms and no reusable models.</p>
<p><b>Recommendation.</b> Standardise the digital foundation at group level; plants apply it within their own OT, safety and continuity limits; scale per plant and per use case only when a gate proves value, technical fit and continuity. {m(D['invest_total'])} in three tranches, of which only {m(D['invest_year'][0])} is committed now; {m(D['full_runrate'])} a year from 2030; payback {D['payback']:.1f} years. We ask the board for five decisions today.</p></div>
<h2>What the pilot did, in product terms</h2>
<p>The case says only this: one plant used sensor data to monitor <b>installations</b> (the production equipment) and <b>products</b> (the units on the line) online, with potential for predictive maintenance, availability and quality. It gives no scope, duration or figures. On a line that builds boilers and heat pumps, that plausibly means (our interpretation):</p>
<table class=pil><tr><th>Where on the line</th><th>What the sensors watch</th><th>Why it matters</th></tr>
<tr><td>Heat exchangers (boilers, heat pumps)</td><td>Brazing and welding temperature; press and robot vibration</td><td>A failing press or torch stops the line; a bad joint leaks later</td></tr>
<tr><td>Assembly and leak test</td><td>Cycle time and stops; leak-test result per unit</td><td>Shows where the line loses time, and which units fail</td></tr>
<tr><td>End-of-line test (heat pumps)</td><td>Refrigerant circuit, compressor current, noise, function</td><td>Faults found before shipping, not at the customer</td></tr></table>
<p class=small>So the pilot proved the <b>technology</b> works on one line. It did not prove <b>value</b>, and it ran in a stand-alone sandbox outside the plant network rules. That is why every figure here is an assumption, and why gate 1 tests them against a measured baseline.</p>
<div class=grid2>
<div>
<h2>What OEE means</h2>
<p><b>OEE, overall equipment effectiveness</b>, is the share of planned production time in which a line makes good products at full speed. It multiplies three things:</p>
<p class=formula>OEE = availability × performance × quality</p>
<ul class=tight><li><b>Availability</b>: was the line running, or stopped by a breakdown or changeover?</li>
<li><b>Performance</b>: when running, was it at its rated speed?</li>
<li><b>Quality</b>: how much came out right first time, without scrap or rework?</li></ul>
<p>Our assumption: OEE rises from <b>{p(D['oee']['base'])} to {p(D['oee']['target'])}</b> (group definition). That is <b>{D['oee']['capacity']*100:.1f}% more output</b> from the same lines, without a new factory. Average in discrete manufacturing ≈ 67%, world class 85% (public source: WorkTrek, 2025).</p>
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
<li><b>Predictive maintenance</b> · {m(uc['Predictive maintenance'])} · live Q3 2027.<br>Sensors on presses, brazing ovens and robots spot a failure before it happens; the planner turns the alert into a work order. Value: more running time (availability), {m(D['pdm_split']['margin'])}, and cheaper planned repairs, {m(D['pdm_split']['maintenance'])}.</li>
<li><b>Live OEE per line</b> · {m(uc['Live OEE per line'])} · live Q3 2027.<br>Every line shows OEE in real time with the reason for each stop; teams fix the biggest losses first. Value: more boilers and heat pumps from the same lines.</li>
<li><b>AI quality inspection</b> · {m(uc['AI quality inspection'])} · from 2028.<br>Cameras check brazed joints and assemblies, linked to leak and end-of-line test data; a person decides. Value: less scrap and rework, fewer field failures.</li>
<li><b>AI energy optimisation</b> · {m(uc['AI energy optimisation'])} · from 2029.<br>Brazing ovens, test benches and idle loads are scheduled smarter. Value: a lower energy bill.</li>
<li><b>The foundation that makes it scale</b>: one group data and AI platform, edge computing and an OT-DMZ in every plant, a central jump host for suppliers. It earns nothing by itself, but without it none of the four is safe to run on 120 lines.</li></ol>
<p class=small>Gartner 2026, our top 3: <b>Physical AI</b> (condition monitoring), <b>AI Security Platforms</b> (secure models on 120 lines), <b>Domain-Specific Language Models</b> (maintenance knowledge; never for machine control).</p>
</div></div>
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
.grid2 {{ display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 7mm; }}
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
.formula {{ font: 9pt PlexMono, monospace; background: #edf5ff; padding: 1.8mm 2.5mm; border-left: 3px solid #0f62fe; }}
.val td:last-child {{ font-family: PlexMono; text-align: right; white-space: nowrap; }}
table.val th {{ font-size: 7.4pt; }} .ms {{ background: #f4f4f4; border-left: 3px solid #0f62fe; padding: 2mm 3mm 0.6mm; margin-top: 3mm; }}
.pil td:first-child {{ width: 42mm; font-weight: 600; }} .pil td:nth-child(2) {{ width: 70mm; }}
.val tr.tot td {{ font-weight: 600; border-top: 1.5px solid #161616; border-bottom: 0; }}
ol.inno {{ margin: 0; padding-left: 4.5mm; }} ol.inno li {{ margin-bottom: 1.8mm; }}
dl.qa {{ display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 1.5mm 7mm; margin: 0; }}
dl.qa dt {{ font-weight: 600; grid-column: auto; }} dl.qa dd {{ margin: 0 0 1.5mm; }}
dl.qa {{ display: block; columns: 2; column-gap: 7mm; }} dl.qa dt {{ break-after: avoid; }} dl.qa dd {{ break-inside: avoid; }}
"""
out = APP / "presenter/presenter-cheatsheet.html"
out.write_text(f"<!doctype html><html lang=en><head><meta charset=utf-8><title>Presenter cheat sheet · Buderus</title><style>{css}</style></head><body>{page2}{page1}</body></html>")
print("written", out)
