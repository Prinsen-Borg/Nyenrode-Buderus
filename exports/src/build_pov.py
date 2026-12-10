# Round 4 (model V7, English). Builds exports/buderus-point-of-view.html and .pdf (A4). Cover + body 6-8 pages + appendix.
# Run from anywhere: python3 exports/src/build_pov.py
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (MODEL, FONTFACE, TOKENS, DIAGRAM_CSS, EXPORTS, m, arch_diagram, roadmap_diagram,  # noqa: E402
                    gate_diagram, cashflow_chart, besluiten_html, render_pdf, ai_table, AI_RULE, exposure_table, RISKS,
                    UC, BASIS, GATES, GATE_OUTCOMES, INVEST_LINES, INCIDENT_NOTE, LABEL, GLOSSARY)

D = MODEL
B = D["base"]
S = D["sensitivity"]

CSS = FONTFACE.replace("FONTS", "assets/fonts") + TOKENS + DIAGRAM_CSS + """
@page{size:A4;margin:18mm 19mm 17mm 19mm;@bottom-right{content:counter(page)}}
html,body{margin:0;background:#fff}
body{font-family:"IBM Plex Sans",Arial,sans-serif;font-size:10pt;line-height:1.5;color:var(--text-primary);-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1{font-weight:300;font-size:22pt;line-height:1.15;margin:0 0 3mm}
h2{font-weight:600;font-size:13pt;margin:6mm 0 2mm;line-height:1.25}
h2 .no{color:var(--interactive);margin-right:2mm}
h3{font-weight:600;font-size:10.5pt;margin:4mm 0 1mm}
p{margin:0 0 2.4mm}
.eyebrow{font-size:8pt;letter-spacing:.08em;text-transform:uppercase;color:var(--text-secondary)}
.meta{font-size:8.5pt;color:var(--text-secondary);border-top:1px solid var(--border);border-bottom:1px solid var(--border);padding:1.5mm 0;margin:3mm 0 4mm;display:flex;justify-content:space-between}
.thesis{background:var(--blue-10);border-left:3px solid var(--interactive);padding:3mm 4mm;margin:3mm 0 4mm;font-size:10.5pt}
.flag{background:var(--flag-bg);border-left:3px solid var(--flag);padding:2mm 3.5mm;font-size:9pt;margin:2mm 0 3mm}
table{width:100%;border-collapse:collapse;font-size:8.7pt;margin:1.5mm 0 3mm;line-height:1.35}
th{background:var(--layer-2);text-align:left;font-weight:600;padding:1.1mm 2mm}
td{padding:1mm 2mm;border-bottom:1px solid var(--border);vertical-align:top}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
tr.tot td{font-weight:600;border-top:1px solid var(--border-strong)}
figure{margin:3mm 0 4mm;break-inside:avoid}
figcaption{font-size:8.3pt;color:var(--text-secondary);margin-top:1.5mm}
.fig-arch{font-size:9.6pt} .fig-rm{font-size:7pt} .fig-gate{font-size:9.4pt}
ol.dec{margin:1mm 0 3mm;padding:0;list-style:none;counter-reset:d}
ol.dec li{counter-increment:d;display:grid;grid-template-columns:7mm 1fr;padding:1.4mm 0;border-bottom:1px solid var(--border);font-size:9.6pt}
ol.dec li::before{content:counter(d);color:var(--interactive);font-weight:600}
.cite{color:var(--text-secondary)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:6mm}
.brk{break-before:page}
.cover{height:257mm;display:flex;flex-direction:column;break-after:page;position:relative}
.cover .band{background:var(--blue-80);color:#fff;margin:0 -19mm;padding:30mm 19mm 14mm}
.cover .band .k{font-size:9pt;letter-spacing:.1em;text-transform:uppercase;color:var(--blue-20)}
.cover .band h1{font-size:30pt;font-weight:300;line-height:1.1;margin:5mm 0 4mm;color:#fff}
.cover .band p{font-size:13pt;line-height:1.4;margin:0;color:#fff;max-width:150mm}
.cover .grid{display:grid;grid-template-columns:38mm 1fr;gap:2.5mm 6mm;margin-top:14mm;font-size:10.5pt}
.cover .grid div:nth-child(odd){color:var(--text-secondary);font-size:9pt;text-transform:uppercase;letter-spacing:.06em;padding-top:.6mm}
.cover .foot{margin-top:auto;font-size:8.5pt;color:var(--text-secondary);border-top:1px solid var(--border);padding-top:2mm}
.appx h2{font-size:12pt}
.appx table{font-size:8.2pt}
.label{font-size:7.8pt;color:var(--text-secondary);white-space:nowrap}
.canvas{display:grid;grid-template-columns:repeat(5,1fr);grid-template-rows:auto auto auto;gap:1.2mm;font-size:7.9pt;line-height:1.3;margin:2mm 0 3mm}
.canvas div{border:1px solid var(--border);padding:1.5mm 2mm;background:#fff}
.canvas b{display:block;font-size:7.5pt;text-transform:uppercase;letter-spacing:.04em;color:var(--blue-70);margin-bottom:.8mm}
.bam{display:grid;grid-template-columns:16mm 1fr 1fr;gap:1.5mm;font-size:8.6pt;margin:2mm 0 3mm}
.bam .q{border:1px solid var(--border);padding:2mm 2.5mm} .bam .q b{display:block;color:var(--blue-70)}
.bam .ax{font-size:7.8pt;color:var(--text-secondary);display:flex;align-items:center;justify-content:center;writing-mode:vertical-rl;transform:rotate(180deg)}
.bam .axh{font-size:7.8pt;color:var(--text-secondary);text-align:center}
.tg{font-size:6.6pt;letter-spacing:.03em;text-transform:uppercase;color:var(--flag);background:var(--flag-bg);padding:0 .9mm;margin-left:.6mm;vertical-align:1.2pt;white-space:nowrap;font-weight:500}
.tg.c{color:var(--blue-80);background:var(--blue-10)} .tg.g{color:#525252;background:var(--layer)}
table.sm{font-size:8pt}
"""

dec = besluiten_html()
ST = D["stop_gate1"]
VZ = S["voorzichtig"]
IY = D["invest_year"]
OEE_T = round(D["oee"]["target"] * 100)
OEE_B = round(D["oee"]["base"] * 100)
OEE_PT = OEE_T - OEE_B
CAP = D["oee"]["capacity"]
TR = f"€{m(IY[0])}m / €{m(IY[1])}m / €{m(IY[2])}m"
LV = D["levers_full"]
INV = f"€{m(D['invest_total'])}m"

