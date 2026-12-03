# Builds the 10-slide board deck: exports/buderus-board-deck.html, .pdf and .pptx (one image per slide + speaker notes).
# Slide canvas 1280 x 720 px = 13,33 x 7,5 inch, so 16 pt = 21,3 px. Body text is 22 px or larger.
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (MODEL, BESLUITEN, FONTFACE, TOKENS, DIAGRAM_CSS, EXPORTS, m, arch_diagram, roadmap_diagram,  # noqa: E402
                    gate_diagram, cashflow_chart, render_pdf, screenshot_pages)

D, B, S = MODEL, MODEL["base"], MODEL["sensitivity"]

CSS = FONTFACE.replace("FONTS", "assets/fonts") + TOKENS + DIAGRAM_CSS + """
@page{size:1280px 720px;margin:0}
html,body{margin:0;background:#fff}
body{font-family:"IBM Plex Sans",Arial,sans-serif;color:var(--text-primary);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.slide{width:1280px;height:720px;position:relative;overflow:hidden;padding:44px 56px 0;box-sizing:border-box;break-after:page;background:#fff}
.eyebrow{font-size:16px;letter-spacing:.08em;text-transform:uppercase;color:var(--interactive);font-weight:600}
h1{font-weight:400;font-size:36px;line-height:1.18;margin:6px 0 22px;max-width:1150px}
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
h1.one{font-size:34px}
.strip{display:grid;grid-template-columns:1.2fr 1fr 1fr 1fr;gap:12px;margin-bottom:12px}
.strip div{background:var(--layer);padding:8px 14px;font-size:21.5px;line-height:1.3}
ol.dec.tight li{padding:5px 0;line-height:1.3}
ul.b{margin:0;padding-left:24px} ul.b li{margin-bottom:6px}
.src{font-size:15px;color:var(--text-helper);margin-top:8px}
.cols5{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.cols5 .card{padding:12px 14px} .cols5 .card h3{font-size:22px} .cols5 .card p{font-size:21.5px;line-height:1.32}
"""

TOTAL = 10


def slide(n, section, title, content, notes, h1cls=""):
    return dict(n=n, notes=notes, html=f"""
<section class="slide"><div class="eyebrow">{section}</div><h1 class="{h1cls}">{title}</h1>{content}
<div class="foot"><span>Buderus · Point of View CIO · Raad van Bestuur, 16 december 2026 · fictieve casus, Groep 3</span><span>{n} / {TOTAL}</span></div></section>""")


dec = '<ol class="dec">' + "".join(f"<li><span><b>{b['titel']}.</b> {b['tekst']}</span></li>" for b in BESLUITEN) + "</ol>"
SL = []

# 1 -------------------------------------------------------------------------
SL.append(slide(1, "01 · Besluiten gevraagd",
                "Wij vragen vandaag vijf besluiten: één digitaal fundament voor de groep, lokale regie in elke fabriek", dec,
                "Antwoord eerst. Elk besluit hoort bij een later deel: 1 architectuur (slide 7), 2 governance (slide 5), 3 business case en roadmap "
                "(slides 3 en 9), 4 risico's (slide 6), 5 mensen (slide 8). De RvC heeft budget goedgekeurd; de vraag is hoe en onder welke voorwaarden "
                "we het uitgeven. De poorten tussen de batches voeren besluit 3 uit; het zijn geen extra bestuursbesluiten."))

# 2 -------------------------------------------------------------------------
c2 = f"""
<div class="grid3" style="margin-bottom:16px">
 <div class="card"><h3>Situatie</h3><p>De vraag groeit door de energietransitie. Een pilot in één fabriek toont dat sensordata voorspellend onderhoud en betere kwaliteit mogelijk maakt.</p></div>
 <div class="card"><h3>Complicatie</h3><p>OT is bedrijfskritisch en per fabriek anders: 120 lijnen, 18 legacy-lijnen op Windows XP, geen OT-DMZ, leveranciers met eigen tunnels en te weinig data- en OT/IT-vaardigheden.</p></div>
 <div class="card"><h3>Antwoord</h3><p>Standaardiseer het fundament op groepsniveau. Fabrieken passen het toe binnen hun OT-, veiligheids- en continuïteitsgrenzen. Schaal per batch, alleen na bewijs.</p></div>
</div>
<div class="key"><b>Kernspanning opgelost met één knip:</b> centraal wat gedeeld kan worden (platform, datamodel, OT-DMZ-patroon, securitystandaarden), lokaal wat moet blijven draaien (besturing, MES, edge, go/no-go van de plantmanager).</div>
<p class="b" style="margin-top:12px">Resultaat: van één pilot naar 120 gekoppelde lijnen in drie batches; OEE van 65% naar 68%; € {m(D['full_runrate'])} mln baten per jaar bij volledige uitrol.</p>"""
SL.append(slide(2, "02 · Management summary", "De pilot werkt, maar schaalt niet vanzelf: de bottleneck is de IT/OT-grens, niet het AI-model", c2,
                "Situatie, complicatie, antwoord. De vraag van de CEO: hoe optimaliseren we de IT/OT-besturing zodat data, AI en IoT structureel in "
                "productie en onderhoud komen, met grip op veiligheid, continuïteit en schaalbaarheid. Twee alternatieven wijzen we af: nu overal uitrollen "
                "(maakt van één pilot 120 risico's op vlakke netwerken) en elke fabriek laten kiezen (tien platforms, geen herbruikbare modellen)."))

