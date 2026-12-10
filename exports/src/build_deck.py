# Round 4 (model V7, English). Builds the board deck: title slide, 10 numbered slides and appendices A1–A6:
# exports/buderus-board-deck.html, .pdf and .pptx (one image per slide, no speaker notes).
# Slide canvas 1280 x 720 px = 13.33 x 7.5 inch, so 16 pt = 21.3 px.
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (MODEL, FONTFACE, TOKENS, DIAGRAM_CSS, EXPORTS, m, roadmap_diagram, besluiten_html,  # noqa: E402
                    gate_diagram, cashflow_chart, render_pdf, screenshot_pages, EXPOSURE, EXPOSURE_COLS, LEVEL_COLOR,
                    arch_compare, RISKS, AI_ROWS, SOURCES, BASIS, GATES, UC, GLOSSARY)

D, B, S = MODEL, MODEL["base"], MODEL["sensitivity"]

CSS = FONTFACE.replace("FONTS", "assets/fonts") + TOKENS + DIAGRAM_CSS + """
@page{size:1280px 720px;margin:0}
html,body{margin:0;background:#fff}
body{font-family:"IBM Plex Sans",Arial,sans-serif;color:var(--text-primary);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.slide{width:1280px;height:720px;position:relative;overflow:hidden;padding:44px 56px 0;box-sizing:border-box;break-after:page;background:#fff}
.eyebrow{font-size:16px;letter-spacing:.08em;text-transform:uppercase;color:var(--interactive);font-weight:600}
h1{font-weight:400;font-size:31px;line-height:1.16;margin:4px 0 4px;max-width:1170px}
.sub{font-size:17px;color:var(--text-secondary);margin:0 0 12px;line-height:1.3}
.b{font-size:22px;line-height:1.4}
.foot{position:absolute;left:56px;right:56px;bottom:18px;display:flex;justify-content:space-between;font-size:14px;color:var(--text-helper);border-top:1px solid var(--border);padding-top:8px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:36px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.card{background:var(--layer);padding:16px 20px;border-top:3px solid var(--interactive)}
.card h3{margin:0 0 6px;font-size:22px;font-weight:600}
.card p{margin:0;font-size:22px;line-height:1.38}
.key{background:var(--blue-10);border-left:4px solid var(--interactive);padding:14px 20px;font-size:23px;line-height:1.4}
.flag{background:var(--flag-bg);border-left:4px solid var(--flag);padding:10px 16px;font-size:20px;line-height:1.35}
ol.dec{margin:0;padding:0;list-style:none;counter-reset:d}
ol.dec li{counter-increment:d;display:grid;grid-template-columns:44px 1fr;padding:9px 0;border-bottom:1px solid var(--border);font-size:22px;line-height:1.36}
ol.dec li::before{content:counter(d);color:var(--interactive);font-weight:600;font-size:26px}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:18px}
.kpi{background:var(--layer);border-top:3px solid var(--interactive);padding:10px 16px}
.kpi .v{font-size:36px;font-weight:300;line-height:1.1}
.kpi .l{font-size:18px;color:var(--text-secondary);line-height:1.3}
table{border-collapse:collapse;width:100%;font-size:21.5px;line-height:1.3}
th{background:var(--layer-2);text-align:left;font-weight:600;padding:6px 10px}
td{padding:5px 10px;border-bottom:1px solid var(--border);vertical-align:top}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
tr.key td{background:var(--blue-10);font-weight:600}
h1.one{font-size:31px}
.strip{display:grid;grid-template-columns:1.2fr 1fr 1fr 1fr;gap:12px;margin-bottom:12px}
.strip div{background:var(--layer);padding:8px 14px;font-size:21.5px;line-height:1.3}
ol.dec.tight li{padding:3px 0;line-height:1.24;font-size:18.5px}
ol.dec li{font-size:21px}
.strip.sm div{font-size:19px;padding:6px 12px}
ul.b{margin:0;padding-left:24px} ul.b li{margin-bottom:6px}
.src{font-size:15px;color:var(--text-helper);margin-top:8px}
.cols5{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.tg{font-size:12px;letter-spacing:.03em;text-transform:uppercase;color:var(--flag);background:var(--flag-bg);padding:1px 5px;vertical-align:3px;font-weight:500;white-space:nowrap}
.tg.c{color:var(--blue-80);background:var(--blue-10)} .tg.g{color:#525252;background:#fff}
.ttl{background:var(--blue-80);color:#fff;padding:0 72px;display:flex;flex-direction:column;justify-content:center}
.ttl .k{font-size:18px;letter-spacing:.1em;text-transform:uppercase;color:var(--blue-20);font-weight:600}
.ttl h1{font-size:60px;font-weight:300;margin:18px 0 16px;color:#fff;max-width:1100px}
.ttl p{font-size:25px;line-height:1.4;max-width:1000px;margin:0;color:#fff}
.ttl .meta{margin-top:52px;display:grid;grid-template-columns:repeat(3,auto);gap:10px 56px;justify-content:start;font-size:19px;color:#d0e2ff}
.ttl .meta b{display:block;color:#fff;font-size:21px;font-weight:600}
.ttl .fic{position:absolute;left:72px;bottom:26px;font-size:14px;color:#a6c8ff}
table.ap{font-size:15.5px;line-height:1.18} table.ap td,table.ap th{padding:2px 7px} table.gl td{padding:1.5px 6px}
.ok{color:#198038;font-weight:600} .pt{color:var(--flag);font-weight:600}
.cols5 .card{padding:12px 14px} .cols5 .card h3{font-size:22px} .cols5 .card p{font-size:21.5px;line-height:1.32}
.scr{display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px}
.scr .card{padding:12px 16px}
.scr .card h3{font-size:21px;margin-bottom:4px}
.scr ul{margin:0;padding-left:18px;font-size:16.8px;line-height:1.3} .scr li{margin-bottom:4px}
.scr .card.rec{background:var(--blue-10);border-top-color:var(--blue-80)}
.q{background:#161616;color:#fff;padding:8px 18px;font-size:18px;line-height:1.32;margin-bottom:12px}
.q b{color:#a6c8ff;font-weight:600}
.ms ol{margin:0;padding-left:22px;font-size:17.5px;line-height:1.32} .ms li{margin-bottom:6px}
.ms h3{font-size:19px;margin:0 0 6px;font-weight:600}
.ms .dl{margin:0;padding:0;list-style:none;font-size:16.5px;line-height:1.3}
.ms .dl li{display:grid;grid-template-columns:28px 1fr;padding:4px 0;border-bottom:1px solid var(--border);margin:0}
.ms .dl li span:first-child{color:var(--interactive);font-weight:600;font-size:19px}
.next{margin-top:10px;background:var(--layer);padding:7px 14px;font-size:16.5px;line-height:1.3}
"""