# Marks in the body: case = stated in the case; group = group input (working hypothesis); assumption = estimate with its basis in appendix H.
C = '<span class="tg c">case</span>'
G = '<span class="tg g">group</span>'
A = '<span class="tg">assumption</span>'


def pct(x, d=0):
    return f"{x*100:.{d}f}%"


def yrs(x):
    return "no payback within 8 years" if x is None else f"{m(x)} years"


# ----------------------------------------------------------------------------- COVER (outside the page count)
cover = f"""
<section class="cover">
<div class="band"><div class="k">Point of View · Case 3 · Digital transformation at Buderus</div>
<h1>One digital foundation, local control</h1>
<p>How Buderus should organise IT/OT governance so that data analytics, AI and IoT become a structural part of production and maintenance, with grip on safety, continuity and scalability</p></div>
<div class="grid">
<div>To</div><div>Bert Smit (CEO) and the Executive Board, with Hubert Zwiers (CFO); for information: Supervisory Board</div>
<div>From</div><div>Louw Fokker, CIO</div>
<div>Prepared by</div><div>Group 3 · Advanced IT Program no. 15 · Nyenrode Business University</div>
<div>For decision</div><div>Executive Board meeting of 16 December 2026: five decisions and {INV} in three tranches</div>
<div>Business case</div><div>Version 7 · payback {yrs(B['payback'])} · net present value 2027–2031 €{m(B['npv5'])}m at 8%</div>
</div>
<div class="foot">Fictional case for teaching purposes. Buderus, the people and all company data are fictional; public figures serve only as a plausibility check and are listed with their source in appendix I.</div>
</section>"""

