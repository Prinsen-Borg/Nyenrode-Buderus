# Bouwt v7-business-case-board.html en .pdf (7 pagina's, board-niveau) uit model_v7.py.
# Run: python3 build-board-pdf-v6.py   (vereist Node met Playwright + Chromium)
# V7 = V6 na wijzigingsronde 2 (C1, C4-C7, C9, C12-C17): 2027 als runway- en securitybasisjaar. V6 blijft ongewijzigd.
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import model_v7 as M  # noqa: E402

D = M.out
B = json.load(open(os.path.join(ROOT, "sync", "besluiten.json"), encoding="utf-8"))["besluiten"]
HTML = os.path.join(HERE, "v7-business-case-board.html")
PDF = os.path.join(HERE, "v7-business-case-board.pdf")
FONTS = "../../exports/assets/fonts"


def m(x, d=1):
    s = f"{abs(x):,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("−" if x < -1e-9 else "") + s


def jr(x):
    return "> 8 jaar" if x is None else f"{x:.1f}".replace(".", ",") + " jaar"


base = D["base"]
YRS = D["years"]
CSS = """
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-Light.woff2) format("woff2");font-weight:300}
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-Regular.woff2) format("woff2");font-weight:400}
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-Italic.woff2) format("woff2");font-weight:400;font-style:italic}
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-SemiBold.woff2) format("woff2");font-weight:600}
@page { size: A4 landscape; margin: 13mm 15mm; }
:root { --ink:#161616; --sec:#525252; --help:#6f6f6f; --line:#e0e0e0; --layer:#f4f4f4; --blue:#0f62fe; --blue-bg:#edf5ff;
        --amber-bg:#fcf4d6; }
* { box-sizing:border-box; }
html,body { margin:0; background:#fff; color:var(--ink); font-family:"IBM Plex Sans","Helvetica Neue",Arial,sans-serif; font-size:9.6pt; line-height:1.4; -webkit-print-color-adjust:exact; print-color-adjust:exact; }
.page { page-break-after:always; height:184mm; position:relative; overflow:hidden; }
.page:last-child { page-break-after:auto; }
.eyebrow { font-size:8.5pt; letter-spacing:.06em; text-transform:uppercase; color:var(--sec); }
h1 { font-weight:300; font-size:20pt; margin:1.5mm 0 1mm; line-height:1.15; }
.lead { color:var(--sec); font-size:10pt; margin:0 0 4mm; max-width:240mm; }
h2 { font-size:10.5pt; font-weight:600; margin:0 0 1.5mm; padding-bottom:1.5mm; border-bottom:2px solid var(--blue); }
.cols { display:grid; grid-template-columns:1fr 1fr; gap:8mm; }
table { width:100%; border-collapse:collapse; font-size:8.8pt; }
th { background:var(--line); text-align:left; font-weight:600; padding:1mm 2mm; }
td { padding:.8mm 2mm; border-bottom:1px solid var(--line); vertical-align:top; }
td.n, th.n { text-align:right; font-variant-numeric:tabular-nums; white-space:nowrap; }
tr.tot td { font-weight:600; border-top:1px solid #8d8d8d; }
tr.key td { background:var(--blue-bg); font-weight:600; }
tr.new td:first-child { border-left:3px solid #b28600; }
.kpis { display:grid; grid-template-columns:repeat(5,1fr); gap:4mm; margin-bottom:4mm; }
.kpi { background:var(--layer); padding:2.5mm 4mm; border-top:3px solid var(--blue); }
.kpi .v { font-size:17pt; font-weight:300; line-height:1.1; }
.kpi .l { font-size:8.3pt; color:var(--sec); }
.box { background:var(--blue-bg); padding:3mm 4.5mm; border-left:3px solid var(--blue); margin-bottom:4mm; }
.flag { background:var(--amber-bg); padding:2.5mm 4mm; border-left:3px solid #b28600; font-size:9pt; }
ol.dec { margin:0; padding:0; list-style:none; counter-reset:d; }
ol.dec li { counter-increment:d; display:grid; grid-template-columns:7mm 1fr; padding:1.3mm 0; border-bottom:1px solid var(--line); }
ol.dec li::before { content:counter(d); color:var(--blue); font-weight:600; }
.tight td{padding:.45mm 2mm} .tight th{padding:.6mm 2mm}
.small { font-size:8pt; color:var(--sec); }
.foot { position:absolute; bottom:0; left:0; right:0; font-size:8pt; color:var(--help); border-top:1px solid var(--line); padding-top:1.5mm; display:flex; justify-content:space-between; }
.title .band { width:60mm; height:3px; background:var(--blue); margin-bottom:6mm; }
""".replace("FONTS", FONTS)