TOTAL = 10  # numbered slides; the title slide and the appendices A1–A5 come on top (max. 10 content slides, CASE.md)
FOOT = "Buderus · CIO Point of View · Executive Board, 16 December 2026 · Case 3, Group 3"


def slide(n, section, title, content, h1cls="", sub=""):
    num = f"{n} / {TOTAL}" if isinstance(n, int) else f"Appendix {n}"
    return dict(n=n, section=section, title=title, sub=sub, html=f"""
<section class="slide"><div class="eyebrow">{section}</div><h1 class="{h1cls}">{title}</h1><div class="sub">{sub}</div>{content}
<div class="foot"><span>{FOOT}</span><span>{num}</span></div></section>""")


C = '<span class="tg c">case</span>'
G = '<span class="tg g">group</span>'
A = '<span class="tg">assumption</span>'
dec = besluiten_html()
SL = []
OEE_T = round(D["oee"]["target"] * 100)
OEE_B = round(D["oee"]["base"] * 100)
IY = D["invest_year"]
ST = D["stop_gate1"]
INV = f"€{m(D['invest_total'])}m"
LV = D["levers_full"]
yrs = lambda x: "> 8 yrs" if x is None else f"{m(x)} yrs"

# 0 · title slide ------------------------------------------------------------
TITLE = dict(kicker="Case 3 · Digital transformation at Buderus", title="One digital foundation, local control",
             sub="The CIO's Point of View: IT/OT governance that makes data, AI and IoT a structural part of production and maintenance, with grip on safety, continuity and scalability",
             meta=[("For", "Executive Board, 16 December 2026"), ("By", "Group 3 · Louw Fokker, CIO"), ("Programme", "Advanced IT no. 15 · Nyenrode")])