# ----------------------------------------------------------------------------- BODY
body = f"""
<div class="eyebrow">Point of View · CIO · for decision at the Executive Board meeting of 16 December 2026</div>
<h1>One digital foundation, local control: first a secure baseline in every plant, then data, AI and IoT as a structural part of production and maintenance</h1>
<div class="meta"><span>To: Bert Smit (CEO) and the Executive Board, with Hubert Zwiers (CFO) · for information: Supervisory Board</span><span>From: Louw Fokker, CIO · Group 3</span></div>

<div class="thesis"><b>Our position.</b> Buderus standardises the digital foundation at group level: one data and AI platform, one way to connect plants securely and one way to steer the rollout. The plants apply that foundation within their own OT, safety and continuity limits: machine control stays local, and the plant manager keeps a go/no-go that no central decision overrides. We scale per plant and per use case, and only when value, technical fit and continuity have been proven. That is why 2027 is first the year of a security baseline in all ten plants; batch 1 goes live in the third quarter. For this we ask five decisions today and {INV} in three tranches, paid back in {yrs(B['payback'])}.</div>
<p>Labels in the text: <span class="tg c">case</span> is stated in the case, <span class="tg g">group</span> is group input that still needs confirmation, <span class="tg">assumption</span> is an estimate with its basis in appendix H. Abbreviations and technical terms are explained in the glossary, appendix J.</p>

<h3>Situation</h3>
<p>Buderus is a multinational in the energy sector with several production and assembly sites {C}; in this paper we work with ten plants and 120 production lines {G}. The energy transition and growth have raised demand, and with it the pressure on production efficiency, quality and operating cost {C}. The IT/OT landscape mixes legacy applications, industrial systems, sensors and local OT solutions {C}. A pilot at one plant used sensor data to monitor installations and products online. It showed the potential of predictive maintenance, higher availability and better quality {C}. The case gives no scope, duration or figures for the pilot, so we treat it as proof that the technology works, not yet as proof of value; every benefit in this paper is therefore an assumption. The Supervisory Board has already approved budget for IoT, AI/ML, data platforms and training, and management has chosen SAFe as the operating model for change {C}.</p>
<h3>Complication</h3>
<p>The pilot does not scale by itself. It was built as a stand-alone solution: sensor data from the plant's MES and a local time-series database sent to a separate cloud sandbox, outside any group standard and without a secured bridge between the office and plant networks {G}. OT systems are business-critical, not all equipment is easy to connect, and the plants are reluctant to accept changes that could affect production {C}. The group's inventory shows flat plant networks, suppliers with their own remote-access tunnels and 18 lines on Windows XP {G}; the OT baseline in 2027 must confirm this. Buderus also has a clear gap in data, AI and OT/IT integration skills {C}, and since August 2026 the NIS2 duties apply in the Netherlands. The CFO is interested but critical on investment, payback and risk {C}. The bottleneck is therefore not the AI model, but the boundary between IT and OT: segmentation, integration and ownership. That is the core tension of the case: how to standardise at group level without ignoring plant-specific OT constraints?</p>
<h3>Recommendation</h3>
<p>We answer the CEO's question (how should Buderus govern IT and OT so that data analytics, AI and IoT become a structural part of production and maintenance, with grip on safety, continuity and scalability?) with one clear cut: what can be shared is a group standard, what must keep running stays local. Concretely: a security baseline in all ten plants in 2027, batch 1 (the pilot plant and two more) live in Q3 2027, and two further batches only after gates in December 2027 and December 2028. The budget is already approved, so the question is not whether Buderus invests, but how and under which conditions. We therefore ask the Board for five decisions; today they release tranche 1 (€{m(IY[0])}m), and tranches 2 and 3 only after the gates.</p>

<h3>Five decisions we ask of the Board</h3>
{dec}

<h2><span class="no">1</span>Two obvious alternatives, and why we do not choose them</h2>
<p><b>"Roll the pilot out everywhere now."</b> That looks fast, but the pilot solution does not work without extra connections on lines with other PLCs or on legacy lines. More important: every connection on a flat network raises the chance that an attack or a fault travels from the office to the line. A group-wide rollout without an OT-DMZ turns one pilot into a hundred and twenty new risks, exactly what the plants are rightly wary of. <b>"Let each plant choose for itself."</b> That respects local OT, but yields ten platforms, ten OEE definitions and ten times the same integration cost, and a model trained on one line cannot be reused on the next. Letting plants choose protects continuity, but not value. Our position combines the strong side of both.</p>

<h2><span class="no">2</span>Business case: {INV}, a security baseline year first, paid back in {yrs(B['payback'])}</h2>
<p>The business case (version 7) counts value, not revenue. Four use cases on one platform deliver €{m(D['full_runrate'])}m a year at full rollout {A}: predictive maintenance €{m(UC['Predictive maintenance'])}m, live OEE €{m(UC['Live OEE per line'])}m, AI quality inspection €{m(UC['AI quality inspection'])}m and AI energy optimisation €{m(UC['AI energy optimisation'])}m. The largest item is extra sellable output: OEE rises from {OEE_B}% to {OEE_T}% {A}, worth {pct(CAP,1)} extra capacity, of which we consider 60% sellable {A} at a 47% gross margin {A}.</p>
<p><b>One OEE definition.</b> OEE is availability × performance × quality over planned production time; planned downtime does not count. The +{OEE_PT} points come from availability (predictive maintenance) and performance (live OEE). Less scrap counts only as saved scrap cost, so nothing is counted twice. In 2027 we measure the baseline with this definition in all ten plants; if it differs from 65%, the target moves with it, not the improvement.</p>
<div class="flag"><b>The case contains no pilot figures.</b> All benefits are assumptions. The OEE target of {OEE_T}% is ambitious: it is above the average of ≈ 67% in discrete manufacturing <span class="cite">(WorkTrek, 2025)</span>. We choose it because demand rises with the energy transition {C}, so extra capacity can be sold; for the same reason we consider 60% of the extra output sellable. In a cautious case (OEE +3 points, 50% sellable) the payback is {yrs(VZ['payback'])} and the five-year NPV €{m(VZ['npv5'])}m. The cost levers already sit at the top of public ranges <span class="cite">(Deloitte, 2024; International Energy Agency, 2025; Manufacturing Digital, n.d.)</span>. Batch 1 delivers the first measured values; gate 1 tests them.</div>
<p><b>Why a security baseline year first.</b> In 2027 we build passive OT monitoring in all ten plants, isolate the XP lines in their own cell, add an OT-DMZ in every plant, secure remote access, tested recovery and the NIS2 measures. This costs €{m(ST['security_baseline'])}m of tranche 1 (business case V7). In return the CFO gets that after 2027 no plant carries the highest cyber risk any more (§4), and that Buderus meets duties that in our view already apply. As an illustration, an own estimate: ten production days of downtime in one plant cost ≈ €{m(D['incident_illustration']['two_weeks_one_plant'])}m in margin {A}.</p>
<figure>{cashflow_chart()}<figcaption>Figure 1. Net cash flow per year in €m (before tax) and the cumulative position. Source: business case V7, appendix G.</figcaption></figure>
<table><tr><th>€m</th><th class="n">2027</th><th class="n">2028</th><th class="n">2029</th><th class="n">2030</th><th class="n">2031</th></tr>
<tr><td>Benefits</td>{''.join(f'<td class="n">{m(x)}</td>' for x in B['benefits'])}</tr>
<tr><td>Running costs</td>{''.join(f'<td class="n">{m(-x)}</td>' for x in B['run'])}</tr>
<tr><td>Investment (tranches)</td>{''.join(f'<td class="n">{m(-x)}</td>' for x in B['invest'])}</tr>
<tr class="tot"><td>Net cash flow</td>{''.join(f'<td class="n">{m(x)}</td>' for x in B['net'])}</tr></table>
<p><b>Sales sells the volume, or the case falls.</b> Extra capacity pays back only if the volume is sold. That is why Sales owns the extra volume and confirms the sellable share at every gate. If Sales sells 25% instead of 60% of the extra output, the payback becomes {yrs(S['verkoopbaar_25']['payback'])} and the five-year NPV €{m(S['verkoopbaar_25']['npv5'])}m; if Sales sells nothing extra, the investment does not pay back (five-year NPV €{m(S['verkoopbaar_0']['npv5'])}m). If OEE rises three instead of five points, it is {yrs(S['oee_3pt']['payback'])}; if the rollout slips a year, {yrs(S['vertraging_1jr']['payback'])}. In the downside scenario (25% sellable, a year later, costs +15%) it is {yrs(D['downside']['payback'])}. That is why the money hangs on gates: if the Board stops after gate 1, €{m(ST['exposure'])}m has been spent (downside €{m(ST['exposure_downside'])}m), the three batch 1 plants keep using predictive maintenance and live OEE, and the security baseline stays in all ten plants. The base-case five-year NPV is €{m(B['npv5'])}m at 8% <span class="cite">(KPMG, 2026)</span>. The criteria per gate are in appendix E.</p>

<h2><span class="no">3</span>Governance: the Steering Group advises, the Board funds, the plant keeps a veto</h2>
<p>The case asks for governance between Operations, Business, Finance, IT and OT, with clear decision-making, mandates and escalation lines. We separate the roles on purpose. The <b>Executive Board</b> sets the goals, the OT risk appetite and the investment frame, releases the next tranche at each gate and, as the management body, is accountable for the NIS2 measures. The <b>Digital Operations Steering Group</b>, with Operations, Sales, Finance, IT, OT, Security and the plants, prioritises use cases, watches value, risk and capacity, and advises the Board at every gate; it cannot override a plant's stop or a security block. We propose that the COO (the executive responsible for Operations) chairs it, with the CIO as vice-chair.</p>
<p><b>Sales</b> owns the extra volume; the <b>business owner</b> from Operations owns the cost benefits, the process change and adoption; <b>Finance</b> validates the measurement method and the realised benefits before each gate. <b>Group IT</b> builds and runs the platform and the standards. <b>OT/Engineering</b> signs off every connection and every change in OT and can pause a test. The <b>plant manager</b> gives a go/no-go before every test or go-live with production impact and leads the local incident response. The <b>CISO</b> can block a rollout if the residual risk exceeds the risk appetite and owns the incident process and the NIS2 reports. The <b>Architecture &amp; Security Board</b> (A&amp;SB) manages the group standards and decides on time-bound exceptions, but only after the CISO has confirmed the residual risk. The agile teams in the release train "Digital Operations" deliver; they take no investment or risk decisions.</p>
<figure class="fig-gate">{gate_diagram()}<figcaption>Figure 2. Who decides at gate 1 (December 2027) and gate 2 (December 2028). The plant manager and the CISO have their own stop mandate next to the Board's decision.</figcaption></figure>
<p>Escalation follows fixed lines. A risk in the plant: the plant manager pauses and OT investigates. A security risk above the risk appetite: the CISO blocks, then the Steering Group and, if needed, the Board. A deviation from a standard: no rollout until the A&amp;SB has decided. A deviation in benefits or budget: the Steering Group; outside the tranche, the Board. An OT incident: the plant isolates locally, the CISO leads, informs the COO and CIO at once and reports within the NIS2 deadlines (§4). If a plant cannot complete a step of the security baseline in time, only with a signed risk acceptance of at most six months with compensating measures.</p>

<h2><span class="no">4</span>Risks: the baseline first, then connect, and a COBIT owner for every risk</h2>
<p>The case asks for the main cybersecurity, privacy, OT and third-party risks with measures, linked to COBIT 2019 <span class="cite">(ISACA, 2018)</span>. COBIT decides who decides and who is accountable; IEC 62443 decides how we secure OT technically. Appendix D explains in one sentence per objective what it means for Buderus.</p>
<table class="sm"><tr><th>Topic</th><th>Measure</th><th>When</th><th>COBIT 2019</th></tr>
<tr><td>Network segmentation</td><td>Passive OT monitoring and an OT-DMZ in all ten plants; zones per line just before that line connects</td><td>2027; lines 2028</td><td>Managed Security (APO13), Managed Security Services (DSS05)</td></tr>
<tr><td>Remote access</td><td>Central, redundant jump host with MFA, personal temporary accounts and session recording; an access firewall per plant from Q2; tested with every supplier first, only then tunnels closed</td><td>H1 2027</td><td>Managed Vendors (APO10), Managed Security (APO13)</td></tr>
<tr><td>Machine and sensor integration</td><td>OT assessment before connecting; read-only through the edge; test per zone</td><td>every batch</td><td>Managed Requirements Definition (BAI02), Managed Configuration (BAI10)</td></tr>
<tr><td>Patch and change; XP</td><td>XP lines in their own cell in 2027; OT change procedure with a fallback plan; migration in 2029</td><td>2027, 2029</td><td>Managed IT Changes (BAI06), Managed Operations (DSS01)</td></tr>
<tr><td>From IT to OT</td><td>Models and patches signed, tested offline on a test rig, approved under OT change, pulled by the edge through the OT-DMZ, always reversible</td><td>from 2027</td><td>Managed IT Change Acceptance and Transitioning (BAI07), Managed IT Changes (BAI06)</td></tr>
<tr><td>Supplier dependency</td><td>Exit, data-export and support requirements in the platform review; OPC UA and MQTT</td><td>Q1 2027</td><td>Managed Vendors (APO10), Managed Risk (APO12)</td></tr>
<tr><td>Data integrity</td><td>Lineage, time stamps, quality rules, model monitoring; alert accuracy as a gate criterion</td><td>from 2027</td><td>Managed Data (APO14), Managed System of Internal Control (MEA02)</td></tr>
<tr><td>Incident and recovery</td><td>Offline backups of PLC and SCADA configurations, recovery tested per line class, fixed incident process, tabletop with the Board</td><td>2027, then yearly</td><td>Managed Service Requests and Incidents (DSS02), Managed Continuity (DSS04)</td></tr>
<tr><td>Production continuity</td><td>Machine control and MES local; the edge buffers; plant manager's go/no-go</td><td>every batch</td><td>Ensured Risk Optimization (EDM03), Managed Continuity (DSS04)</td></tr>
<tr><td>Privacy</td><td>Privacy check before data goes to the cloud; data minimisation, role-based access</td><td>before platform go-live</td><td>Managed Data (APO14), Managed Compliance With External Requirements (MEA03)</td></tr></table>
<p><b>Exposure per plant.</b> The largest risk is an attack via the IT/OT boundary. The table shows how likelihood and impact fall per plant group. After 2027 no plant is still high/high, provided the OT-DMZs of the seven next plants are live by end 2027 and all XP cells are isolated. Segmentation mainly lowers the likelihood first. The impact drops to medium only once the mitigating measures are in place: zones per line (2028), tested recovery within the recovery time and the migration of the XP lines (2029). That is why incident response and recovery belong to the baseline.</p>
{exposure_table('sm')}
<p><b>Incident response.</b> Detection through OT monitoring and the SOC; the plant isolates the cell or plant and switches to manual operation; the CISO leads; recovery within the recovery time per line class, proposed at 8 hours for bottleneck lines, 24 hours for standard lines and 48 hours for XP lines {A}. In the third quarter of 2027, before gate 1, plant management, OT, the CISO and the Board rehearse a ransomware scenario.</p>
<p><b>NIS2 is already a duty.</b> In the Netherlands the Cyber Security Act (Cyberbeveiligingswet) applies since 15 August 2026 <span class="cite">(Government of the Netherlands, 2026)</span>. We assume that Buderus falls under it as an "important entity" {A}: large manufacturers of electrical equipment and machinery fall under annex II <span class="cite">(European Union, 2022, annex II and art. 3; Eversheds Sutherland, 2024)</span>. We therefore act as if the duty applies today: in January the Board accepts its management duties, Buderus registers as a precaution and the reporting process is in place (24 hours, 72 hours, one month, to the CSIRT) <span class="cite">(European Union, 2022, art. 23; ENISA, n.d.)</span>. A legal check in the first quarter confirms the category, important or essential. The measures of article 21 (incident handling, continuity, supply chain, MFA) are part of the 2027 security baseline; the Board approves them and follows training (article 20). So a large part of the €{m(ST['security_baseline'])}m is not AI cost, but compliance that is needed anyway.</p>
<p>The Board should know three residual risks. XP systems stay unpatchable until they are replaced; isolation reduces the risk but does not remove it. Gate 1 rests on three to five months of measured data from batch 1. And 2027 asks a lot of scarce OT engineers and suppliers in ten plants at once; we contract that capacity in the first quarter.</p>

<h2><span class="no">5</span>Architecture: hybrid and federated, with the runway always one batch ahead</h2>
<p>The case asks for an explicit choice between edge, cloud or hybrid processing and for the IoT/data/AI platform. We choose <b>hybrid and federated</b>. Fully central in the cloud fails on continuity: if the connection drops, production is hit. Fully local per plant fails on scale: ten builds, no shared models. Hybrid puts central what can be shared (data, models, standards) and local what must keep running (machine control, MES, edge).</p>
<figure class="fig-arch">{arch_diagram()}<figcaption>Figure 3. Target architecture along the ISA-95/Purdue levels. Data goes up through the OT-DMZ; the edge pulls approved models; advice goes to the cockpit and Maximo. The only write connection to machine control is the one for category B (table below).</figcaption></figure>
<p>The group platform has five building blocks: ingest via MQTT, a lakehouse with time series, a common data model along ISA-95 with the OEE definition, MLOps with signed models, and an OEE cockpit. We choose the product in the first quarter of 2027 after a review on security, support, lifetime, data export and exit. Group standards are the platform and data model, the OT-DMZ pattern, the edge reference stack, OPC UA and MQTT, the MES template, remote access through the jump host, and MLOps. The plant chooses the PLC and SCADA brand, the sensors per line, maintenance windows, the local MES configuration, the order of lines and the go/no-go. The Business Activity Model supports this cut (appendix B).</p>
<p>In SAFe the <b>architectural runway</b> is the technical foundation that is ready before use cases are built on it <span class="cite">(Scaled Agile, n.d.)</span>. Rule: the runway for batch N+1 is finished while batch N rolls out. In the first half of 2027 come the starter platform, the data model, MLOps, the minimal Maximo link and the OT-DMZ in the three batch 1 plants. In the second half, while batch 1 goes live, the OT-DMZs in the seven next plants follow, plus the design of the MES template and segmentation.</p>
<p><b>How far AI goes.</b> One table, the same in this paper and in the presentation.</p>
{ai_table('sm')}
<p style="font-size:8.8pt">{AI_RULE}</p>

<h2><span class="no">6</span>Process and OT impact: maintenance moves from calendar to condition</h2>
<p>The largest process change is in maintenance. Technicians now work with fixed intervals and react to breakdowns; soon the system flags deviations days ahead and a person decides whether and when to intervene. The sequence is fixed: the edge reads sensor data read-only and flags (1); the model estimates the failure risk (2); the alert appears in the maintenance cockpit (3); the maintenance planner confirms or rejects (4); a confirmed alert becomes a work request in Maximo, which the planner turns into a work order (5); the technician carries it out in a planned window (6); the completion goes back to the platform as learning data (7). The Maximo link runs system to system at office level, with no path to OT, and therefore comes for batch 1 as early as 2027. According to the inventory the pilot plant does not have Maximo yet {G}; there the planner enters the work request in the plant's own maintenance system until the plant is connected.</p>
<table class="sm"><tr><th>Process</th><th>From</th><th>To</th><th>OT impact</th></tr>
<tr><td>Maintenance</td><td>Fixed intervals, after breakdown</td><td>On condition; planner decides on advice</td><td>Sensors read-only; no intervention in machine control</td></tr>
<tr><td>Production control</td><td>OEE measured differently per plant</td><td>One OEE definition, live per line</td><td>Edge and local MES; connection in a maintenance window</td></tr>
<tr><td>Quality</td><td>End-of-line check, complaints afterwards</td><td>AI camera at the station</td><td>Vision edge in its own zone; operator decides</td></tr>
<tr><td>Energy</td><td>Invoice per plant</td><td>Metering and advice per line</td><td>Sub-meters; only non-production loads automatic, and only after go-live per line</td></tr>
<tr><td>Supplier access</td><td>OEMs' own tunnels</td><td>One jump host, temporary, logged</td><td>OEM contracts to be amended</td></tr></table>
<p>What if it goes wrong? The planner marks a wrong alert as a false positive; that improves the model. If the connection drops, production keeps running, the edge buffers the data and there is temporarily no advice. With an unexpected machine condition the existing safety procedures stay leading.</p>

<h2><span class="no">7</span>People: measure first, then build, with a champion in every plant</h2>
<p>The case names a clear gap in data, analytics, AI and OT/IT integration skills {C}. How large it is per role we estimate now {A} and measure in 2027. We <b>build</b> in-house what touches the machines: OT/IT integration, OT security, data engineering and product ownership from Operations. We <b>buy</b> the platform, the sensors and standard training. We <b>borrow</b> AI specialists and an implementation partner, with knowledge transfer as a condition. The operating model is a central data and AI team in the release train "Digital Operations" plus, in every plant, a digital champion and a dedicated OT engineer. Talent management gets a career path from technician to OT/IT integrator, rotation between plants and Group IT, and certification that moves with the gates.</p>
<p>The learning path follows the roadmap. In 2027 we assess skills in all ten plants, train the OT engineers on the security baseline, appoint the champions, let operators and technicians of batch 1 co-design the alerts, and the Board follows the NIS2 training and the tabletop. In 2028 every batch trains before go-live. In 2029 learning moves into the normal HR cycle. <b>Change management:</b> the reluctance in the plants is about production continuity, and rightly so. Our answer is that continuity is built in, not promised: machine control and MES stay local, the edge buffers, AI advises and the plant manager has a go/no-go that nobody overrides. Adoption per plant is a gate criterion.</p>

<h2><span class="no">8</span>Roadmap and next steps: a foundation year, three batches, two gates</h2>
<figure class="fig-rm">{roadmap_diagram()}<figcaption>Figure 4. Programme structure and roadmap 2027–2029: five workstreams per year, with the rollout plan per quarter. 2027 builds the security baseline in all ten plants and brings batch 1 live; then two batches behind gates, each with a quarter of buffer. Target: OEE from {OEE_B}% to {OEE_T}% {A} and €{m(D['full_runrate'])}m of benefits a year from 2030.</figcaption></figure>
<p>Delivery runs through SAFe, the operating model management has chosen {C}: one release train "Digital Operations" with product teams per use case, in which Operations, OT, data and IT work together, and platform teams for edge, data and AI, OT security and integration.</p>
<p><b>The first hundred days.</b> In January we set up the Steering Group, with Sales; the Board sets the OT risk appetite and accepts the NIS2 duties, and Buderus registers as a precaution. In January the OT baseline, the OEE baseline and passive monitoring start in all ten plants, together with the NIS2 reporting process and the legal check. In February we choose the platform and the central jump host is in place; every plant gets an access firewall in the first half year. A supplier's tunnel closes only after a test with that supplier, everywhere before the end of Q3. In March follow the first PI planning, the privacy check, the XP isolation plan and the go/no-go for batch 1.</p>
<p>We ask the Board for the five decisions today. With them Buderus does not start with a leap, but with a secure baseline and a batch that has to prove itself, and the Board keeps its hand on the tap at every step.</p>
"""