CSS += ".title h1{font-size:17pt} .title .lead{margin-bottom:3mm;font-size:9.4pt} .title ol.dec li{padding:.8mm 0;font-size:8.8pt;line-height:1.33} .title .kpis{margin-bottom:3mm} .title ul li{font-size:9pt}"


def foot(n):
    return ('<div class="foot"><span>Buderus · Business case Digitale Fabriek V7 · ter besluitvorming Raad van Bestuur 16 december 2026 · '
            f'bedragen in € miljoen · fictieve casus</span><span>{n}</span></div>')



def row(label, vals, cls="", tot=True):
    cells = "".join(f'<td class="n">{m(v)}</td>' for v in vals)
    t = f'<td class="n">{m(sum(vals))}</td>' if tot else '<td></td>'
    return f'<tr class="{cls}"><td>{label}</td>{cells}{t}</tr>'


dec_html = "".join(f"<li><span><b>{b['titel']}.</b> {b['tekst']}</span></li>" for b in B)
sens = D["sensitivity"]
iy = D["invest_year"]
st = D["stop_gate1"]
TR = f"€ {m(iy[0])} / {m(iy[1])} / {m(iy[2])} mln"
import math
PB_END = f"eind {2026 + math.ceil(base['payback'])}"
VZ = sens["voorzichtig"]
OEE_T = round(D["oee"]["target"] * 100)
OEE_PT = OEE_T - round(D["oee"]["base"] * 100)