SL.append(dict(n=0, title=TITLE["title"], sub=TITLE["sub"], section=TITLE["kicker"], html=f"""
<section class="slide ttl"><div class="k">{TITLE['kicker']}</div><h1>{TITLE['title']}</h1><p>{TITLE['sub']}</p>
<div class="meta">{''.join(f'<div>{a}<b>{b}</b></div>' for a, b in TITLE['meta'])}</div>
<div class="fic">Fictional case for teaching purposes; Buderus, the people and the company data in this case are fictional.</div></section>"""))

# 1 · situation, complication, recommendation --------------------------------
c1 = f"""
<div class="q"><b>The CEO's question.</b> How should Buderus govern IT and OT so that data analytics, AI and IoT become a structural part of production and maintenance, with grip on safety, continuity and scalability? <span style="color:#c6c6c6">(IT = office and business systems; OT = the systems that run the machines.)</span></div>
<div class="scr">
 <div class="card"><h3>Situation</h3><ul>
  <li>A multinational in the energy sector with several production and assembly sites {C}; we assume 10 plants, 120 lines {G}.</li>
  <li>The energy transition drives demand and the pressure on efficiency, quality and cost {C}.</li>
  <li><b>A pilot at one plant</b> used sensor data to monitor installations and products online. It showed potential for predictive maintenance, higher availability and better quality {C}, but the case gives no figures.</li>
  <li>The Supervisory Board has approved budget for IoT, AI/ML, data platforms and training {C}.</li></ul></div>
 <div class="card"><h3>Complication</h3><ul>
  <li><b>The pilot does not scale by itself.</b> It runs as a stand-alone sandbox on one plant's systems {G}.</li>
  <li>OT is business-critical, not all equipment is easy to connect, and plants are wary of changes that touch production {C}.</li>
  <li>Plant networks are flat, suppliers use their own remote tunnels and 18 lines run on Windows XP {G}.</li>
  <li>There is a clear gap in data, AI and OT/IT skills {C}; the EU cyber law NIS2 (in Dutch law since August 2026) makes the Board accountable.</li>
  <li>The CFO wants to see cost, payback and risk {C}.</li></ul></div>
 <div class="card rec"><h3>Recommendation</h3><ul>
  <li><b>Standardise the digital foundation at group level;</b> plants apply it within their own OT, safety and continuity limits.</li>
  <li>2027: a security baseline in all ten plants; batch 1 (the pilot plant + 2) goes live in Q3.</li>
  <li>Scale per batch, and only when value, technical fit and continuity are proven at a gate.</li>
  <li>{INV} in three tranches; payback in {m(B['payback'])} years {A}.</li>
  <li>Today: five board decisions (slides 2 and 10).</li></ul></div>
</div>"""
SL.append(slide(1, "01 · Situation", "The pilot shows what sensor data can do; to scale it safely across ten plants, Buderus first needs one secure foundation", c1,
                sub="Labels: <b>case</b> = stated in the case description · <b>group</b> = our group's input, still to be confirmed · <b>assumption</b> = our own estimate; glossary in appendix A6"))

# 2 · management summary -------------------------------------------------------
short = [("Architecture", "one group data and AI platform, an OT-DMZ (secured bridge from office to plant network) per plant; machine control stays local"),
         ("Governance", "a Steering Group advises at each gate, the Board funds, the plant manager keeps a veto; Sales owns the extra volume"),
         ("Funding", f"{INV} from the approved budget: today tranche 1 (€{m(IY[0])}m); €{m(IY[1])}m and €{m(IY[2])}m only after gates 1 and 2"),
         ("Risk limits", "the Board sets the OT risk appetite and accepts its NIS2 duties now; AI advises, people decide"),
         ("People", "a central team plus a digital champion in every plant; operators co-design")]