# 3 -------------------------------------------------------------------------
sens = [("Basis", "basis"), ("25% i.p.v. 50% verkoopbaar", "verkoopbaar_25"), ("OEE +2 i.p.v. +3 punten", "oee_2pt"), ("Uitrol 1 jaar later", "vertraging_1jr")]
c3 = f"""
<div class="kpis">
 <div class="kpi"><div class="v">€ 48 mln</div><div class="l">investering in 3 tranches: € 15 / 23 / 10 mln</div></div>
 <div class="kpi"><div class="v">€ {m(D['full_runrate'])} mln</div><div class="l">baten per jaar vanaf 2030</div></div>
 <div class="kpi"><div class="v">{m(B['payback'])} jaar</div><div class="l">terugverdientijd</div></div>
 <div class="kpi"><div class="v">€ {m(B['npv5'])} mln</div><div class="l">NCW 2027–2031 bij 8%</div></div>
</div>
<div class="grid2" style="grid-template-columns:1.05fr 1fr;gap:32px">
 <div><div style="font-size:19px;font-weight:600;margin-bottom:2px">Netto kasstroom per jaar, € mln</div>{cashflow_chart(560, 250, 17)}</div>
 <div><table><tr><th>Gevoeligheid</th><th class="n">Terugverdientijd</th><th class="n">NCW 5 jr</th></tr>
 {''.join(f'<tr class="{"key" if k=="basis" else ""}"><td>{a}</td><td class="n">{m(S[k]["payback"])} jr</td><td class="n">{m(S[k]["npv5"])}</td></tr>' for a,k in sens)}</table>
 <div class="flag" style="margin-top:12px">Stoppen na poort 1 kost hooguit € 16–22 mln. De casus geeft geen pilotcijfers: baten zijn aannames en benchmarks.</div></div>
</div>"""
SL.append(slide(3, "03 · Business case & kansen", "€ 48 mln in drie tranches, terugverdiend in 3,4 jaar; de poorten begrenzen het verlies", c3,
                "Business case V6. Ten opzichte van V5 (€ 37 mln, 2,5 jaar) volgen de cijfers nu de roadmap: baten pas na livegang, toepassingen na elkaar, "
                "en € 11 mln aan kosten die V5 miste (OT-nulmeting, batenmeting, MES-sjabloon, legacy-integratie, security- en continuïteitstests, training). "
                "Voor de CFO: de grootste gevoeligheid is de vraag. Bij 25% verkoopbaar is de NCW over vijf jaar licht negatief; daarom valideren Sales en "
                "Finance dit vóór poort 1. Neerwaarts scenario (alle drie ongunstig): 6,8 jaar. Stoppen na batch 1: € 16 mln (basis) tot € 22 mln uitgegeven; "
                "drie fabrieken houden voorspellend onderhoud en live OEE."))