# ----------------------------------------------------------------------------- APPENDIX
inv_rows = "".join(f'<tr><td>{name}</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in l["years"]) + f'<td class="n">{m(l["total"])}</td><td class="label">{LABEL[l["label"]]}</td></tr>' for name, l in zip(INVEST_LINES, D["invest_lines"]))
inv_rows += '<tr class="tot"><td>Total (= tranches)</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in D["invest_year"]) + f'<td class="n">{m(D["invest_total"])}</td><td></td></tr>'
pl_rows = "".join(f'<tr><td>{p["year"]}</td><td class="n">{m(p["benefits"])}</td><td class="n">{m(p["run"])}</td><td class="n">{m(p["ebitda"])}</td><td class="n">{m(p["depr"])}</td><td class="n">{m(p["ebit"])}</td></tr>' for p in D["pl"])
SENS_LIST = [("Base case", "basis"), ("Cautious case (OEE +3 points, 50% sellable)", "voorzichtig"),
             ("25% instead of 60% sellable", "verkoopbaar_25"), ("0% sellable", "verkoopbaar_0"), ("OEE +3 instead of +5 points", "oee_3pt"),
             ("Rollout 1 year later", "vertraging_1jr"), ("Costs 25% higher", "kosten_plus_25")]
jt = lambda x: "> 8 years" if x is None else f"{m(x)} years"
sens_rows = "".join(f'<tr><td>{a}</td><td class="n">{jt(S[k]["payback"])}</td><td class="n">{m(S[k]["npv5"])}</td><td class="n">{m(S[k]["npv7"])}</td></tr>' for a, k in SENS_LIST)
basis_rows = "".join(f'<tr><td>{a}</td><td class="label">{b}</td><td>{c}</td></tr>' for a, b, c in BASIS)
g1, g2 = GATES


def ul(xs):
    return "<ul style='margin:0;padding-left:4mm'>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"


refs = [
    "Agrawal, A., Gans, J., &amp; Goldfarb, A. (2018). <i>Prediction machines: The simple economics of artificial intelligence</i>. Harvard Business Review Press.",
    "Anderson MacGyver. (2022). <i>White paper multimodality: Business Activity Model</i>. Anderson MacGyver.",
    "Ariston Group. (2026, March 3). <i>FY 2025 results</i> [Press release]. https://www.aristongroup.com/en/investors",
    "BDR Thermea Group. (2026, March 30). <i>Annual review 2025</i>. https://www.bdrthermeagroup.com",
    "Deloitte. (2024). <i>Predictive maintenance</i> [Position paper]. https://www.deloitte.com/content/dam/assets-zone2/de/de/docs/about/2024/Deloitte_Predictive-Maintenance_PositionPaper.pdf",
    "ENISA. (n.d.). <i>NIS2 incident reporting</i> [Infographic]. https://enisa.europa.eu/topics/cybersecurity-education/awareness-campaigns/network-and-information-systems-directive-2-nis2/files/enisa_nis2_infogr05_incident-reporting.pdf",
    "European Union. (2022). <i>Directive (EU) 2022/2555 (NIS2)</i>, art. 3, 20, 21 and 23 and annex II. Official Journal L 333, 27.12.2022. https://eur-lex.europa.eu/eli/dir/2022/2555/oj",
    "Eversheds Sutherland. (2024, October 21). <i>Determining the size of your organization under the NIS2 Directive and the SME Recommendation</i>. https://www.eversheds-sutherland.com/en/germany/insights/size-of-organization-under-the-nis-2-directive-and-the-sme-recommendation",
    "Gartner. (2025, October 20). <i>Gartner identifies the top strategic technology trends for 2026</i> [Press release]. https://www.gartner.com/en/newsroom/press-releases/2025-10-20-gartner-identifies-the-top-strategic-technology-trends-for-2026",
    "Government of the Netherlands. (2026, August 15). <i>Cyberbeveiligingswet en Wet weerbaarheid kritieke entiteiten vanaf vandaag van kracht</i> [Cyber Security Act and Critical Entities Resilience Act in force from today]. https://www.rijksoverheid.nl/actueel/nieuws/2026/08/15/cyberbeveiligingswet-en-wet-weerbaarheid-kritieke-entiteiten-vanaf-vandaag-van-kracht",
    "International Electrotechnical Commission. (n.d.). <i>IEC 62443: Security for industrial automation and control systems</i> [Series of standards]. IEC.",
    "International Energy Agency. (2025). <i>Energy and AI</i>. https://www.iea.org/reports/energy-and-ai",
    "ISACA. (2018). <i>COBIT 2019 framework: Governance and management objectives</i>. ISACA.",
    "KPMG. (2026). <i>The discount rate puzzle: Navigating between cost of capital, alphas and premiums. Cost of capital study 2026</i>. https://kpmg.com/de/en/insights/business-performance-and-resilience/capital-cost-study.html",
    "Manufacturing Digital. (n.d.). <i>Quality: How P&amp;G cut scrap up to 20% with AI inspection</i>. https://manufacturingdigital.com/news/quality-how-p-g-cut-scrap-up-to-20-with-ai-inspection",
    "Osterwalder, A., &amp; Pigneur, Y. (2010). <i>Business model generation</i>. Wiley.",
    "Siemens. (2024). <i>The true cost of downtime 2024</i>. https://www.siemens.com",
    "Microsoft. (n.d.). <i>Product lifecycle: Windows XP; SQL Server 2016</i>. https://learn.microsoft.com/lifecycle",
    "Scaled Agile, Inc. (n.d.). <i>SAFe framework: Architectural runway; Agile Release Train; PI planning</i>. https://scaledagileframework.com",
    "WorkTrek. (2025). <i>Debunking 7 myths about OEE</i>. https://worktrek.com/blog/overall-equipment-effectiveness/",
]

COBIT = [
    ("Ensured Governance Framework Setting and Maintenance (EDM01)", "The Board sets up this governance and owns it, including the NIS2 duty"),
    ("Ensured Benefits Delivery (EDM02)", "Money is released only when the previous batch proves its value"),
    ("Ensured Risk Optimization (EDM03)", "The Board sets the OT risk appetite; safety and continuity come first"),
    ("Managed Portfolio (APO05)", "The Steering Group selects and orders the use cases and watches capacity"),
    ("Managed Human Resources (APO07)", "The right OT/IT, data and AI skills, champions and career paths"),
    ("Managed Vendors (APO10)", "Suppliers and OEMs work under contract, access rules and exit conditions"),
    ("Managed Risk (APO12)", "One risk register with owners, reviewed monthly"),
    ("Managed Security (APO13)", "One security standard for all plants, set by the CISO"),
    ("Managed Data (APO14)", "One data model and OEE definition, data quality, privacy"),
    ("Managed Requirements Definition (BAI02)", "No line is connected before its OT requirements are known"),
    ("Managed Solutions Identification and Build (BAI03)", "Use cases are built and tested in product teams"),
    ("Managed Organizational Change (BAI05)", "Adoption on the shop floor is planned and measured per batch"),
    ("Managed IT Changes (BAI06)", "Every change in OT goes through OT change control, with a way back"),
    ("Managed IT Change Acceptance and Transitioning (BAI07)", "Models and patches are tested offline before they enter OT"),
    ("Managed Configuration (BAI10)", "We know every asset, every connection and every configuration"),
    ("Managed Projects (BAI11)", "The 2027 security baseline is planned per plant against real capacity"),
    ("Managed Operations (DSS01)", "Daily production stays stable during the rollout"),
    ("Managed Service Requests and Incidents (DSS02)", "An OT incident is detected, contained and escalated through a fixed process"),
    ("Managed Continuity (DSS04)", "Lines can be restored from tested offline backups within the agreed recovery time"),
    ("Managed Security Services (DSS05)", "OT-DMZ, jump host, monitoring and SOC work every day"),
    ("Managed Business Process Controls (DSS06)", "A person checks AI advice before it becomes an action"),
    ("Managed System of Internal Control (MEA02)", "Data quality and model accuracy are checked"),
    ("Managed Compliance With External Requirements (MEA03)", "NIS2 (Cyber Security Act) and GDPR are complied with and demonstrated"),
]


appendix = f"""
<section class="appx brk">
<div class="eyebrow">Appendices · outside the page count</div>
<h1 style="font-size:17pt">Appendices to the Point of View</h1>

<h2>A · Business Model Canvas and AI Canvas</h2>
<p>Business Model Canvas of the "Digital Factory" programme <span class="cite">(Osterwalder &amp; Pigneur, 2010)</span>. The customer is internal: the value is created in the plants. Amounts are assumptions from business case V7.</p>
<div class="canvas">
  <div style="grid-column:1;grid-row:1/3"><b>Key partners</b>Platform supplier (after review) · implementation partner · OEMs (via jump host) · AI partner with knowledge transfer · sensor suppliers · incident response retainer</div>
  <div style="grid-column:2;grid-row:1"><b>Key activities</b>Connect plants securely · model data · train and deploy models · turn advice into work orders</div>
  <div style="grid-column:3;grid-row:1/3"><b>Value proposition</b>Less unplanned downtime, higher OEE ({OEE_B} → {OEE_T}%), less scrap, lower energy cost, without risk to production continuity</div>
  <div style="grid-column:4;grid-row:1"><b>Relationships</b>Product teams with Operations in them; a champion per plant; PI planning every quarter</div>
  <div style="grid-column:5;grid-row:1/3"><b>Customer segments</b>Plant management · maintenance · operators · quality · energy management · Sales (extra volume); customers indirectly through delivery reliability</div>
  <div style="grid-column:2;grid-row:2"><b>Key resources</b>Group platform · OT-DMZ per plant · edge · data and AI team · OT engineers · pilot data</div>
  <div style="grid-column:4;grid-row:2"><b>Channels</b>OEE cockpit · maintenance cockpit and Maximo · MES</div>
  <div style="grid-column:1/3;grid-row:3"><b>Cost structure</b>{INV} investment in three tranches ({TR}); €{m(D['run_year'][4])}m running costs a year from 2030</div>
  <div style="grid-column:3/6;grid-row:3"><b>Revenue streams (value)</b>€{m(D['full_runrate'])}m a year at full rollout: margin on sellable extra output €{m(LV['output'])}m · maintenance €{m(LV['onderhoud'])}m · scrap €{m(LV['kwaliteit'])}m · energy €{m(LV['energie'])}m</div>
</div>
<p>AI Canvas per use case <span class="cite">(Agrawal et al., 2018)</span>: which prediction, which human judgement, which action.</p>
<table><tr><th></th><th>Predictive maintenance</th><th>AI quality inspection</th><th>AI energy optimisation</th></tr>
<tr><td>Prediction</td><td>Chance of failure per machine in the coming days</td><td>Chance that a product deviates at this station</td><td>Consumption and peaks per line</td></tr>
<tr><td>Judgement (human)</td><td>Maintenance planner: confirm or reject; technician carries out</td><td>Operator: reject, repair or release</td><td>Shift leader: switch or not</td></tr>
<tr><td>Action</td><td>Work request in Maximo, carried out in a planned window</td><td>Product out of the line; tackle the cause</td><td>Switch off standby and peaks of non-production loads</td></tr>
<tr><td>Outcome</td><td>Less downtime, lower maintenance cost</td><td>Less scrap and fewer claims</td><td>Lower cost, less CO₂</td></tr>
<tr><td>Data (input / training / feedback)</td><td>Vibration, temperature, current; Maximo history; rejected alerts</td><td>Camera images; labelled defects; MES scrap</td><td>Sub-meters; production plan; switching result</td></tr>
<tr><td>Risk</td><td>False positives, over-reliance</td><td>Missed defects, drift from a new product</td><td>Disruption of production when switching off</td></tr></table>

<h2>B · Business Activity Model</h2>
<p>We set the modality per activity, not per system <span class="cite">(Anderson MacGyver, 2022)</span>. This supports the cut between group standard and plant.</p>
<div class="bam">
  <div></div><div class="axh">Stable</div><div class="axh">Responsive</div>
  <div class="ax">Specific</div>
  <div class="q"><b>Specialized · local</b>Control production lines safely · OT security per plant (zones to fit). Mandate with the plant manager and OT.</div>
  <div class="q"><b>Distinct · product team</b>Predict failures with AI (one line today) · new AI use cases (quality, energy). Business case and gates; after proof to Adaptive.</div>
  <div class="ax">Generic</div>
  <div class="q"><b>Common · group standard</b>Finance and ERP · plan and record maintenance: one group process in Maximo, local execution in maintenance windows.</div>
  <div class="q"><b>Adaptive · group platform</b>Collect and expose machine data · OEE reporting with one definition.</div>
</div>
<p>Consequence: Common and Adaptive belong to Group IT as a standard; Specialized stays local; Distinct starts as a product team. Planning maintenance is Common because the process is the same everywhere; the plant keeps control over the moment of execution.</p>

<h2>C · Gartner Top Strategic Technology Trends 2026: our top 3</h2>
<p>Gartner names ten trends <span class="cite">(Gartner, 2025)</span>. We choose three that fit the digital factory directly. This is our selection, not a Gartner ranking.</p>
<table><tr><th>Trend</th><th>Choice</th><th>Why or why not for Buderus</th></tr>
<tr><td><b>Physical AI</b></td><td><b>1</b></td><td>AI in machines and equipment that sense, decide and act. At Buderus this starts with condition monitoring and maintenance advice; automatic action through the PLC only along the AI autonomy table (§5).</td></tr>
<tr><td><b>AI Security Platforms</b></td><td><b>2</b></td><td>Visibility and protection of own and purchased AI models. Needed once models run on 120 lines and at the edge; fits the signing and testing of models (IT→OT chain). No replacement for OT segmentation.</td></tr>
<tr><td><b>Domain-Specific Language Models</b></td><td><b>3</b></td><td>Language models trained on one field. For technicians: search maintenance documentation and failure history. Limited to validated sources, category A in the AI table, never for machine control.</td></tr>
<tr><td>Preemptive Cybersecurity</td><td>alternative for 3</td><td>Prevent attacks instead of reacting afterwards. Highly relevant because of the XP lines; covered in substance by the 2027 security baseline (monitoring, isolation, jump host).</td></tr>
<tr><td>Multiagent Systems</td><td>no</td><td>Cooperating AI agents: too early while AI advises.</td></tr>
<tr><td>Digital Provenance</td><td>no</td><td>Origin of software and data: covered by signing and data lineage.</td></tr>
<tr><td>AI-Native Development Platforms, AI Supercomputing Platforms, Confidential Computing</td><td>no</td><td>Aimed at software development and large-scale computing; not Buderus's bottleneck.</td></tr>
<tr><td>Geopatriation</td><td>no</td><td>Workloads back to a regional cloud: an exit requirement in the platform review, not a track of its own.</td></tr></table>

<h2>D · COBIT 2019 in plain language</h2>
<table><tr><th>Objective (code)</th><th>What it means for Buderus</th></tr>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in COBIT)}</table>
<p class="cite" style="font-size:8pt">Names as in the ISACA core model <span class="cite">(ISACA, 2018)</span>. Incident handling and continuity are separate objectives and are listed separately.</p>

<h2>E · Gates and criteria (decision 3)</h2>
<table><tr><th style="width:15%"></th><th>{g1['gate']} · {g1['when']} · {g1['releases']} €{m(g1['amount'])}m · {g1['batch']}</th><th>{g2['gate']} · {g2['when']} · {g2['releases']} €{m(g2['amount'])}m · {g2['batch']}</th></tr>
<tr><td><b>Value</b><br><span class="label">Finance validates; Sales confirms</span></td><td>{ul(g1['value'])}</td><td>{ul(g2['value'])}</td></tr>
<tr><td><b>Risk</b><br><span class="label">CISO and OT</span></td><td>{ul(g1['risk'])}</td><td>{ul(g2['risk'])}</td></tr>
<tr><td><b>Readiness</b><br><span class="label">plant manager</span></td><td>{ul(g1['readiness'])}</td><td>{ul(g2['readiness'])}</td></tr>
<tr><td><b>Who decides</b></td><td colspan="2">The Steering Group advises; the Board decides on the tranche; the plant manager gives a go/no-go per plant; the CISO can block.</td></tr></table>
<table><tr><th>Outcome</th><th>When</th><th>What happens</th></tr>{''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in GATE_OUTCOMES)}</table>
<p class="cite" style="font-size:8pt">The targets are a proposal of the group (assumption) for the Board to set. Within a batch every use case also passes smaller use-case checkpoints (from selection to proof of value); the Steering Group decides those within the released tranche.</p>

<h2>F · Risk matrix and exposure</h2>
<table><tr><th>#</th><th>Risk</th><th>Likelihood</th><th>Impact</th><th>Measure</th><th>COBIT 2019</th></tr>{''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in RISKS)}</table>
<p class="cite" style="font-size:8pt">Likelihood and impact: the group's assessment (assumption). Privacy is a release condition: Managed Data (APO14), Managed Compliance With External Requirements (MEA03).</p>
{exposure_table()}
<p class="cite" style="font-size:8pt">Which plants have the 18 XP lines is not yet known (group; the OT baseline confirms it). Where an XP line cannot be isolated in time: a signed risk acceptance of at most six months, with alerting on that cell, remote access off, USB blocked and a spare image ready.</p>

<h2>G · Business case V7: tables</h2>
<h3>Investment per year (€m)</h3>
<table><tr><th>Item</th><th class="n">2027</th><th class="n">2028</th><th class="n">2029</th><th class="n">Total</th><th>Label</th></tr>{inv_rows}</table>
<h3>Profit and loss (€m)</h3>
<table><tr><th>Year</th><th class="n">Benefits</th><th class="n">Running</th><th class="n">EBITDA</th><th class="n">Depr.</th><th class="n">EBIT</th></tr>{pl_rows}</table>
<h3>Sensitivity</h3>
<table><tr><th>Scenario</th><th class="n">Payback</th><th class="n">NPV 5 yrs</th><th class="n">NPV 7 yrs</th></tr>{sens_rows}
<tr><td>Downside (25% sellable, 1 year later, costs +15%)</td><td class="n">{jt(D['downside']['payback'])}</td><td class="n">{m(D['downside']['npv5'])}</td><td class="n">{m(D['downside']['npv7'])}</td></tr></table>

<h2>H · Assumption register</h2>
<p>Case = stated in the case. Group = group input, to be confirmed (for example by the OT baseline). Assumption = estimate with a source or our own reasoning. Full references: appendix I.</p>
<table><tr><th>What</th><th>Label</th><th>Basis</th></tr>
<tr><td>Multinational in the energy sector with several production and assembly sites; successful sensor pilot at one plant; OT business-critical; reluctance towards changes</td><td class="label">case</td><td>Case description group 3</td></tr>
<tr><td>Gap in data, analytics, AI and OT/IT integration skills</td><td class="label">case</td><td>Case description group 3</td></tr>
<tr><td>Supervisory Board budget for IoT, AI/ML, data platforms and training; SAFe as the operating model</td><td class="label">case</td><td>Case description group 3</td></tr>
<tr><td>Flat networks, OEM tunnels, 18 XP lines, pilot plant without Maximo, pilot as a stand-alone cloud sandbox</td><td class="label">group</td><td>Group inventory; to be confirmed by the 2027 OT baseline</td></tr>
{basis_rows}
<tr><td>Recovery times 8 / 24 / 48 hours per line class</td><td class="label">assumption</td><td>Group proposal; to be set with the plant managers</td></tr>
<tr><td>NIS2: Buderus is an important entity</td><td class="label">assumption</td><td>Reasoning on annex II and size; we act as if the duty applies now; legal check of the category in Q1 2027</td></tr>
<tr><td>Incident illustration €{m(D['incident_illustration']['two_weeks_one_plant'])}m</td><td class="label">assumption</td><td>{INCIDENT_NOTE}</td></tr></table>

<h2>I · Sources (APA)</h2>
<div style="font-size:8.3pt;line-height:1.4">{''.join(f'<p style="padding-left:6mm;text-indent:-6mm;margin:0 0 1.2mm">{r}</p>' for r in refs)}</div>

<h2>J · Glossary</h2>
<table><tr><th style="width:22%">Term</th><th>Meaning</th></tr>{''.join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a, b in GLOSSARY)}</table>
</section>
"""


def page(html_body, title):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{CSS}</style></head><body>{html_body}</body></html>"""


os.makedirs(os.path.join(EXPORTS, "build"), exist_ok=True)
full = os.path.join(EXPORTS, "buderus-point-of-view.html")
open(full, "w", encoding="utf-8").write(page(cover + body + appendix, "Buderus Point of View"))
render_pdf(full, os.path.join(EXPORTS, "buderus-point-of-view.pdf"))
import pypdf  # noqa: E402
_pages = pypdf.PdfReader(os.path.join(EXPORTS, "buderus-point-of-view.pdf")).pages
n_all = len(_pages)
# count the body in the final PDF (after the cover, before the appendix)
n_body = next(i for i, pg in enumerate(_pages) if "APPENDICES · OUTSIDE THE PAGE COUNT" in pg.extract_text().upper()) - 1
words = len(__import__("re").sub(r"<[^>]+>", " ", body).split())
print(f"body pages: {n_body}, total pages: {n_all}, body words incl. tables: {words}")