c2 = f"""
<div class="kpis" style="margin-bottom:10px">
 <div class="kpi"><div class="v">{INV}</div><div class="l">investment in 3 tranches; €{m(IY[0])}m released today</div></div>
 <div class="kpi"><div class="v">€{m(D['full_runrate'])}m</div><div class="l">benefits per year from 2030 {A}</div></div>
 <div class="kpi"><div class="v">{m(B['payback'])} years</div><div class="l">payback; NPV €{m(B['npv5'])}m at 8%</div></div>
 <div class="kpi"><div class="v">120 lines</div><div class="l">in 10 plants connected by end 2029</div></div>
</div>
<div class="grid2 ms" style="grid-template-columns:1.05fr 1fr;gap:28px">
 <div><h3>Our answer in four points</h3><ol>
  <li><b>Why.</b> The bottleneck is not the AI model but the boundary between IT and OT: segmentation, integration and ownership.</li>
  <li><b>What.</b> Central what can be shared (platform, data model, OT-DMZ pattern, security standards); local what must keep running (machine control, the plant's production system, the plant manager's go/no-go).</li>
  <li><b>How.</b> A security baseline in all ten plants in 2027, then two batches behind gates in December 2027 and December 2028.</li>
  <li><b>Why not the alternatives.</b> Rolling the pilot out everywhere now turns one pilot into 120 risks on flat networks; letting each plant choose gives ten platforms and no reusable models.</li></ol></div>
 <div><h3>Five decisions we ask today</h3><ul class="dl">{''.join(f'<li><span>{i}</span><span><b>{a}:</b> {b}</span></li>' for i, (a, b) in enumerate(short, 1))}</ul></div>
</div>
<div class="next"><b>Next steps:</b> January, Steering Group and baselines in all ten plants · March, plant managers' go/no-go for batch 1 · Q3 2027, batch 1 live · December 2027, gate 1</div>"""
SL.append(slide(2, "02 · Management summary", f"We ask five decisions that release {INV} in three tranches: a security baseline in all ten plants first, then scale per batch after proof", c2,
                sub="Our answer to the CEO's question, the numbers and what the Board decides today; every point is worked out on slides 3–10"))

# 3 · business case -------------------------------------------------------------
sens = [("Base case", "basis"), ("Cautious (OEE +3, 50%)", "voorzichtig"), ("25% instead of 60% sellable", "verkoopbaar_25"),
        ("0% sellable", "verkoopbaar_0"), ("Rollout 1 year later", "vertraging_1jr")]
c3 = f"""
<div class="kpis">
 <div class="kpi"><div class="v">{INV}</div><div class="l">investment, 3 tranches: €{m(IY[0])}m / {m(IY[1])}m / {m(IY[2])}m</div></div>
 <div class="kpi"><div class="v">€{m(D['full_runrate'])}m</div><div class="l">benefits per year from 2030 (assumptions)</div></div>
 <div class="kpi"><div class="v">{m(B['payback'])} years</div><div class="l">payback</div></div>
 <div class="kpi"><div class="v">€{m(B['npv5'])}m</div><div class="l">NPV 2027–2031 at 8%</div></div>
</div>
<div class="grid2" style="grid-template-columns:1fr 1.05fr;gap:28px">
 <div><div style="font-size:19px;font-weight:600;margin-bottom:2px">Net cash flow per year, €m</div>{cashflow_chart(540, 240, 17)}</div>
 <div><table style="font-size:20px"><tr><th>Sensitivity</th><th class="n">Payback</th><th class="n">NPV 5 yrs</th></tr>
 {''.join(f'<tr class="{"key" if k=="basis" else ""}"><td>{a}</td><td class="n">{yrs(S[k]["payback"])}</td><td class="n">{m(S[k]["npv5"])}</td></tr>' for a,k in sens)}</table>
 <div class="flag" style="margin-top:8px;font-size:15.5px;line-height:1.3"><b>How the €{m(D['full_runrate'])}m is built (assumptions; the case gives no pilot figures):</b> OEE from {OEE_B}% to {OEE_T}% adds {D['oee']['capacity']*100:.1f}% capacity; 60% of it sold at 47% margin = €{m(LV['output'])}m. Plus maintenance €{m(LV['onderhoud'])}m, scrap €{m(LV['kwaliteit'])}m, energy €{m(LV['energie'])}m. Net cash out if we stop at gate 1: €{m(ST['exposure'])}m; the security baseline stays.</div></div>
</div>"""
SL.append(slide(3, "03 · Business case & opportunities", f"{INV} pays back in {m(B['payback'])} years, but only if Sales actually sells the extra volume", c3,
                sub="Business case V7, €m, 2027–2031, NPV at 8%; cash flow includes running costs (€5.1m in 2027, €9.4m a year from 2030); all benefits are assumptions"))

