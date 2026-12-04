# Round 2 (model V7). Builds the 10-slide board deck: exports/buderus-board-deck.html, .pdf and .pptx (one image per slide + speaker notes).
# Slide canvas 1280 x 720 px = 13,33 x 7,5 inch, so 16 pt = 21,3 px. Body text is 22 px or larger.
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (MODEL, BESLUITEN, FONTFACE, TOKENS, DIAGRAM_CSS, EXPORTS, m, arch_diagram, roadmap_diagram,  # noqa: E402
                    gate_diagram, cashflow_chart, render_pdf, screenshot_pages, EXPOSURE, EXPOSURE_COLS)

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
ol.dec.tight li{padding:3px 0;line-height:1.24;font-size:18.5px}
ol.dec li{font-size:21px}
.strip.sm div{font-size:19px;padding:6px 12px}
ul.b{margin:0;padding-left:24px} ul.b li{margin-bottom:6px}
.src{font-size:15px;color:var(--text-helper);margin-top:8px}
.cols5{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.tg{font-size:12px;letter-spacing:.03em;text-transform:uppercase;color:var(--flag);background:var(--flag-bg);padding:1px 5px;vertical-align:3px;font-weight:500;white-space:nowrap}
.tg.c{color:var(--blue-80);background:var(--blue-10)} .tg.g{color:#525252;background:#fff}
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
OEE_T = round(D["oee"]["target"] * 100)
OEE_B = round(D["oee"]["base"] * 100)
VZ = S["voorzichtig"]
IY = D["invest_year"]
ST = D["stop_gate1"]
jr = lambda x: "> 8 jr" if x is None else f"{m(x)} jr"
c2 = f"""
<div class="grid3" style="margin-bottom:16px">
 <div class="card"><h3>Situatie <span class="tg c">casus</span></h3><p>De vraag groeit door de energietransitie. Een pilot in één fabriek toont dat sensordata voorspellend onderhoud en betere kwaliteit mogelijk maakt.</p></div>
 <div class="card"><h3>Complicatie</h3><p>OT is bedrijfskritisch en per fabriek anders; er is een achterstand in data- en OT/IT-vaardigheden <span class="tg c">casus</span>. Vlakke netwerken, OEM-tunnels en 18 XP-lijnen <span class="tg g">groep</span>.</p></div>
 <div class="card"><h3>Antwoord</h3><p>Eerst een securitybasis in alle tien fabrieken (2027), dan opschalen per batch, alleen na bewijs. Fabrieken houden hun OT-grenzen.</p></div>
</div>
<div class="key"><b>Kernspanning opgelost met één knip:</b> centraal wat gedeeld kan worden (platform, datamodel, OT-DMZ-patroon, securitystandaarden), lokaal wat moet blijven draaien (besturing, MES, edge, go/no-go van de plantmanager).</div>
<p class="b" style="margin-top:12px">Resultaat: 120 gekoppelde lijnen eind 2029; OEE van {OEE_B}% naar {OEE_T}% <span class="tg">aanname</span>; € {m(D['full_runrate'])} mln baten per jaar vanaf 2030; terugverdiend in {m(B['payback'])} jaar.</p>"""
SL.append(slide(2, "02 · Management summary", "De pilot werkt, maar schaalt niet vanzelf: de bottleneck is de IT/OT-grens, niet het AI-model", c2,
                "Situatie, complicatie, antwoord. De vraag van de CEO: hoe optimaliseren we de IT/OT-besturing zodat data, AI en IoT structureel in "
                "productie en onderhoud komen, met grip op veiligheid, continuïteit en schaalbaarheid. Labels: 'casus' staat in de casus, 'groep' is "
                "input van de groep die de OT-nulmeting moet bevestigen, 'aanname' is een schatting met onderbouwing in het aannameregister (PoV bijlage H). "
                "Twee alternatieven wijzen we af: nu overal uitrollen (maakt van één pilot 120 risico's op vlakke netwerken) en elke fabriek laten kiezen "
                "(tien platforms, geen herbruikbare modellen)."))

# 3 -------------------------------------------------------------------------
sens = [("Basis", "basis"), ("Voorzichtig (OEE +3, 50%)", "voorzichtig"), ("25% i.p.v. 60% verkoopbaar", "verkoopbaar_25"),
        ("0% verkoopbaar", "verkoopbaar_0"), ("Uitrol 1 jaar later", "vertraging_1jr")]
c3 = f"""
<div class="kpis">
 <div class="kpi"><div class="v">€ {m(D['invest_total'])} mln</div><div class="l">investering, 3 tranches: € {m(IY[0])} / {m(IY[1])} / {m(IY[2])} mln</div></div>
 <div class="kpi"><div class="v">€ {m(D['full_runrate'])} mln</div><div class="l">baten per jaar vanaf 2030 (aannames)</div></div>
 <div class="kpi"><div class="v">{m(B['payback'])} jaar</div><div class="l">terugverdientijd</div></div>
 <div class="kpi"><div class="v">€ {m(B['npv5'])} mln</div><div class="l">NCW 2027–2031 bij 8%</div></div>
</div>
<div class="grid2" style="grid-template-columns:1fr 1.05fr;gap:28px">
 <div><div style="font-size:19px;font-weight:600;margin-bottom:2px">Netto kasstroom per jaar, € mln</div>{cashflow_chart(540, 240, 17)}</div>
 <div><table style="font-size:20px"><tr><th>Gevoeligheid</th><th class="n">Terugv.</th><th class="n">NCW 5 jr</th></tr>
 {''.join(f'<tr class="{"key" if k=="basis" else ""}"><td>{a}</td><td class="n">{jr(S[k]["payback"])}</td><td class="n">{m(S[k]["npv5"])}</td></tr>' for a,k in sens)}</table>
 <div class="flag" style="margin-top:10px;font-size:19px">Geen pilotcijfers in de casus. Ambitieus OEE-doel (70%, benchmark 60–67%): de vraag stijgt (casus), dus extra output is verkoopbaar. Stoppen na poort 1: € {m(ST['exposure'])} mln blootstelling; de securitybasis blijft.</div></div>
</div>"""
SL.append(slide(3, "03 · Business case & kansen", f"€ {m(D['invest_total'])} mln in drie tranches, eerst een jaar securitybasis, terugverdiend in {m(B['payback'])} jaar", c3,
                f"Business case V7. Twee wijzigingen ten opzichte van V6. Eén: 2027 is eerst het jaar van de securitybasis in alle tien fabrieken "
                f"(OT-monitoring, XP-isolatie, OT-DMZ overal, jump-host, getest herstel, NIS2); batch 1 gaat in Q3 2027 live. Met de baten-aannames van V6 kostte "
                f"dat een half jaar terugverdientijd (3,4 naar {m(VZ['payback'])} jaar). Twee: de baten gaan uit van een ambitieus doel, omdat de vraag door de energietransitie stijgt: "
                f"OEE van {OEE_B}% naar {OEE_T}% (+5 punten, boven de typische benchmark van 60–67%) en 60% van de extra output verkoopbaar. Daarmee "
                f"€ {m(D['full_runrate'])} mln baten per jaar en {m(B['payback'])} jaar terugverdientijd. Voor de CFO: het verkoopbare deel beslist de case; "
                f"Sales is eigenaar en bevestigt het bij elke poort. Bij 0% verkoop verdient de investering zich niet terug. Neerwaarts scenario (25% "
                f"verkoopbaar, een jaar later, kosten +15%): {m(D['downside']['payback'])} jaar. Stoppen na poort 1: € {m(ST['exposure'])} mln "
                f"(neerwaarts € {m(ST['exposure_downside'])} mln); de securitybasis van € {m(ST['security_baseline'])} mln blijft staan."))

# 4 -------------------------------------------------------------------------
uc = D["usecase_runrate"]
c4 = f"""
<div class="grid2" style="grid-template-columns:1.1fr 1fr;gap:32px">
 <div><table><tr><th>Toepassing</th><th>Live</th><th class="n">€ mln/jaar</th></tr>
  <tr><td>Voorspellend onderhoud</td><td>Q3 2027</td><td class="n">{m(uc['Voorspellend onderhoud'])}</td></tr>
  <tr><td>Live OEE per lijn</td><td>Q3 2027</td><td class="n">{m(uc['Live OEE'])}</td></tr>
  <tr><td>AI-kwaliteitscontrole</td><td>2028</td><td class="n">{m(uc['AI-kwaliteitscontrole'])}</td></tr>
  <tr><td>AI-energieoptimalisatie</td><td>2029</td><td class="n">{m(uc['AI-energieoptimalisatie'])}</td></tr>
  <tr class="key"><td>Totaal bij volledige uitrol</td><td></td><td class="n">{m(D['full_runrate'])}</td></tr></table>
  <p class="b" style="margin-top:12px;font-size:21px"><b>Eén OEE-definitie:</b> beschikbaarheid × prestatie × kwaliteit over de geplande tijd. <b>AI Canvas:</b> de AI voorspelt, de planner bevestigt, Maximo maakt de werkorder.</p></div>
 <div><div style="font-size:22px;font-weight:600;margin-bottom:8px">Gartner-trends 2026: onze top 3</div>
  <ul class="b" style="font-size:21.5px">
   <li><b>Physical AI</b>: conditiebewaking nu; automatisch handelen alleen volgens de AI-tabel</li>
   <li><b>AI Security Platforms</b>: modellen op 120 lijnen beveiligen; vult OT-segmentatie aan</li>
   <li><b>Domain-Specific Language Models</b>: onderhoudskennis voor monteurs, nooit voor besturing</li></ul>
  <p class="src">Selectie uit tien trends (Gartner, 2025); motivering per trend in bijlage C van de PoV.</p></div>
</div>"""
SL.append(slide(4, "03 · Business case & kansen", "Vier toepassingen op één platform; de waarde ontstaat bij onderhoud en productie, niet in IT", c4,
                "Business Model Canvas: de klant is intern (plantmanagement, onderhoud, operators, kwaliteit), met Sales als eigenaar van het extra volume. "
                "OEE heeft één definitie; de +5 punten komen uit beschikbaarheid en prestatie, minder afkeur telt alleen als bespaarde afkeurkosten. Volgorde "
                "in onderhoud: de edge signaleert, het model voorspelt, de planner bevestigt of wijst af, een bevestigde melding wordt een werkaanvraag in "
                "Maximo, de monteur voert uit in een gepland venster, de afmelding is leerdata. De Maximo-koppeling komt al in 2027. Gartner top 3 met "
                "motivering; Preemptive Cybersecurity is het alternatief voor plaats 3 en is inhoudelijk gedekt door de securitybasis."))

# 5 -------------------------------------------------------------------------
c5 = f"""
<div style="font-size:19px">{gate_diagram()}</div>
<div class="grid2" style="margin-top:12px;gap:24px;grid-template-columns:1fr 1.2fr">
 <div class="b" style="font-size:21px;line-height:1.34"><b>Mandaten.</b> De Raad stelt de risicobereidheid vast en aanvaardt nu de NIS2-plichten. Sales is eigenaar van het extra volume, de business owner van de kostenbaten; Finance valideert. De A&amp;SB beslist over uitzonderingen, na akkoord van de CISO.</div>
 <table style="font-size:20px;line-height:1.2"><tr><th style="padding:4px 8px">Escalatie</th><th style="padding:4px 8px">Route</th></tr>
  <tr><td>Risico in fabriek</td><td>plantmanager pauzeert, OT onderzoekt</td></tr>
  <tr><td>Security &gt; bereidheid</td><td>CISO blokkeert → SG → Raad</td></tr>
  <tr><td>Baten of budget</td><td>SG; buiten tranche → Raad</td></tr>
  <tr><td>OT-incident</td><td>fabriek isoleert; CISO leidt; NIS2-melding 24 u / 72 u</td></tr></table>
</div>"""
SL.append(slide(5, "04 · IT governance, risk & compliance", "De Steering Group adviseert, de Raad geeft vrij, de fabriek houdt een veto", c5, h1cls="one", notes=
                "Governance tussen Operations, Sales, Business, Finance, IT en OT. Rollen zijn bewust gescheiden: de Steering Group beoordeelt en adviseert, "
                "de Raad geeft financiering per tranche vrij, de plantmanager beslist over lokale operationele vrijgave. Geen centraal besluit heft een lokale "
                "stop om veiligheid of continuïteit op. Group IT bouwt het platform; OT/Engineering tekent af voor elke wijziging in OT; de CISO kan blokkeren "
                "en is eigenaar van incidenten en NIS2-meldingen; de release train levert en neemt geen investerings- of risicobesluiten. Steering Group "
                "maandelijks, voorgesteld voorgezeten door de COO met de CIO als vicevoorzitter. Kan een fabriek een stap van de securitybasis niet op tijd "
                "halen, dan alleen met een getekende risicoacceptatie van maximaal zes maanden. De poortcriteria staan in bijlage E van de PoV."))

# 6 -------------------------------------------------------------------------
rk = [("Segmentatie", "Monitoring en OT-DMZ in alle 10 fabrieken (2027); zones per lijn", "Managed Security (APO13)"),
      ("Remote access", "Centrale jump-host, firewall per fabriek; OEM getest, dan tunnel dicht", "Managed Vendors (APO10)"),
      ("Patch, change, XP", "XP-lijnen in 2027 in een eigen cel; migratie 2029", "Managed IT Changes (BAI06)"),
      ("Van IT naar OT", "Ondertekend, offline getest, de edge haalt op, altijd terug te draaien", "Managed IT Change Acceptance and Transitioning (BAI07)"),
      ("Incident en herstel", "Offline back-ups, hersteltest, tabletop met de Raad (Q3 2027)", "Managed Service Requests and Incidents (DSS02), Managed Continuity (DSS04)"),
      ("NIS2", "Geldt nu: registratie uit voorzorg; melden 24 u / 72 u", "Managed Compliance With External Requirements (MEA03)")]
exp_cols = [0, 2, 4]
c6 = ('<div class="grid2" style="grid-template-columns:1.45fr 1fr;gap:24px"><div>'
      '<table style="font-size:18.5px;line-height:1.25"><tr><th>Risico</th><th>Maatregel</th><th>COBIT 2019</th></tr>' +
      "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rk) + "</table></div><div>"
      '<div style="font-size:20px;font-weight:600;margin-bottom:6px">Kans / impact cyberaanval via de IT/OT-grens</div>'
      '<table style="font-size:18.5px"><tr><th>Fabrieken</th>' + "".join(f"<th>{EXPOSURE_COLS[i]}</th>" for i in exp_cols) + "</tr>" +
      "".join(f"<tr><td>{n}</td>" + "".join(
          f'<td style="background:{ {"hoog": "#fff1f1", "middel": "#fcf4d6", "laag": "#defbe6"}[vs[i].split(" /")[0]] }">{vs[i]}</td>' for i in exp_cols) + "</tr>"
          for n, vs in EXPOSURE) + "</table>"
      '<p class="b" style="font-size:19.5px;margin-top:10px">Na 2027 draagt geen fabriek nog hoog/hoog. De impact blijft hoog: daarom horen incidentrespons en herstel bij de basis.</p></div></div>')
SL.append(slide(6, "04 · IT governance, risk & compliance", "Eerst de basis, dan koppelen: na 2027 draagt geen fabriek nog het hoogste cyberrisico", c6,
                "De risico's uit de casus met maatregel en COBIT 2019-doelstelling, bij naam (volledige matrix en COBIT in gewone taal: PoV bijlagen D en F). "
                "Blootstelling per fabrieksgroep: de zeven volgende fabrieken krijgen hun OT-DMZ al eind 2027 uit tranche 1, en alle XP-cellen worden in 2027 "
                "geïsoleerd. Kan een fabriek dat niet halen, dan een getekende risicoacceptatie van maximaal zes maanden met compenserende maatregelen. NIS2: "
                "de Cyberbeveiligingswet geldt sinds 15 augustus 2026 zonder overgangstermijn. Wij gaan ervan uit dat Buderus een belangrijke entiteit is "
                "(aanname) en handelen alsof de plicht nu geldt: plichten aanvaard en registratie uit voorzorg in januari, meldproces vanaf januari, "
                "juridische toets van de categorie in Q1 2027. Restrisico's: XP blijft onpatchbaar tot vervanging; poort 1 rust op drie tot vijf maanden meetdata; OT-capaciteit in 2027."))

# 7 -------------------------------------------------------------------------
ai_short = [("Voorspellend onderhoud", "A · adviseert", "Nee"), ("Live OEE", "A · informeert", "Nee"),
            ("AI-kwaliteit: afkeuren", "A · adviseert", "Ja, vanaf 2029, per lijn bij G2"),
            ("AI-energie: schakelen", "A · adviseert", "Alleen klimaat, licht, stand-by"),
            ("Onderhoudsassistent", "A · informeert", "Nee, nooit besturing")]
c7 = f"""
<div class="grid2" style="grid-template-columns:1.25fr 1fr;gap:22px">
 <div style="font-size:15.5px">{arch_diagram()}</div>
 <div><div class="key" style="font-size:19.5px;padding:8px 14px;margin-bottom:10px"><b>Hybride en federatief.</b> Cloud-centraal faalt op continuïteit; lokaal per fabriek faalt op schaal.</div>
  <div style="font-size:19px;font-weight:600;margin-bottom:4px">Hoe ver AI gaat</div>
  <table style="font-size:17.5px;line-height:1.22"><tr><th>AI-actie</th><th>Nu</th><th>Naar B?</th></tr>
  {''.join(f'<tr><td>{a}</td><td style="white-space:nowrap"><b>{b}</b></td><td>{c}</td></tr>' for a, b, c in ai_short)}</table>
  <p style="font-size:16.5px;line-height:1.3;margin:6px 0 0;color:#525252">A: AI adviseert, mens beslist. B: vaste PLC-functie met harde grenzen; AI geeft alleen een vrijgavesignaal via één schrijfverbinding; bij uitval draait de PLC lokaal. Safety, OT-change en CISO keuren bindend goed, dan de plantmanager per lijn.</p></div>
</div>"""
SL.append(slide(7, "05 · Future state architecture & IT org design", "Besturing blijft lokaal, intelligentie centraal, met een harde grens ertussen", c7,
                h1cls="one", notes=
                "Expliciete keuze edge/cloud/hybride: hybride en federatief. Eén groepsplatform met inname, lakehouse, ISA-95-datamodel met de OEE-definitie, "
                "MLOps met ondertekende modellen en cockpit. MES draait lokaal vanuit een groepssjabloon. Alles wat van IT naar OT gaat volgt één keten: "
                "ondertekenen, controleren in de IDMZ, offline testen op een testopstelling, goedkeuren onder OT-change, de edge haalt op (de cloud duwt niets), "
                "terugdraaien kan altijd. De runway loopt één batch vooruit: H1 2027 startplatform, Maximo-koppeling en IDMZ batch 1; H2 2027 IDMZ in de zeven "
                "volgende fabrieken; 2028 MES-sjabloon en koppeling per fabriek; 2029 legacy alleen-lezend via gateways. De AI-tabel is dezelfde als in de PoV "
                "(§5). Categorie B: de AI schrijft nooit zelf in de PLC. OT bouwt de actie als vaste PLC-functie met harde grenzen; de AI geeft alleen een vrijgavesignaal via één bewaakte schrijfverbinding per lijn; bij uitval of een waarde buiten de grenzen draait de PLC op de lokale instelling. Safety, OT-change en CISO keuren elk bindend goed (besluit 4), daarna beslist de plantmanager per lijn. Perslucht blijft categorie A. De jump-host staat centraal in de groeps-DMZ; elke fabriek krijgt in het eerste halfjaar een toegangsfirewall."))

# 8 -------------------------------------------------------------------------
c8 = """
<div class="grid3" style="margin-bottom:20px">
 <div class="card"><h3>Zelf bouwen</h3><p>OT/IT-integratie, OT-security, data-engineering en productownership vanuit Operations.</p></div>
 <div class="card"><h3>Kopen</h3><p>Platform, cloud en edge, sensoren en camera's, standaardtraining.</p></div>
 <div class="card"><h3>Lenen</h3><p>AI-specialisten en een implementatiepartner, met verplichte kennisoverdracht.</p></div>
</div>
<div class="grid2" style="gap:32px">
 <ul class="b"><li><b>Centraal:</b> één release train "Digital Operations" met productteams per toepassing en platformteams; een centraal data- en AI-team.</li>
  <li><b>Per fabriek:</b> een digital champion en een vaste OT-engineer; de plantmanager is eigenaar van adoptie.</li></ul>
 <ul class="b"><li><b>Leerpad:</b> 2027 meten, OT-engineers trainen op de securitybasis, meeontwerpen, NIS2-training Raad; 2028 training per batch; 2029 borgen in HR.</li>
  <li><b>Talent:</b> loopbaanpad monteur → OT/IT-integrator, rotatie fabriek ↔ Group IT.</li></ul>
</div>"""
SL.append(slide(8, "05 · Future state architecture & IT org design", "Een centraal team plus een champion in elke fabriek; wat de machines raakt, bouwen we zelf", c8,
                "De casus noemt een duidelijke achterstand in data-, analytics-, AI- en OT/IT-integratievaardigheden; dat is een casusfeit. Hoe groot het gat "
                "per rol is, schatten we nu en meten we in 2027. Rollen: Group IT bouwt platform en standaarden; plantmanagement eigenaar van adoptie en "
                "go/no-go; engineering/OT eigenaar van integratie en segmentatie; agile teams leveren toepassingen; security toetst onafhankelijk, ook op OT. "
                "Succes is niet het aantal trainingsuren, maar of teams toepassingen zelf kunnen beoordelen, beheren en veilig aanpassen. Mensenprogramma: "
                "€ 6 mln investering plus de champions in de runkosten."))

# 9 -------------------------------------------------------------------------
SL.append(slide(9, "06 · Program structure & roadmap", "Eerst een fundamentjaar, dan twee batches achter poorten",
                f'<div style="font-size:17px">{roadmap_diagram()}</div>', h1cls="one", notes=
                "2027 heet nu 'Fundament & bewijzen': in alle tien fabrieken OT-monitoring, isolatie van de XP-lijnen, OT-DMZ, jump-host, incidentrespons met "
                "getest herstel en de NIS2-maatregelen, plus de OEE-nulmeting. Batch 1 (pilot + 2 fabrieken, 30 lijnen) gaat in Q3 2027 live. Poort 1 in "
                "december 2027 op waarde, risico en gereedheid; dan de standaardlijnen in de overige zeven fabrieken in Q2–Q4 2028, op OT-DMZ's die er al "
                "staan; poort 2 in december 2028; dan de 18 legacy-lijnen, geïsoleerd sinds 2027, gemigreerd in 2029. Uitkomst van elke poort: doorgaan, "
                "aanpassen, opschalen of stoppen. De tabletop met de Raad is in Q3 2027, vóór poort 1."))

# 10 ------------------------------------------------------------------------
c10 = f"""
<div class="strip sm"><div><b>Verandering:</b> operators ontwerpen mee; adoptie is poortcriterium</div>
 <div><b>Januari:</b> Steering Group met Sales, risicobereidheid, nulmetingen</div>
 <div><b>Februari:</b> platformkeuze; centrale jump-host staat, per OEM getest, dan tunnel dicht</div>
 <div><b>Maart:</b> PI-planning, XP-isolatieplan, go/no-go batch 1</div></div>
{dec.replace('class="dec"', 'class="dec tight"')}"""
SL.append(slide(10, "06 · Program structure & roadmap", "Onze vraag: neem vandaag de vijf besluiten, dan start de securitybasis in januari", c10,
                "Afsluiting. Herhaal de vijf besluiten woord voor woord zoals op slide 1. Eerste honderd dagen: januari Steering Group met Sales, de Raad stelt "
                "de risicobereidheid vast, aanvaardt de NIS2-plichten en laat Buderus uit voorzorg registreren, start van OT-nulmeting, OEE-nulmeting en passieve monitoring in alle tien fabrieken en "
                "de juridische NIS2-toets. Februari platformkeuze; de jump-host staat centraal, elke fabriek krijgt een toegangsfirewall, en de jump-host wordt met elke leverancier getest; pas daarna gaan per leverancier "
                "de eigen tunnels dicht, met een noodprocedure als terugval. Maart eerste PI-planning, privacytoets, isolatieplan voor de XP-lijnen en "
                "go/no-go van de plantmanagers van batch 1."))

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
