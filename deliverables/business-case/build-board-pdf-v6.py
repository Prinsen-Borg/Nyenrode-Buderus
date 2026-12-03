# Bouwt v6-business-case-board.html en .pdf (6 pagina's, board-niveau) uit model_v6.py.
# Run: python3 build-board-pdf-v6.py   (vereist Node met Playwright + Chromium)
# V6 = V5 gekalibreerd op de leidende roadmap 2027-2029 en op governance, architectuur en mensen (sync/ stap 1-5).
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import model_v6 as M  # noqa: E402

D = M.out
B = json.load(open(os.path.join(ROOT, "sync", "besluiten.json"), encoding="utf-8"))["besluiten"]
HTML = os.path.join(HERE, "v6-business-case-board.html")
PDF = os.path.join(HERE, "v6-business-case-board.pdf")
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
@page { size: A4 landscape; margin: 14mm 16mm; }
:root { --ink:#161616; --sec:#525252; --help:#6f6f6f; --line:#e0e0e0; --layer:#f4f4f4; --blue:#0f62fe; --blue-bg:#edf5ff;
        --amber-bg:#fcf4d6; }
* { box-sizing:border-box; }
html,body { margin:0; background:#fff; color:var(--ink); font-family:"IBM Plex Sans","Helvetica Neue",Arial,sans-serif; font-size:9.6pt; line-height:1.4; -webkit-print-color-adjust:exact; print-color-adjust:exact; }
.page { page-break-after:always; height:181mm; position:relative; overflow:hidden; }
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


def foot(n):
    return ('<div class="foot"><span>Buderus · Business case Digitale Fabriek V6 · ter besluitvorming Raad van Bestuur 16 december 2026 · '
            f'bedragen in € miljoen · fictieve casus</span><span>{n}</span></div>')


def row(label, vals, cls="", tot=True):
    cells = "".join(f'<td class="n">{m(v)}</td>' for v in vals)
    t = f'<td class="n">{m(sum(vals))}</td>' if tot else '<td></td>'
    return f'<tr class="{cls}"><td>{label}</td>{cells}{t}</tr>'


dec_html = "".join(f"<li><span><b>{b['titel']}.</b> {b['tekst']}</span></li>" for b in B)
sens = D["sensitivity"]

# -------- p1 titel + management summary --------
p1 = f"""
<section class="page title">
  <div class="band"></div>
  <div class="eyebrow">Buderus · Point of View CIO · ter besluitvorming · versie 6</div>
  <h1>Business case Digitale Fabriek 2027–2029: € 48 mln in drie tranches, terugverdiend in 3,4 jaar</h1>
  <p class="lead">Aan de Raad van Bestuur (Bert Smit, CEO; Hubert Zwiers, CFO), ter info aan de Raad van Commissarissen. Van Louw Fokker, CIO.
  Directieoverleg 16 december 2026. V6 vervangt V5: de cijfers volgen nu de roll-outroadmap 2027–2029 en bevatten de kosten van governance, beveiliging, architectuur-runway en het mensenprogramma.</p>
  <div class="kpis">
    <div class="kpi"><div class="v">€ {m(D['invest_total'],0)} mln</div><div class="l">investering, 3 tranches (€ 15 / 23 / 10 mln)</div></div>
    <div class="kpi"><div class="v">€ {m(D['full_runrate'])} mln</div><div class="l">baten per jaar bij volledige uitrol (vanaf 2030)</div></div>
    <div class="kpi"><div class="v">{jr(base['payback'])}</div><div class="l">terugverdientijd vanaf 1 januari 2027</div></div>
    <div class="kpi"><div class="v">€ {m(base['npv5'])} mln</div><div class="l">netto contante waarde 2027–2031 (8%)</div></div>
    <div class="kpi"><div class="v">€ {m(-base['net'][0],0)} mln</div><div class="l">maximaal risico als we na poort 1 stoppen</div></div>
  </div>
  <div class="cols" style="grid-template-columns:1.15fr 1fr">
    <div>
      <h2>Vijf besluiten die wij u vragen</h2>
      <ol class="dec">{dec_html}</ol>
    </div>
    <div>
      <h2>Wat verandert ten opzichte van V5</h2>
      <ul style="margin:0;padding-left:5mm">
        <li><b>Volgorde van de roadmap.</b> Voorspellend onderhoud en live OEE in 2027 (pilot + 2 fabrieken), AI-kwaliteit in 2028, AI-energie in 2029. Elke batch gaat halverwege het jaar live.</li>
        <li><b>Tranches per batch.</b> € 15 / 23 / 10 mln in plaats van € 20 / 12 / 5 mln: de grootste batch (7 fabrieken) valt in 2028.</li>
        <li><b>€ 11 mln aan kosten die V5 miste:</b> OT-nulmeting, batenmeting, MES-sjabloon, legacy-integratie, security- en continuïteitstests, extra training; € 1,5 mln per jaar extra runkosten.</li>
        <li><b>Gevolg:</b> terugverdientijd 3,4 in plaats van 2,5 jaar; NCW over vijf jaar € 29,8 mln.</li>
      </ul>
      <div class="flag" style="margin-top:4mm"><b>Geen pilotcijfers.</b> De casus geeft geen meetresultaten van de pilot. Baten zijn aannames en openbare benchmarks; batch 1 levert de eerste gemeten waarden en poort 1 toetst ze.</div>
    </div>
  </div>
  {foot(1)}
</section>"""

# -------- p2 aannames --------
assm = [
    ("Fabrieken / lijnen", "10 / 120 (102 standaard, 18 legacy)", "aanname", "Groepsconcept; ongewijzigd sinds V2"),
    ("Omzet alle fabrieken", "€ 2,0 mld", "aanname", "Past tussen peers: Ariston € 2,7 mld, BDR Thermea € 1,9 mld (bron)"),
    ("OEE vandaag → doel", "65% → 68% (+5% capaciteit)", "aanname", "Typisch 60–67%, world class 85% (bron)"),
    ("Verkoopbaar deel extra capaciteit", "50%", "aanname", "Sales valideert vóór poort 1"),
    ("Brutomarge op extra omzet", "47%", "bron", "Materiaal ≈ 45% van omzet (Ariston)"),
    ("Onderhoud / afkeur / energie", "€ 40 / 40 / 30 mln; −10% / −20% / −8%", "bron", "Deloitte; P&G; IEA"),
    ("Batch 1", "3 fabrieken, 30 standaardlijnen, live medio 2027", "roadmap", "Pilot + 2 fabrieken"),
    ("Volgende batches", "7 fabrieken, 72 standaardlijnen, live in 2028", "roadmap", "Standaardlijnen"),
    ("Legacy-batch", "18 lijnen, live in 2029", "roadmap", "Isoleren, read-only koppelen"),
    ("Halfjaareffect", "50% van het jaar waarin een batch live gaat", "aanname", "Nieuw in V6"),
    ("Discontovoet / afschrijving", "8% / 5 jaar", "bron / aanname", "WACC 7,9% (KPMG)"),
]
cov_rows = ""
names = {"output": "Meer output (VO + live OEE)", "onderhoud": "Lager onderhoud (VO)", "kwaliteit": "Minder afkeur (AI-kwaliteit)", "energie": "Lagere energie (AI-energie)"}
for k, v in D["coverage"].items():
    cov_rows += f"<tr><td>{names[k]}</td>" + "".join(f'<td class="n">{round(x*100)}%</td>' for x in v) + "</tr>"
p2 = f"""
<section class="page">
  <div class="eyebrow">2 · Uitgangspunten</div>
  <h1>Dezelfde aannames als V5, nu in het tempo van de roadmap</h1>
  <p class="lead">De volledige baten per jaar blijven € 37,9 mln. Wat V6 verandert, is wanneer ze binnenkomen: per batch, per toepassing en pas na livegang.</p>
  <div class="cols" style="grid-template-columns:1.25fr 1fr">
    <div>
      <h2>Aannames</h2>
      <table><tr><th>Aanname</th><th>Waarde</th><th>Label</th><th>Onderbouwing</th></tr>
      {''.join(f'<tr><td>{a}</td><td>{b}</td><td class="small">{c}</td><td class="small">{d}</td></tr>' for a,b,c,d in assm)}
      </table>
    </div>
    <div>
      <h2>Deel van de volle baten dat per jaar binnenkomt</h2>
      <table><tr><th>Hefboom</th>{''.join(f'<th class="n">{y}</th>' for y in YRS)}</tr>{cov_rows}</table>
      <p class="small" style="margin-top:2mm">Voorbeeld 2027: 3 van 10 fabrieken × 85% standaardlijnen × half jaar = 13%. V5 rekende 20 / 60 / 100% voor alle vier de hefbomen tegelijk, ook voor energie in 2027.</p>
      <h2 style="margin-top:4mm">Waarde per toepassing bij volledige uitrol</h2>
      <table><tr><th>Toepassing</th><th>Live vanaf</th><th class="n">€ mln/jaar</th></tr>
        <tr><td>Voorspellend onderhoud</td><td>2027</td><td class="n">{m(D['usecase_runrate']['Voorspellend onderhoud'])}</td></tr>
        <tr><td>Live OEE per lijn</td><td>2027</td><td class="n">{m(D['usecase_runrate']['Live OEE'])}</td></tr>
        <tr><td>AI-kwaliteitscontrole</td><td>2028</td><td class="n">{m(D['usecase_runrate']['AI-kwaliteitscontrole'])}</td></tr>
        <tr><td>AI-energieoptimalisatie</td><td>2029</td><td class="n">{m(D['usecase_runrate']['AI-energieoptimalisatie'])}</td></tr>
        <tr class="tot"><td>Totaal</td><td></td><td class="n">{m(D['full_runrate'])}</td></tr>
      </table>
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
  <h1>Twee jaar investeren, vanaf 2029 een positieve kasstroom van € 16–29 mln per jaar</h1>
  <p class="lead">Kasstroom vóór belasting. Vijf jaar in beeld, omdat de laatste batch pas in 2029 live gaat en de volle baten vanaf 2030 binnenkomen.</p>
  <div class="cols" style="grid-template-columns:1.2fr 1fr">
    <div><h2>Kasstroom</h2><table>{hdr}{cash}</table>
      <p class="small" style="margin-top:2mm">Terugverdientijd {jr(base['payback'])} (voorjaar 2030). NCW 2027–2029: € {m(base['npv3'])} mln; NCW 2027–2031: € {m(base['npv5'])} mln.</p></div>
    <div><h2>Effect op de winst- en verliesrekening</h2><table>{hdr}{pl}</table>
      <div class="box" style="margin-top:4mm"><b>Voor de CFO.</b> Het EBITDA-effect is vanaf 2028 positief; het EBIT-effect ook, omdat de investering in vijf jaar wordt afgeschreven. Runkosten (€ 8,5 mln per jaar vanaf 2030) lopen door na het programma.</div></div>
  </div>
  {foot(3)}
</section>"""

# -------- p4 investering en tranches --------
inv_rows = ""
for l in D["invest_lines"]:
    cls = "new" if l["origin"].startswith("nieuw") else ""
    inv_rows += f'<tr class="{cls}"><td>{l["line"]}</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in l["years"]) + f'<td class="n">{m(l["total"])}</td><td class="n">{m(l["v5"])}</td></tr>'
inv_rows += '<tr class="tot"><td>Totaal investering = tranches</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in D["invest_year"]) + f'<td class="n">{m(D["invest_total"])}</td><td class="n">37,0</td></tr>'
run_rows = "".join(f'<tr class="{"new" if r["origin"].startswith("nieuw") else ""}"><td>{r["line"]}</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in r["years"]) + "</tr>" for r in D["run_lines"])
run_rows += '<tr class="tot"><td>Totaal runkosten</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in D["run_year"]) + "</tr>"
p4 = f"""
<section class="page tight">
  <div class="eyebrow">4 · Investering en tranches</div>
  <h1>Elke tranche hoort bij één batch en wordt pas vrijgegeven na de poort</h1>
  <div class="cols" style="grid-template-columns:1.45fr 1fr">
    <div><h2>Investering per jaar (amber = nieuw in V6)</h2>
      <table><tr><th>€ mln</th><th class="n">2027</th><th class="n">2028</th><th class="n">2029</th><th class="n">Totaal</th><th class="n">V5</th></tr>{inv_rows}</table>
      <h2 style="margin-top:3mm">Runkosten per jaar</h2>
      <table><tr><th>€ mln</th>{''.join(f'<th class="n">{y}</th>' for y in YRS)}</tr>{run_rows}</table></div>
    <div><h2>Tranches en poorten</h2>
      <table><tr><th>Tranche</th><th class="n">€ mln</th><th>Vrijgave</th></tr>
        <tr><td>1 · Batch 1: pilot + 2 fabrieken</td><td class="n">15</td><td>Besluit Raad 16 dec 2026</td></tr>
        <tr><td>2 · Volgende batches: 7 fabrieken</td><td class="n">23</td><td>Poort 1, eind 2027</td></tr>
        <tr><td>3 · Legacy-batch: 18 lijnen</td><td class="n">10</td><td>Poort 2, eind 2028</td></tr></table>
      <p class="small" style="margin-top:2mm">Poortcriteria: <b>waarde</b> (Finance valideert gemeten OEE, stilstand en juistheid van AI-meldingen), <b>risico</b> (CISO en OT: geen OT-incidenten door het programma, uitzonderingen binnen de risicobereidheid), <b>gereedheid</b> (plantmanager: OT-nulmeting, OT-DMZ, opleiding, onderhoudsvensters).
      Uitkomst: doorgaan, aanpassen, opschalen of stoppen. De Steering Group adviseert, de Raad besluit; de plantmanager houdt zijn eigen go/no-go.</p>
      <div class="flag" style="margin-top:3mm"><b>Open.</b> De casus noemt het bedrag dat de RvC heeft goedgekeurd niet. Ligt dat onder € 48 mln, dan schuift tranche 3 (legacy) naar een apart besluit.</div></div>
  </div>
  {foot(4)}
</section>"""

# -------- p5 gevoeligheid en neerwaarts scenario --------
sl = [("Basis", "basis"), ("Vraag lager: 25% i.p.v. 50% verkoopbaar", "verkoopbaar_25"), ("OEE +2 i.p.v. +3 punten", "oee_2pt"),
      ("Uitrol 1 jaar later", "vertraging_1jr"), ("Kosten 25% hoger", "kosten_plus_25")]
srows = "".join(f'<tr class="{"key" if k=="basis" else ""}"><td>{a}</td><td class="n">{jr(sens[k]["payback"])}</td><td class="n">{m(sens[k]["npv5"])}</td></tr>' for a, k in sl)
dn = D["downside"]
p5 = f"""
<section class="page">
  <div class="eyebrow">5 · Risico voor de CFO</div>
  <h1>De poorten begrenzen het verlies: stoppen na batch 1 kost hooguit € 16–22 mln</h1>
  <div class="cols">
    <div><h2>Gevoeligheid: de drie aannames die het meest tellen</h2>
      <table><tr><th>Scenario</th><th class="n">Terugverdientijd</th><th class="n">NCW 5 jaar</th></tr>{srows}</table>
      <p class="small" style="margin-top:2mm">Vraag is de grootste gevoeligheid: kan maar een kwart van de extra output verkocht worden, dan is de NCW over vijf jaar licht negatief. Sales en Finance valideren dit vóór poort 1.</p></div>
    <div><h2>Neerwaarts scenario</h2>
      <p style="margin:0 0 2mm">{dn['desc']}, zonder in te grijpen: terugverdientijd {jr(dn['payback'])}, NCW 5 jaar € {m(dn['npv5'])} mln, NCW 7 jaar € {m(dn['npv7'])} mln.</p>
      <table><tr><th>€ mln</th>{''.join(f'<th class="n">{y}</th>' for y in YRS)}</tr>
        <tr><td>Cumulatief, neerwaarts</td>{''.join(f'<td class="n">{m(x)}</td>' for x in dn['cum'][:5])}</tr>
        <tr><td>Cumulatief, basis</td>{''.join(f'<td class="n">{m(x)}</td>' for x in base['cum'])}</tr></table>
      <div class="box" style="margin-top:4mm"><b>Daarom poorten.</b> In dit scenario toont poort 1 te weinig waarde. De Raad kiest dan aanpassen of stoppen. Stoppen na batch 1 betekent: € {m(-base['net'][0],0)} mln (basis) tot € {m(-dn['cum'][0],0)} mln (neerwaarts) uitgegeven, de drie fabrieken van batch 1 houden voorspellend onderhoud en live OEE (≈ € {m(D['stop_gate1']['batch1_runrate'])} mln baten per jaar), en het platform blijft bruikbaar.</div></div>
  </div>
  {foot(5)}
</section>"""

# -------- p6 bronnen --------
refs = [("Ariston Group (2026). FY 2025 results.", "Kostenstructuur, marge"), ("BDR Thermea Group (2026). Annual review 2025.", "Peer-schaal"),
        ("Deloitte (2024). Predictive maintenance [position paper].", "Onderhoud −5–10%, uptime +10–20%"),
        ("Manufacturing Digital (2024). How P&G cut scrap up to 20% with AI inspection.", "Afkeur −10–20%"),
        ("International Energy Agency (2025). Energy and AI.", "Energie −3–10%"), ("World Economic Forum (2025). Global Lighthouse Network 2025.", "Plafond: defecten −41%, energie −28%"),
        ("WorkTrek (2025); TeepTrak (2026). OEE benchmarks.", "OEE 60–67%, world class 85%"), ("Tractian (2025). The true cost of a condition monitoring program.", "Kosten per meetpunt"),
        ("KPMG (2026). Cost of capital study 2026.", "WACC 7,9%"), ("Siemens (2024). The true cost of downtime 2024.", "Stilstand ≈ 11% van omzet")]
p6 = f"""
<section class="page">
  <div class="eyebrow">6 · Bronnen en verantwoording</div>
  <h1>Openbare cijfers als plausibiliteitstoets, niet als pilotresultaat</h1>
  <div class="cols">
    <div><h2>Bronnen (volledige links: context/sources.md)</h2>
      <table><tr><th>Bron</th><th>Gebruikt voor</th></tr>{''.join(f'<tr><td>{a}</td><td class="small">{b}</td></tr>' for a,b in refs)}</table></div>
    <div><h2>Hoe V6 tot stand kwam</h2>
      <ol style="margin:0;padding-left:5mm">
        <li>Roll-outroadmap 2027–2029 is leidend (batches, volgorde van toepassingen, poorten).</li>
        <li>Governance en risico's: kosten voor batenmeting, value office en security- en continuïteitstests.</li>
        <li>Architectuur-runway: OT-nulmeting, MES-sjabloon, legacy-integratie.</li>
        <li>Mensen: training per batch, digital champions, doorlopend leren.</li>
      </ol>
      <p class="small" style="margin-top:3mm">Brug V5 → V6 per regel: sync/04-buca-v5-v6-bridge.md. Rekenmodel: deliverables/business-case/model_v6.py. V5 blijft ongewijzigd bewaard.</p></div>
  </div>
  {foot(6)}
</section>"""

html = f"""<!doctype html><html lang="nl"><head><meta charset="utf-8"><title>Business case Digitale Fabriek V6</title>
<style>{CSS}</style></head><body>{p1}{p2}{p3}{p4}{p5}{p6}</body></html>"""
open(HTML, "w", encoding="utf-8").write(html)
JS = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
      "await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);"
      "await p.pdf({path:process.argv[2],preferCSSPageSize:true,printBackground:true});await b.close();})();")
subprocess.run(["node", "-e", JS, HTML, PDF], check=True)
print("ok", PDF)