# 4 · use cases ---------------------------------------------------------------------
c4 = f"""
<div class="grid2" style="grid-template-columns:1.1fr 1fr;gap:32px">
 <div><table><tr><th>Use case</th><th>Live</th><th class="n">€m/year</th></tr>
  <tr><td>Predictive maintenance</td><td>Q3 2027</td><td class="n">{m(UC['Predictive maintenance'])}</td></tr>
  <tr><td>Live OEE per line</td><td>Q3 2027</td><td class="n">{m(UC['Live OEE per line'])}</td></tr>
  <tr><td>AI quality inspection</td><td>2028</td><td class="n">{m(UC['AI quality inspection'])}</td></tr>
  <tr><td>AI energy optimisation</td><td>2029</td><td class="n">{m(UC['AI energy optimisation'])}</td></tr>
  <tr class="key"><td>Total at full rollout</td><td></td><td class="n">{m(D['full_runrate'])}</td></tr></table>
  <p class="src" style="margin-top:4px">Predictive maintenance = €{m(LV['onderhoud'])}m lower maintenance + €{m(UC['Predictive maintenance'] - LV['onderhoud'])}m margin on extra output (higher availability); live OEE is all margin on extra output (higher performance).</p>
  <p class="b" style="margin-top:12px;font-size:21px"><b>One OEE definition:</b> availability × performance × quality over planned time. <b>AI Canvas:</b> the AI predicts, the planner confirms, Maximo creates the work order.</p></div>
 <div><div style="font-size:22px;font-weight:600;margin-bottom:8px">Gartner trends 2026: our top 3</div>
  <ul class="b" style="font-size:21.5px">
   <li><b>Physical AI</b>: condition monitoring now; automatic action only along the AI autonomy table (A5)</li>
   <li><b>AI Security Platforms</b>: secure the models on 120 lines; adds to OT segmentation</li>
   <li><b>Domain-Specific Language Models</b>: maintenance knowledge for technicians, never for machine control</li></ul>
  <p class="src">Selected from ten trends (Gartner, 2025); the reasoning per trend is in appendix C of the paper.</p></div>
</div>"""
SL.append(slide(4, "03 · Business case & opportunities", f"Predictive maintenance (€{m(UC['Predictive maintenance'])}m) and live OEE (€{m(UC['Live OEE per line'])}m) carry the case and go live first, in Q3 2027", c4,
                sub="Benefits per year at full rollout, per use case; on the right the three Gartner 2026 trends we choose for these use cases"))

# 5 · governance ---------------------------------------------------------------------
c5 = f"""
<div style="font-size:19px">{gate_diagram()}</div>
<div class="grid2" style="margin-top:12px;gap:24px;grid-template-columns:1fr 1.2fr">
 <div class="b" style="font-size:21px;line-height:1.34"><b>Mandates.</b> The Board sets the risk appetite and accepts the NIS2 duties now. Sales owns the extra volume, the business owner owns the cost benefits; Finance validates. The Architecture &amp; Security Board (A&amp;SB) decides on exceptions, after the Chief Information Security Officer (CISO) agrees.</div>
 <table style="font-size:17.5px;line-height:1.18"><tr><th style="padding:4px 8px">Escalation</th><th style="padding:4px 8px">Route</th></tr>
  <tr><td>Risk in a plant</td><td>plant manager pauses, OT investigates</td></tr>
  <tr><td>Security &gt; appetite</td><td>CISO blocks → Steering Group → Board</td></tr>
  <tr><td>Benefits or budget</td><td>Steering Group; outside the tranche → Board</td></tr>
  <tr><td>OT incident</td><td>plant isolates; CISO leads; NIS2 report 24 h / 72 h / 1 month</td></tr></table>
</div>"""
SL.append(slide(5, "04 · IT governance, risk & compliance", "Each tranche is released only after a gate on value, risk and readiness; the plant keeps a veto", c5, h1cls="one",
                sub="Decision route per gate, mandates and escalation lines between Operations, Sales, Finance, IT, OT and Security"))