# 4 -------------------------------------------------------------------------
uc = D["usecase_runrate"]
c4 = f"""
<div class="grid2" style="grid-template-columns:1.1fr 1fr;gap:32px">
 <div><table><tr><th>Toepassing</th><th>Live</th><th class="n">€ mln/jaar</th></tr>
  <tr><td>Voorspellend onderhoud</td><td>2027</td><td class="n">{m(uc['Voorspellend onderhoud'])}</td></tr>
  <tr><td>Live OEE per lijn</td><td>2027</td><td class="n">{m(uc['Live OEE'])}</td></tr>
  <tr><td>AI-kwaliteitscontrole</td><td>2028</td><td class="n">{m(uc['AI-kwaliteitscontrole'])}</td></tr>
  <tr><td>AI-energieoptimalisatie</td><td>2029</td><td class="n">{m(uc['AI-energieoptimalisatie'])}</td></tr>
  <tr class="key"><td>Totaal bij volledige uitrol</td><td></td><td class="n">{m(D['full_runrate'])}</td></tr></table>
  <p class="b" style="margin-top:14px"><b>AI Canvas:</b> elke toepassing voorspelt, de mens oordeelt. De monteur beslist over ingrijpen; advies wordt een werkorder in Maximo.</p></div>
 <div><div style="font-size:22px;font-weight:600;margin-bottom:8px">Gartner-trends 2026: onze top 3</div>
  <ul class="b" style="font-size:22px">
   <li><b>Physical AI</b>: conditiebewaking nu; autonoom handelen pas na veiligheidsvalidatie</li>
   <li><b>AI Security Platforms</b>: modellen op 120 lijnen beveiligen; vult OT-segmentatie aan</li>
   <li><b>Domain-Specific Language Models</b>: onderhoudskennis voor monteurs, nooit voor besturing</li></ul>
  <p class="src">Selectie van de groep uit tien trends (Gartner, 2025); motivering per trend in bijlage C van de PoV.</p></div>
</div>"""
SL.append(slide(4, "03 · Business case & kansen", "Vier toepassingen op één platform; de waarde ontstaat bij onderhoud en productie, niet in IT", c4,
                "Business Model Canvas: de klant is intern (plantmanagement, onderhoud, operators, kwaliteit). Waarde: minder stilstand, hogere OEE, minder "
                "afkeur, lagere energiekosten zonder risico voor continuïteit. Gartner top 3 met motivering; Preemptive Cybersecurity is het alternatief dat "
                "de groep overweegt vanwege de XP-lijnen. Andere trends (multiagent systems, AI supercomputing, geopatriation) zijn niet het knelpunt van Buderus."))

# 5 -------------------------------------------------------------------------
c5 = f"""
<div style="font-size:19px">{gate_diagram()}</div>
<div class="grid2" style="margin-top:12px;gap:24px;grid-template-columns:1fr 1.2fr">
 <div class="b" style="font-size:21.5px;line-height:1.36"><b>Mandaten.</b> Architecture &amp; Security Board beheert de standaarden en beslist over tijdgebonden uitzonderingen, na akkoord van de CISO op het restrisico. Business owner is eigenaar van de baten; Finance valideert. OT kan een test pauzeren. Eén register voor besluiten, risico's en uitzonderingen.</div>
 <table style="font-size:21.5px;line-height:1.2"><tr><th style="padding:4px 8px">Escalatie</th><th style="padding:4px 8px">Route</th></tr>
  <tr><td>Risico in fabriek</td><td>plantmanager pauzeert, OT onderzoekt</td></tr>
  <tr><td>Afwijking standaard</td><td>geen uitrol tot A&amp;SB beslist</td></tr>
  <tr><td>Security &gt; bereidheid</td><td>CISO blokkeert → SG → Raad</td></tr>
  <tr><td>Baten of budget</td><td>SG; buiten mandaat → Raad</td></tr>
  <tr><td>Incident meer fabrieken</td><td>COO, CIO, CISO; SG herstel</td></tr></table>
</div>"""
SL.append(slide(5, "04 · IT governance, risk & compliance", "De Steering Group adviseert, de Raad geeft vrij, de fabriek houdt een veto", c5, h1cls="one", notes=
                "Governance tussen Operations, Business, Finance, IT en OT, in lijn met boarddeck v3 en het governancevoorstel van de groep. Rollen zijn bewust "
                "gescheiden: de Steering Group beoordeelt en adviseert, de Raad geeft financiering per tranche vrij, de plantmanager beslist over lokale "
                "operationele vrijgave. Geen centraal besluit heft een lokale stop om veiligheid of continuïteit op. Een security-uitzondering vraagt eerst "
                "bevestiging van de CISO dat het restrisico binnen de risicobereidheid blijft; wie de uitzondering vraagt, keurt hem niet goed. "
                "Steering Group maandelijks, voorgesteld voorgezeten door de COO met de CIO als vicevoorzitter. PI-planning per kwartaal met de fabrieken; "
                "die neemt geen investerings- of risicobesluiten. Haalt een toepassing de criteria niet, dan wordt ze aangepast, beperkt, uitgesteld of "
                "gestopt. COBIT 2019 is het kader achter de rollen; de RACI staat in bijlage E van de PoV."))