# -------- p1 titel + management summary --------
p1 = f"""
<section class="page title">
  <div class="band" style="margin-bottom:4mm"></div>
  <div class="eyebrow">Buderus · Point of View CIO · ter besluitvorming · versie 7</div>
  <h1>Business case Digitale Fabriek 2027–2029: eerst een veilige basis, dan opschalen; € {m(D['invest_total'])} mln, terugverdiend in {jr(base['payback'])}</h1>
  <p class="lead">Aan de Raad van Bestuur (Bert Smit, CEO; Hubert Zwiers, CFO), ter info aan de Raad van Commissarissen. Van Louw Fokker, CIO.
  Directieoverleg 16 december 2026. V7 vervangt V6: 2027 wordt het jaar van de runway en de securitybasis in alle tien fabrieken; batch 1 gaat in Q3 2027 live.</p>
  <div class="kpis">
    <div class="kpi"><div class="v">€ {m(D['invest_total'])} mln</div><div class="l">investering, 3 tranches ({TR})</div></div>
    <div class="kpi"><div class="v">€ {m(D['full_runrate'])} mln</div><div class="l">baten per jaar bij volledige uitrol (vanaf 2030)</div></div>
    <div class="kpi"><div class="v">{jr(base['payback'])}</div><div class="l">terugverdientijd vanaf 1 januari 2027 ({PB_END})</div></div>
    <div class="kpi"><div class="v">€ {m(base['npv5'])} mln</div><div class="l">netto contante waarde 2027–2031 (8%); 7 jaar: € {m(D['npv7'])} mln</div></div>
    <div class="kpi"><div class="v">€ {m(st['exposure'])} mln</div><div class="l">blootstelling bij stoppen na poort 1; € {m(st['security_baseline'])} mln securitybasis blijft</div></div>
  </div>
  <div class="cols" style="grid-template-columns:1.15fr 1fr">
    <div>
      <h2>Vijf besluiten die wij u vragen</h2>
      <ol class="dec">{dec_html}</ol>
    </div>
    <div>
      <h2>Wat verandert ten opzichte van V6</h2>
      <ul style="margin:0;padding-left:5mm">
        <li><b>Securitybasis eerst.</b> In 2027 in alle tien fabrieken: passieve OT-monitoring, isolatie van de 18 XP-lijnen, een OT-DMZ, veilige remote access, getest herstel en NIS2-maatregelen. Alles in tranche 1.</li>
        <li><b>Batch 1 in Q3 2027</b> in plaats van medio 2027; volgende batches in Q2–Q4 2028. De baten schuiven op: 2027 € {m(base['benefits'][0])} mln, 2028 € {m(base['benefits'][1])} mln. De volle € {m(D['full_runrate'])} mln komt in 2030.</li>
        <li><b>Ambitieuzer baten-doel</b>: OEE +{OEE_PT} punten (naar {OEE_T}%) in plaats van +3, en 60% van de extra output verkoopbaar in plaats van 50%, omdat de vraag door de energietransitie stijgt (casus). {OEE_T}% ligt boven de typische 60–67%. Met de voorzichtige raming: {jr(VZ['payback'])} en NCW 5 jaar € {m(VZ['npv5'])} mln.</li>
        <li><b>Segmentatie bottom-up begroot</b>: € {m(D['invest_lines'][1]['total'])} mln in plaats van € 7,0 mln.</li>
        <li><b>Gevolg:</b> investering € 48,0 → € {m(D['invest_total'])} mln; terugverdientijd 3,4 → {jr(base['payback'])}; NCW 5 jaar € 29,8 → € {m(base['npv5'])} mln.</li>
      </ul>
      <div class="flag" style="margin-top:4mm"><b>Geen pilotcijfers.</b> De casus geeft geen meetresultaten van de pilot. Baten zijn aannames met een benchmark of eigen schatting (pagina 2). Batch 1 levert de eerste gemeten waarden; poort 1 toetst ze.</div>
    </div>
  </div>
  {foot(1)}
</section>"""

# -------- p2 aannameregister (C9) --------
cov_rows = ""
names = {"output": "Meer output (VO + live OEE)", "onderhoud": "Lager onderhoud (VO)", "kwaliteit": "Minder afkeur (AI-kwaliteit)", "energie": "Lagere energie (AI-energie)"}
for k, v in D["coverage"].items():
    cov_rows += f"<tr><td>{names[k]}</td>" + "".join(f'<td class="n">{round(x*100)}%</td>' for x in v) + "</tr>"
lab = {"case": "casusfeit", "groep": "groepsinput", "aanname": "aanname"}
p2 = f"""
<section class="page tight">
  <div class="eyebrow">2 · Uitgangspunten en aannameregister</div>
  <h1>Hogere baten-aannames dan V6, met per cijfer een label en een onderbouwing</h1>
  <p class="lead">Casusfeit = staat in de casus. Groepsinput = aangeleverd door de groep (concept, werkhypothese). Aanname = met bron of eigen schatting.</p>
  <div class="cols" style="grid-template-columns:1.3fr 1fr">
    <div>
      <h2>Aannameregister</h2>
      <table><tr><th>Cijfer</th><th>Label</th><th>Onderbouwing</th></tr>
      {''.join(f'<tr><td>{a}</td><td class="small">{lab[b]}</td><td class="small">{c}</td></tr>' for a,b,c in D['basis'])}
      </table>
    </div>
    <div>
      <h2>OEE: één definitie</h2>
      <p style="margin:0 0 2mm">{D['oee']['definition']}. Nulmeting 65%, doel {OEE_T}% in 2030 (boven de typische benchmark van 60–67%). De +{OEE_PT} punten komen uit beschikbaarheid en prestatie; minder afkeur telt alleen als bespaarde afkeurkosten, niet dubbel.</p>
      <h2>Deel van de volle baten per jaar</h2>
      <table><tr><th>Hefboom</th>{''.join(f'<th class="n">{y}</th>' for y in YRS)}</tr>{cov_rows}</table>
      <p class="small" style="margin-top:1.5mm">2027: 3 van 10 fabrieken × 85% standaardlijnen × een kwart jaar (live Q3) = 6%.</p>
      <h2 style="margin-top:3mm">Waarde per toepassing en eigenaar</h2>
      <table><tr><th>Hefboom</th><th class="n">€ mln/jaar</th><th>Eigenaar</th></tr>
      {''.join(f'<tr><td>{names[k]}</td><td class="n">{m(v)}</td><td class="small">{D["lever_owner"][k]}</td></tr>' for k,v in D['levers_full'].items())}
      <tr class="tot"><td>Totaal</td><td class="n">{m(D['full_runrate'])}</td><td></td></tr></table>
    </div>
  </div>
  {foot(2)}
</section>"""