# 6 · risk ------------------------------------------------------------------------------
rk = [("Segmentation", "Monitoring and an OT-DMZ in all 10 plants (2027); zones per line", "Managed Security (APO13)"),
      ("Remote access", "Central jump host (one logged supplier entry), firewall per plant; OEM tested, then its tunnel closed", "Managed Vendors (APO10)"),
      ("Patch, change, XP", "XP lines in their own cell in 2027; migration 2029", "Managed IT Changes (BAI06)"),
      ("From IT to OT", "Signed, tested offline, the edge pulls, always reversible", "Managed IT Change Acceptance and Transitioning (BAI07)"),
      ("Incident and recovery", "Offline backups, recovery test, tabletop with the Board (Q3 2027)", "Managed Service Requests and Incidents (DSS02), Managed Continuity (DSS04)"),
      ("NIS2", "Applies now: precautionary registration; report within 24 h / 72 h / 1 month", "Managed Compliance With External Requirements (MEA03)")]
exp_cols = [0, 2, 4]
c6 = ('<div class="grid2" style="grid-template-columns:1.45fr 1fr;gap:24px"><div>'
      '<table style="font-size:16px;line-height:1.18"><tr><th>Risk</th><th>Measure</th><th>COBIT 2019</th></tr>' +
      "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rk) + "</table></div><div>"
      '<div style="font-size:20px;font-weight:600;margin-bottom:6px">Likelihood / impact of a cyber attack via the IT/OT boundary</div>'
      '<table style="font-size:18.5px"><tr><th>Plants</th>' + "".join(f"<th>{EXPOSURE_COLS[i]}</th>" for i in exp_cols) + "</tr>" +
      "".join(f"<tr><td>{n}</td>" + "".join(f'<td style="background:{LEVEL_COLOR[vs[i].split(" /")[0]]}">{vs[i]}</td>' for i in exp_cols) + "</tr>"
              for n, vs in EXPOSURE) + "</table>"
      '<p class="b" style="font-size:19.5px;margin-top:10px">After 2027 no plant is still high/high. Impact drops to medium once zones per line, tested recovery and the XP migration are in place (end 2029).</p></div></div>')
SL.append(slide(6, "04 · IT governance, risk & compliance", "The security baseline takes every plant out of high/high in 2027 and brings the cyber risk to low/medium by end 2029", c6,
                sub="Six key risk areas (from the case, plus NIS2), each with a measure and a COBIT 2019 objective; on the right the likelihood/impact of an attack via the IT/OT boundary"))

# 7 · architecture ------------------------------------------------------------------------
c7 = f"""
<div style="font-size:19.5px">{arch_compare()}</div>
<div class="key" style="font-size:19px;padding:8px 16px;margin-top:12px"><b>Hybrid and federated.</b> Cloud-only fails on continuity; each plant on its own fails on scale. Everything from IT to OT is signed and tested offline; the edge pulls, and every change can be rolled back.</div>"""
SL.append(slide(7, "05 · Future state architecture & IT org design", "An OT-DMZ in every plant closes the gap between IT and OT: machine control stays local, data and AI go central", c7,
                h1cls="one", sub="Architecture per ISA-95 level: today (the group's inventory) and the target for 2029, hybrid and federated"))

# 8 · people --------------------------------------------------------------------------------
c8 = """
<div class="grid3" style="margin-bottom:20px">
 <div class="card"><h3>Build</h3><p>OT/IT integration, OT security, data engineering and product ownership from Operations.</p></div>
 <div class="card"><h3>Buy</h3><p>Platform, cloud and edge, sensors and cameras, standard training.</p></div>
 <div class="card"><h3>Borrow</h3><p>AI specialists and an implementation partner, with mandatory knowledge transfer.</p></div>
</div>
<div class="grid2" style="gap:32px">
 <ul class="b"><li><b>Central:</b> one release train "Digital Operations" with product teams per use case and platform teams; a central data and AI team.</li>
  <li><b>Per plant:</b> a digital champion and a dedicated OT engineer; the plant manager owns adoption.</li></ul>
 <ul class="b"><li><b>Learning path:</b> 2027 assess, train OT engineers on the security baseline, co-design, NIS2 training for the Board; 2028 training per batch; 2029 embed in HR.</li>
  <li><b>Talent:</b> a career path from technician to OT/IT integrator, rotation between plant and Group IT.</li></ul>
</div>"""
SL.append(slide(8, "05 · Future state architecture & IT org design", "A central team plus a champion in every plant closes the skills gap; what touches the machines, we build ourselves", c8,
                sub="Build, buy or borrow per skill; organisation and learning path 2027–2029"))