# 6 -------------------------------------------------------------------------
rk = [("Netwerksegmentatie", "OT-DMZ per fabriek; zones en conduits (IEC 62443)", "APO13, DSS05, BAI10"),
      ("Remote access", "Eén jump-host, MFA, tijdelijk, gelogd; OEM-tunnels dicht", "APO10, APO13, DSS05"),
      ("Machine- en sensorintegratie", "OT-beoordeling vooraf; alleen-lezen via edge", "BAI02, BAI03, BAI10"),
      ("Patch- en changemanagement", "OT-changeprocedure, terugvalplan; XP isoleren", "BAI06, BAI10, DSS01"),
      ("Leveranciersafhankelijkheid", "Exit- en data-exporteisen; OPC UA, MQTT", "APO10, APO12, APO05"),
      ("Data-integriteit", "Herkomst, kwaliteitsregels, modelmonitoring", "APO14, BAI10, MEA02"),
      ("Productiecontinuïteit", "Besturing en MES lokaal; edge buffert; go/no-go", "EDM03, DSS01, DSS04"),
      ("Privacy", "Privacytoets vóór cloud-uitwisseling; minimalisatie", "APO14, APO13, MEA03")]
c6 = ('<table><tr><th>Risico uit de casus</th><th>Maatregel</th><th>COBIT 2019</th></tr>' +
      "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rk) + "</table>"
      '<p class="b" style="margin-top:12px;font-size:21.5px"><b>Restrisico:</b> XP-lijnen blijven onpatchbaar tot vervanging; poort 1 rust op hooguit zes maanden meetdata.</p>')
SL.append(slide(6, "04 · IT governance, risk & compliance", "De grootste risico's zitten op de IT/OT-grens; elk heeft een maatregel en een COBIT-eigenaar", c6,
                "Prioriteit volgens de risicoslide van de groep: 1 cyberaanval via de OT/IT-grens, 2 productiestilstand door een koppeling, 3 baten niet "
                "aantoonbaar, 4 legacy niet veilig te koppelen, 5 skills en adoptie, 6 onbetrouwbare data of AI-advies, 7 leveranciersafhankelijkheid. "
                "COBIT zegt wie beslist en verantwoordt; IEC 62443 zegt hoe we OT technisch beveiligen. Privacy is een vrijgavevoorwaarde."))

# 7 -------------------------------------------------------------------------
c7 = f"""
<div class="key" style="font-size:21.5px;padding:8px 18px;margin-bottom:12px"><b>Keuze: hybride en federatief.</b> Cloud-centraal faalt op continuïteit; lokaal per fabriek faalt op schaal.
<br><b>Groep:</b> platform, datamodel, OT-DMZ-patroon, edge-stack, MES-sjabloon. <b>Fabriek:</b> PLC/SCADA, sensoren, go/no-go.</div>
<div style="font-size:19px">{arch_diagram()}</div>"""
SL.append(slide(7, "05 · Future state architecture & IT org design", "Besturing blijft lokaal, intelligentie centraal, met een harde grens ertussen", c7,
                h1cls="one", notes=
                "Expliciete keuze edge/cloud/hybride (R4): hybride en federatief. Eén groepsplatform met inname, lakehouse, ISA-95-datamodel met één "
                "OEE-definitie, MLOps en cockpit. MES draait lokaal vanuit een groepssjabloon, zodat productie doorgaat bij uitval van het netwerk; het "
                "centrale MES uit het groepsconcept vervalt. De runway loopt één batch vooruit: 2027 startplatform en OT-nulmeting, 2028 MES-sjabloon en "
                "OT-DMZ in alle fabrieken, 2029 legacy isoleren en alleen-lezend koppelen. Business Activity Model onderbouwt de knip."))