# -------- p3 kasstroom en P&L --------
lv = D["lever_years"]
cash = (row("Meer output: minder stilstand, hogere OEE", lv["output"]) + row("Lagere onderhoudskosten", lv["onderhoud"]) +
        row("Minder afkeur en herstelwerk", lv["kwaliteit"]) + row("Lagere energiekosten", lv["energie"]) +
        row("Totaal baten", base["benefits"], "tot") + row("Runkosten", [-x for x in base["run"]]) +
        row("Investering (tranches)", [-x for x in base["invest"]]) + row("Netto kasstroom", base["net"], "key") +
        row("Cumulatief", base["cum"], "", tot=False))
pl = (row("Baten", [p["benefits"] for p in D["pl"]]) + row("Runkosten", [p["run"] for p in D["pl"]]) +
      row("EBITDA-effect", [p["ebitda"] for p in D["pl"]], "tot") + row("Afschrijving (5 jaar)", [p["depr"] for p in D["pl"]]) +
      row("EBIT-effect", [p["ebit"] for p in D["pl"]], "key"))
hdr = "<tr><th>€ mln</th>" + "".join(f'<th class="n">{y}</th>' for y in YRS) + '<th class="n">Totaal</th></tr>'
p3 = f"""
<section class="page">
  <div class="eyebrow">3 · Kosten en baten 2027–2031</div>
  <h1>Twee jaar investeren, vanaf 2029 een positieve kasstroom van € {m(base['net'][2],0)}–{m(base['net'][3],0)} mln per jaar</h1>
  <p class="lead">Kasstroom vóór belasting. Het diepste punt is € {m(base['cum'][1])} mln eind 2028; daarna verdient de investering zich terug in {jr(base['payback'])}.</p>
  <div class="cols" style="grid-template-columns:1.2fr 1fr">
    <div><h2>Kasstroom</h2><table>{hdr}{cash}</table>
      <p class="small" style="margin-top:2mm">NCW 2027–2029: € {m(base['npv3'])} mln; NCW 2027–2031: € {m(base['npv5'])} mln; NCW 7 jaar: € {m(D['npv7'])} mln (8%).</p></div>
    <div><h2>Effect op de winst- en verliesrekening</h2><table>{hdr}{pl}</table>
      <div class="box" style="margin-top:4mm"><b>Voor de CFO.</b> Met de baten-aannames van V6 kostte het jaar securitybasis een half jaar terugverdientijd (3,4 → {jr(VZ['payback'])}). Daarvoor draagt na 2027 geen fabriek meer het hoogste cyberrisico, en voldoet Buderus aan de NIS2-plichten die waarschijnlijk toch al gelden. Ter illustratie (eigen schatting): tien dagen stilstand in één fabriek kost ≈ € {m(D['incident_illustration']['two_weeks_one_plant'])} mln marge.</div></div>
  </div>
  {foot(3)}
</section>"""