# 9 · roadmap ---------------------------------------------------------------------------------
SL.append(slide(9, "06 · Program structure & roadmap", "First the security baseline in ten plants; 7 plants and 18 legacy lines follow only after gate 1 and gate 2",
                f'<div style="font-size:13.2px">{roadmap_diagram()}</div>', h1cls="one",
                sub="Five workstreams and the quarterly rollout plan, run with SAFe as management chose (case); gates Dec 2027 and Dec 2028"))

# 10 · decisions and next steps ------------------------------------------------------------------
c10 = f"""
<div class="strip sm"><div><b>Change:</b> operators co-design; adoption is a gate criterion</div>
 <div><b>January:</b> Steering Group with Sales, risk appetite, baselines</div>
 <div><b>February:</b> platform choice; central jump host live; supplier tunnels close one by one after a test, all by end Q3</div>
 <div><b>March:</b> PI planning, XP isolation plan, go/no-go batch 1</div></div>
{dec.replace('class="dec"', 'class="dec tight"')}"""
SL.append(slide(10, "07 · Board decisions & next steps", "With five decisions today, the security baseline starts in January and batch 1 is ready for go/no-go in March", c10,
                sub="The five decisions in full and the first hundred days"))

# Appendices A1–A5 ---------------------------------------------------------------------------------
WORD = {2: "two", 5: "five", 6: "six", 8: "eight", 10: "ten", 12: "twelve", 14: "fourteen", 16: "sixteen"}
a1 = ('<table class="ap" style="font-size:13.6px;line-height:1.2"><tr><th style="width:3%">#</th><th style="width:36%">Source</th><th style="width:44%">Used for</th><th>Where</th></tr>' +
      "".join(f'<tr><td>{i}</td><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for i, (a, b, c) in enumerate(SOURCES, 1)) + "</table>")
SL.append(slide("A1", "Appendix · Sources and rationale",
                f"{WORD[len(SOURCES)].capitalize()} public sources back the benchmarks and the legal duties; none of them is a Buderus pilot figure", a1,
                sub="Source, what we use it for and where to find it; full APA list in appendix I of the PoV", h1cls="one"))

a2 = ('<table class="ap" style="font-size:13.6px"><tr><th style="width:24%">Assumption</th><th style="width:9%">Label</th><th>Basis</th></tr>' +
      "".join(f'<tr><td><b>{a}</b></td><td><span class="tg{" g" if b == "group" else ""}">{b}</span></td><td>{c}</td></tr>' for a, b, c in BASIS) + "</table>"
      f'<div class="flag" style="margin-top:6px;font-size:15px;padding:5px 14px">Most sensitive assumption: the sellable share. 60% gives a payback of {m(B["payback"])} years, 25% {yrs(S["verkoopbaar_25"]["payback"])}, 0% {yrs(S["verkoopbaar_0"]["payback"])}.</div>')
SL.append(slide("A2", "Appendix · Business case assumptions",
                f"The benefits rest on {WORD[len(BASIS)]} labelled assumptions; the sellable share of the extra output decides whether the case pays", a2,
                sub="Business case V7: every assumption with its label and basis; the sources are listed in appendix A1", h1cls="one"))

g1, g2 = GATES
ul = lambda xs: "<ul style='margin:0;padding-left:18px'>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
a3 = (f'<table class="ap" style="font-size:15px;line-height:1.22"><tr><th style="width:12%"></th><th>{g1["gate"]} · {g1["when"]} · {g1["releases"]} €{m(g1["amount"])}m</th>'
      f'<th>{g2["gate"]} · {g2["when"]} · {g2["releases"]} €{m(g2["amount"])}m</th></tr>' +
      "".join(f'<tr><td><b>{k.capitalize()}</b></td><td>{ul(g1[k])}</td><td>{ul(g2[k])}</td></tr>' for k in ("value", "risk", "readiness")) + "</table>")
SL.append(slide("A3", "Appendix · Gate criteria (decision 3)",
                f"Gates 1 and 2 test measurable thresholds; without proof the tranche of €{m(g1['amount'])}m or €{m(g2['amount'])}m stays closed", a3,
                sub="Value (Finance, Sales), risk (CISO, OT) and readiness (plant manager) per gate; the targets are a proposal for the Board to set", h1cls="one"))

n_hi = sum(1 for r in RISKS if r[3] == "high")
a4 = ('<table class="ap" style="font-size:13.6px"><tr><th>#</th><th>Risk</th><th>Likelihood</th><th>Impact</th><th>Measure</th><th>COBIT 2019</th></tr>' +
      "".join(f'<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in RISKS) + "</table>")
SL.append(slide("A4", "Appendix · Risk matrix and COBIT 2019",
                f"Ten programme risks each have a measure and a COBIT 2019 objective; {WORD[n_hi]} have a high impact", a4,
                sub="Likelihood and impact: the group's assessment before measures; objectives named as in the ISACA core model", h1cls="one"))

a5 = ('<table class="ap" style="font-size:14.5px"><tr><th>AI action</th><th>Category now</th><th>Who decides and acts</th><th>To category B?</th></tr>' +
      "".join(f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in AI_ROWS) + "</table>"
      '<p style="font-size:15.5px;line-height:1.35;margin:10px 0 0"><b>Route to B.</b> The AI never writes to the PLC itself: OT builds a fixed PLC function with hard limits; '
      'the AI only gives a release signal through one monitored write connection. Only reversible actions, never on safety systems, after at least three months of evidence in A. '
      'Safety, OT change and the CISO give binding approval; the plant manager then decides per line at go-live.</p>')
SL.append(slide("A5", "Appendix · AI autonomy (decision 4)",
                "AI advises in every use case; only rejecting products and switching energy may become automatic after proof, through a fixed PLC function", a5,
                sub="Category per use case and the conditions for automatic action; the same table as in the paper, §5", h1cls="one"))

half = (len(GLOSSARY) + 1) // 2
gl = lambda rows: ('<table class="ap gl" style="font-size:12.2px;line-height:1.12"><tr><th style="width:22%">Term</th><th>Meaning</th></tr>' +
                   "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in rows) + "</table>")
a6 = f'<div class="grid2" style="gap:20px">{gl(GLOSSARY[:half])}{gl(GLOSSARY[half:])}</div>'
SL.append(slide("A6", "Appendix · Glossary",
                "Every abbreviation and technical term in this deck, explained in one line for readers without an IT/OT background", a6,
                sub="In order of first use, roughly; the same glossary is appendix J of the paper", h1cls="one"))

html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=1280">
<title>Buderus board deck</title><style>{CSS}</style></head><body>{''.join(s['html'] for s in SL)}</body></html>"""
out = os.path.join(EXPORTS, "buderus-board-deck.html")
open(out, "w", encoding="utf-8").write(html)
render_pdf(out, os.path.join(EXPORTS, "buderus-board-deck.pdf"))
img_dir = os.path.join(EXPORTS, "build", "deck")
os.makedirs(img_dir, exist_ok=True)
for f_ in os.listdir(img_dir):
    os.remove(os.path.join(img_dir, f_))
screenshot_pages(out, os.path.join(img_dir, "slide"), 1280, 720)

# pptx: one picture per slide, no speaker notes (round 4)
from pptx import Presentation  # noqa: E402
from pptx.util import Emu  # noqa: E402
prs = Presentation()
prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)
for i, s in enumerate(SL, 1):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    sl.shapes.add_picture(os.path.join(img_dir, f"slide-{i:02d}.png"), 0, 0, prs.slide_width, prs.slide_height)
prs.save(os.path.join(EXPORTS, "buderus-board-deck.pptx"))
import pypdf  # noqa: E402
print("slides:", len(pypdf.PdfReader(os.path.join(EXPORTS, "buderus-board-deck.pdf")).pages))