# 8 -------------------------------------------------------------------------
c8 = """
<div class="grid3" style="margin-bottom:20px">
 <div class="card"><h3>Zelf bouwen</h3><p>OT/IT-integratie, OT-security, data-engineering en productownership vanuit Operations.</p></div>
 <div class="card"><h3>Kopen</h3><p>Platform, cloud en edge, sensoren en camera's, standaardtraining.</p></div>
 <div class="card"><h3>Lenen</h3><p>AI-specialisten en een implementatiepartner, met verplichte kennisoverdracht.</p></div>
</div>
<div class="grid2" style="gap:32px">
 <ul class="b"><li><b>Centraal:</b> één release train "Digital Operations" met productteams per toepassing en platformteams; data- en AI-team van ±15 mensen.</li>
  <li><b>Per fabriek:</b> een digital champion en een vaste OT-engineer; de plantmanager is eigenaar van adoptie.</li></ul>
 <ul class="b"><li><b>Leerpad:</b> 2027 meten en meeontwerpen, 2028 training per batch, 2029 borgen in HR.</li>
  <li><b>Talent:</b> loopbaanpad monteur → OT/IT-integrator, rotatie fabriek ↔ Group IT; € 6 mln plus € 0,5 mln per jaar.</li></ul>
</div>"""
SL.append(slide(8, "05 · Future state architecture & IT org design", "Een centraal team plus een champion in elke fabriek; wat de machines raakt, bouwen we zelf", c8,
                "Rollen: Group IT bouwt platform en standaarden; plantmanagement eigenaar van adoptie en go/no-go; engineering/OT eigenaar van integratie en "
                "segmentatie; agile teams leveren toepassingen; security toetst onafhankelijk, ook op OT. Talentmanagement en skills (R6, R7): eerst meten in "
                "alle tien fabrieken, dan bouwen. Succes is niet het aantal trainingsuren, maar of teams toepassingen zelf kunnen beoordelen, beheren en veilig aanpassen."))

# 9 -------------------------------------------------------------------------
SL.append(slide(9, "06 · Program structure & roadmap", "Drie batches, twee poorten: elke stap bewijst zich vóór de volgende tranche",
                f'<div style="font-size:18px">{roadmap_diagram()}</div>', h1cls="one", notes=
                "De leidende roadmap van de groep. Batch 1 (pilot + 2 fabrieken, 30 lijnen) gaat medio 2027 live; poort 1 eind 2027 op waarde, risico en "
                "gereedheid; dan de standaardlijnen in de overige 7 fabrieken in 2028; poort 2 eind 2028; dan de 18 legacy-lijnen in 2029. Uitkomst van elke "
                "poort: doorgaan, aanpassen, opschalen of stoppen. SAFe-levercyclus: prioriteren, PI-plan, bouwen, valideren, meten, leren, aanpassen."))

# 10 ------------------------------------------------------------------------
c10 = f"""
<div class="strip"><div><b>Verandering:</b> operators ontwerpen mee; adoptie is poortcriterium</div>
 <div><b>Januari:</b> Steering Group, risicobereidheid, OT-nulmeting</div>
 <div><b>Februari:</b> platformkeuze, pilotcijfers, champions</div>
 <div><b>Maart:</b> PI-planning, go/no-go batch 1</div></div>
{dec.replace('class="dec"', 'class="dec tight"')}"""
SL.append(slide(10, "06 · Program structure & roadmap", "Onze vraag: neem vandaag de vijf besluiten, dan start batch 1 in januari", c10,
                "Afsluiting. Herhaal de vijf besluiten woord voor woord zoals op slide 1. Eerste honderd dagen: januari Steering Group en risicobereidheid, "
                "start OT-nulmeting in alle tien fabrieken, OEM-tunnels dicht in batch 1; februari platformkeuze, pilotcijfers controleerbaar (nulmeting OEE, "
                "stilstand, hersteltijd, vals-positieven), tien champions benoemd; maart eerste PI-planning, privacytoets en go/no-go van de plantmanagers van batch 1."))

html = f"""<!doctype html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=1280">
<title>Buderus board deck</title><style>{CSS}</style></head><body>{''.join(s['html'] for s in SL)}</body></html>"""
out = os.path.join(EXPORTS, "buderus-board-deck.html")
open(out, "w", encoding="utf-8").write(html)
render_pdf(out, os.path.join(EXPORTS, "buderus-board-deck.pdf"))
img_dir = os.path.join(EXPORTS, "build", "deck")
os.makedirs(img_dir, exist_ok=True)
screenshot_pages(out, os.path.join(img_dir, "slide"), 1280, 720)

# pptx: one picture per slide + speaker notes (for import into Google Slides / PowerPoint)
from pptx import Presentation  # noqa: E402
from pptx.util import Emu  # noqa: E402
prs = Presentation()
prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)
for s in SL:
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    sl.shapes.add_picture(os.path.join(img_dir, f"slide-{s['n']:02d}.png"), 0, 0, prs.slide_width, prs.slide_height)
    sl.notes_slide.notes_text_frame.text = s["notes"]
prs.save(os.path.join(EXPORTS, "buderus-board-deck.pptx"))
import pypdf  # noqa: E402
print("slides:", len(pypdf.PdfReader(os.path.join(EXPORTS, "buderus-board-deck.pdf")).pages))