# -------- p4 investering, segmentatie bottom-up --------
inv_rows = ""
for l in D["invest_lines"]:
    cls = "new" if l["change"] != "-" else ""
    inv_rows += f'<tr class="{cls}"><td>{l["line"]}</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in l["years"]) + f'<td class="n">{m(l["total"])}</td><td class="n">{m(l["v6"])}</td><td class="small">{"" if l["change"]=="-" else l["change"]}</td></tr>'
inv_rows += '<tr class="tot"><td>Totaal investering = tranches</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in iy) + f'<td class="n">{m(D["invest_total"])}</td><td class="n">48,0</td><td></td></tr>'
run_rows = "".join(f'<tr class="{"new" if r["change"]!="-" else ""}"><td>{r["line"]}</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in r["years"]) + "</tr>" for r in D["run_lines"])
run_rows += '<tr class="tot"><td>Totaal runkosten</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in D["run_year"]) + "</tr>"
su = D["seg_unit"]
p4 = f"""
<section class="page tight">
  <div class="eyebrow">4 · Investering, runkosten en segmentatie</div>
  <h1>Tranche 1 draagt de securitybasis voor alle fabrieken en de runway voor batch 2</h1>
  <div class="cols" style="grid-template-columns:1.5fr 1fr">
    <div><h2>Investering per jaar (amber = gewijzigd of nieuw in V7)</h2>
      <table><tr><th>€ mln</th><th class="n">2027</th><th class="n">2028</th><th class="n">2029</th><th class="n">Totaal</th><th class="n">V6</th><th>Wijz.</th></tr>{inv_rows}</table></div>
    <div><h2>Runkosten per jaar</h2>
      <table><tr><th>€ mln</th>{''.join(f'<th class="n">{y}</th>' for y in YRS)}</tr>{run_rows}</table>
      <h2 style="margin-top:3mm">Segmentatie bottom-up (C14)</h2>
      <table><tr><th>Eenheid</th><th class="n">€ mln per stuk</th><th class="n">Aantal</th></tr>
        <tr><td>OT-DMZ per fabriek</td><td class="n">{m(su['idmz_plant'],2)}</td><td class="n">10</td></tr>
        <tr><td>Segmentatie per standaardlijn</td><td class="n">{m(su['line_std'],3)}</td><td class="n">102</td></tr>
        <tr><td>Edge-cluster per fabriek</td><td class="n">{m(su['edge_plant'],2)}</td><td class="n">10</td></tr>
        <tr><td>Centrale jump-host, redundant</td><td class="n">0,60</td><td class="n">1</td></tr>
        <tr><td>Celisolatie per XP-lijn (aparte regel)</td><td class="n">{m(su['line_xp'],3)}</td><td class="n">18</td></tr></table>
      <p class="small" style="margin-top:1.5mm">Per eenheid: hardware + engineering (€ 1.200 per dag) + leverancier + stilstand buiten geplande stops (€ {m(D['contrib_hour']*1e6,0)} marge per lijnuur). Eigen schatting; geen openbare benchmark gevonden. V6: € 7,0 mln top-down.</p></div>
  </div>
  {foot(4)}
</section>"""

# -------- p5 poorten (C5) --------
def li(xs):
    return "<ul style='margin:0;padding-left:4mm'>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
g1, g2 = D["gates"]
p5 = f"""
<section class="page tight">
  <div class="eyebrow">5 · Poorten en criteria (besluit 3)</div>
  <h1>Elke volgende tranche alleen als de vorige batch zijn criteria haalt</h1>
  <table><tr><th style="width:16%"></th><th>{g1['gate']} · {g1['when']} · {g1['releases']} € {m(g1['amount'])} mln · {g1['batch']}</th><th>{g2['gate']} · {g2['when']} · {g2['releases']} € {m(g2['amount'])} mln · {g2['batch']}</th></tr>
  <tr><td><b>Waarde</b><br><span class="small">Finance valideert; Sales bevestigt het volume</span></td><td>{li(g1['waarde'])}</td><td>{li(g2['waarde'])}</td></tr>
  <tr><td><b>Risico</b><br><span class="small">CISO en OT beoordelen</span></td><td>{li(g1['risico'])}</td><td>{li(g2['risico'])}</td></tr>
  <tr><td><b>Gereedheid</b><br><span class="small">plantmanager</span></td><td>{li(g1['gereedheid'])}</td><td>{li(g2['gereedheid'])}</td></tr>
  <tr><td><b>Wie besluit</b></td><td colspan="2">De Steering Group adviseert; de Raad besluit over de tranche; de plantmanager geeft per fabriek een go/no-go; de CISO kan blokkeren.</td></tr></table>
  <h2 style="margin-top:3mm">Vier uitkomsten</h2>
  <table><tr><th>Uitkomst</th><th>Wanneer</th><th>Wat er gebeurt</th></tr>{''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a,b,c in D['gate_outcomes'])}</table>
  <p class="small" style="margin-top:1.5mm">De streefwaarden zijn een voorstel van de groep (aanname) dat de Raad vaststelt.</p>
  {foot(5)}
</section>"""

# -------- p6 gevoeligheid en neerwaarts --------
sl = [("Basis", "basis"), ("Voorzichtige raming (OEE +3 punten, 50% verkoopbaar)", "voorzichtig"), ("Sales verkoopt 25% i.p.v. 60% van de extra output", "verkoopbaar_25"), ("Sales verkoopt geen extra output (0%)", "verkoopbaar_0"),
      ("OEE +3 i.p.v. +5 punten", "oee_3pt"), ("Uitrol 1 jaar later", "vertraging_1jr"), ("Kosten 25% hoger", "kosten_plus_25")]
srows = "".join(f'<tr class="{"key" if k=="basis" else ""}"><td>{a}</td><td class="n">{jr(sens[k]["payback"])}</td><td class="n">{m(sens[k]["npv5"])}</td><td class="n">{m(sens[k]["npv7"])}</td></tr>' for a, k in sl)
dn = D["downside"]
p6 = f"""
<section class="page">
  <div class="eyebrow">6 · Risico voor de CFO</div>
  <h1>Het verkoopbare deel beslist de case; de poorten begrenzen het verlies op € {m(st['exposure'])} mln</h1>
  <div class="cols">
    <div><h2>Gevoeligheid</h2>
      <table><tr><th>Scenario</th><th class="n">Terugverdientijd</th><th class="n">NCW 5 jaar</th><th class="n">NCW 7 jaar</th></tr>{srows}</table>
      <p class="small" style="margin-top:2mm">Extra capaciteit en beschikbaarheid verdienen zich alleen terug als het volume verkocht wordt. Daarom is Sales eigenaar van het verkoopbare deel en bevestigt het bij elke poort. Alleen 0% verkoop maakt de NCW over vijf en zeven jaar negatief. De basis rust op verhoogde aannames; met de eerdere aannames is de terugverdientijd {jr(VZ['payback'])}.</p></div>
    <div><h2>Neerwaarts scenario</h2>
      <p style="margin:0 0 2mm">{dn['desc']}, zonder in te grijpen: terugverdientijd {jr(dn['payback'])}, NCW 5 jaar € {m(dn['npv5'])} mln, NCW 7 jaar € {m(dn['npv7'])} mln.</p>
      <table><tr><th>€ mln</th>{''.join(f'<th class="n">{y}</th>' for y in YRS)}</tr>
        <tr><td>Cumulatief, neerwaarts</td>{''.join(f'<td class="n">{m(x)}</td>' for x in dn['cum'][:5])}</tr>
        <tr><td>Cumulatief, basis</td>{''.join(f'<td class="n">{m(x)}</td>' for x in base['cum'])}</tr></table>
      <div class="box" style="margin-top:4mm"><b>Daarom poorten.</b> Stopt de Raad na poort 1, dan is € {m(st['exposure'])} mln (basis) tot € {m(st['exposure_downside'])} mln (neerwaarts) uitgegeven. De drie fabrieken van batch 1 houden voorspellend onderhoud en live OEE (≈ € {m(st['batch1_runrate'])} mln baten per jaar), en de securitybasis van € {m(st['security_baseline'])} mln in alle tien fabrieken blijft staan.</div></div>
  </div>
  {foot(6)}
</section>"""

# -------- p7 bronnen --------
refs = [("Ariston Group (2026). FY 2025 results.", "Kostenstructuur, marge, peer-schaal"), ("BDR Thermea Group (2026). Annual review 2025.", "Peer-schaal € 1,9 mld"),
        ("Deloitte (2024). Predictive maintenance [position paper].", "Onderhoudskosten −5–10%"),
        ("Manufacturing Digital (2024). How P&G cut scrap up to 20% with AI inspection.", "Afkeur −10–20% (bedrijfsopgave)"),
        ("International Energy Agency (2025). Energy and AI.", "≈ 8% energiebesparing door AI, lichte industrie, 2035"),
        ("WorkTrek (2025); TeepTrak (2026). OEE benchmarks.", "OEE 60–67% typisch (leveranciersdata)"),
        ("KPMG (2026). Cost of capital study 2026.", "WACC 7,9%"),
        ("Rijksoverheid (2026, 15 augustus). Cyberbeveiligingswet van kracht.", "NIS2 in Nederland"),
        ("ENISA (z.d.). NIS2 incident reporting.", "Meldtermijnen 24 u / 72 u / 1 maand")]
p7 = f"""
<section class="page">
  <div class="eyebrow">7 · Bronnen en verantwoording</div>
  <h1>Openbare cijfers als plausibiliteitstoets, niet als pilotresultaat</h1>
  <div class="cols">
    <div><h2>Bronnen (volledige links: context/sources.md)</h2>
      <table><tr><th>Bron</th><th>Gebruikt voor</th></tr>{''.join(f'<tr><td>{a}</td><td class="small">{b}</td></tr>' for a,b in refs)}</table>
      <p class="small" style="margin-top:2mm">Bronnencontrole ronde 2: sync/round-2-source-check.md. De WEF-cijfers uit V6 over defecten en energie zijn niet terug te vinden in de bron en vervallen.</p></div>
    <div><h2>Hoe V7 tot stand kwam</h2>
      <ol style="margin:0;padding-left:5mm">
        <li>Roadmap herschikt: 2027 runway en securitybasis; batch 1 Q3 2027 (C1, C12).</li>
        <li>Nieuwe kostenregels: OT-monitoring, XP-isolatie, incidentrespons en herstel, beveiligde overdracht IT → OT, NIS2 (C1, C7, C15, C17).</li>
        <li>Segmentatie bottom-up per fabriek en per lijnklasse (C14).</li>
        <li>Baten-doel aangescherpt: OEE-doel {OEE_T}%, 60% verkoopbaar; de voorzichtige raming blijft als gevoeligheid.</li>
        <li>OEE-definitie, Maximo-koppeling in 2027, Sales als eigenaar van het volume, poortcriteria, aannameregister (C4, C5, C6, C9, C13).</li>
      </ol>
      <p class="small" style="margin-top:3mm">Brug V6 → V7 per regel: sync/04b-buca-v6-v7-bridge.md. Rekenmodel: deliverables/business-case/model_v7.py. V6 blijft ongewijzigd bewaard.</p></div>
  </div>
  {foot(7)}
</section>"""

html = f"""<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Business case Digitale Fabriek V7</title>
<style>{CSS}</style></head><body>{p1}{p2}{p3}{p4}{p5}{p6}{p7}</body></html>"""
open(HTML, "w", encoding="utf-8").write(html)
JS = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
      "await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);"
      "await p.pdf({path:process.argv[2],preferCSSPageSize:true,printBackground:true});await b.close();})();")
env = dict(os.environ)
env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
subprocess.run(["node", "-e", JS, HTML, PDF], check=True, env=env)
import pypdf  # noqa: E402
print("ok", PDF, "pages:", len(pypdf.PdfReader(PDF).pages))
