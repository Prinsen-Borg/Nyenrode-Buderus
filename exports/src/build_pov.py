# Builds exports/buderus-point-of-view.html and .pdf (A4, Dutch). Body 6-8 pages + appendix. Round 2: model V7.
# Run from anywhere: python3 exports/src/build_pov.py
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (MODEL, FONTFACE, TOKENS, DIAGRAM_CSS, EXPORTS, m, arch_diagram, roadmap_diagram,  # noqa: E402
                    gate_diagram, cashflow_chart, besluiten_html, render_pdf, ai_table, AI_RULE, exposure_table, RISKS)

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
U = D["usecase_runrate"]
ST = D["stop_gate1"]
VZ = S["voorzichtig"]
IY = D["invest_year"]
OEE_T = round(D["oee"]["target"] * 100)
OEE_B = round(D["oee"]["base"] * 100)
OEE_PT = OEE_T - OEE_B
CAP = D["oee"]["capacity"]
TR = f"€ {m(IY[0])} / {m(IY[1])} / {m(IY[2])} mln"
LV = D["levers_full"]

# C9 marks in the body: casus = stated in the case; groep = group input (working hypothesis); aanname = assumption with basis in appendix H.
C = '<span class="tg c">casus</span>'
G = '<span class="tg g">groep</span>'
A = '<span class="tg">aanname</span>'


def pct(x, d=0):
    return f"{x*100:.{d}f}".replace(".", ",") + "%"


def jaar(x):
    return "geen terugverdientijd binnen 8 jaar" if x is None else f"{m(x)} jaar"


# ----------------------------------------------------------------------------- COVER (round 3, outside the page count)
cover = f"""
<section class="cover">
<div class="band"><div class="k">Point of View · Casus 3 · Digitale transformatie bij Buderus</div>
<h1>Eén digitaal fundament, lokale regie</h1>
<p>Hoe Buderus de IT/OT-governance inricht zodat data-analyse, AI en IoT structureel deel worden van productie en onderhoud, met grip op veiligheid, continuïteit en schaalbaarheid</p></div>
<div class="grid">
<div>Aan</div><div>Bert Smit (CEO) en de Raad van Bestuur, met Hubert Zwiers (CFO); ter info: Raad van Commissarissen</div>
<div>Van</div><div>Louw Fokker, CIO</div>
<div>Opgesteld door</div><div>Groep 3 · Advanced IT Program no. 15 · Nyenrode Business University</div>
<div>Ter besluitvorming</div><div>Directieoverleg van 16 december 2026: vijf besluiten en € {m(D['invest_total'])} mln in drie tranches</div>
<div>Business case</div><div>Versie 7 · terugverdientijd {jaar(B['payback'])} · netto contante waarde 2027–2031 € {m(B['npv5'])} mln bij 8%</div>
</div>
<div class="foot">Fictieve casus voor onderwijsdoeleinden. Buderus, de personen en alle bedrijfsgegevens zijn fictief; openbare cijfers dienen alleen als plausibiliteitstoets en staan met bron in bijlage I.</div>
</section>"""

# ----------------------------------------------------------------------------- BODY
body = f"""
<div class="eyebrow">Point of View · CIO · ter besluitvorming in het directieoverleg van 16 december 2026</div>
<h1>Eén digitaal fundament, lokale regie: eerst een veilige basis in alle fabrieken, dan data, AI en IoT structureel in productie en onderhoud</h1>
<div class="meta"><span>Aan: Bert Smit (CEO) en de Raad van Bestuur, met Hubert Zwiers (CFO) · ter info: Raad van Commissarissen</span><span>Van: Louw Fokker, CIO · Groep 3</span></div>

<div class="thesis"><b>Ons standpunt.</b> Buderus standaardiseert het digitale fundament op groepsniveau: één data- en AI-platform, één manier om fabrieken veilig aan te sluiten en één besturing van de uitrol. De fabrieken passen dat fundament toe binnen hun eigen OT-, veiligheids- en continuïteitsgrenzen: de besturing van machines blijft lokaal en de plantmanager houdt een go/no-go die geen centraal besluit opheft. We schalen per fabriek en per toepassing op, en alleen als waarde, technische geschiktheid en continuïteit zijn aangetoond. Daarom is 2027 eerst het jaar van een securitybasis in alle tien fabrieken; batch 1 gaat in het derde kwartaal live. Daarvoor vragen wij vandaag vijf besluiten en € {m(D['invest_total'])} mln in drie tranches, terugverdiend in {jaar(B['payback'])}.</div>

<p>De pilot in één fabriek heeft laten zien dat sensordata voorspellend onderhoud, hogere beschikbaarheid en betere kwaliteit binnen bereik brengt {C}. De pilot schaalt alleen niet vanzelf. OT-systemen zijn bedrijfskritisch, niet alle machines zijn eenvoudig te koppelen en de fabrieken zijn terughoudend met veranderingen die de productie raken {C}. Uit de inventarisatie van de groep komt het beeld van vlakke fabrieksnetwerken, leveranciers met eigen toegangstunnels en 18 legacy-lijnen op Windows XP {G}; de OT-nulmeting in 2027 moet dat bevestigen. De bottleneck is dus niet het AI-model, maar de grens tussen IT en OT: segmentatie, integratie en eigenaarschap. Deze Point of View beantwoordt de vraag van de CEO: hoe optimaliseren we de IT/OT-besturing zodat data-analyse, AI en IoT structureel deel worden van productie en onderhoud, met grip op veiligheid, continuïteit en schaalbaarheid? Het antwoord op de kernspanning, groepsstandaard tegenover plant-specifieke OT, is een scherpe knip: wat gedeeld kan worden is standaard, wat moet blijven draaien is lokaal.</p>

<h3>Vijf besluiten die wij u vragen</h3>
{dec}
<p>De Raad van Commissarissen heeft budget goedgekeurd voor IoT, AI/ML, dataplatforms en opleiding {C}. De vraag is dus niet óf Buderus investeert, maar hoe en onder welke voorwaarden. Labels in de tekst: <span class="tg c">casus</span> staat in de casus, <span class="tg g">groep</span> is input van de groep die nog bevestigd moet worden, <span class="tg">aanname</span> is een schatting met onderbouwing in bijlage H.</p>

<h2><span class="no">1</span>Twee voor de hand liggende alternatieven, en waarom we ze niet kiezen</h2>
<p><b>"Rol de pilot nu overal uit."</b> Dat lijkt snel, maar de pilotoplossing werkt niet zonder extra koppelingen op lijnen met andere PLC's of op legacy-lijnen. Belangrijker: elke koppeling op een vlak netwerk vergroot de kans dat een aanval of storing van kantoor naar de lijn loopt. Groepsbreed uitrollen zonder OT-DMZ maakt van één pilot honderdtwintig nieuwe risico's, precies waar de fabrieken terecht terughoudend over zijn. <b>"Laat elke fabriek zelf kiezen."</b> Dat respecteert de lokale OT, maar levert tien platforms, tien OEE-definities en tien keer dezelfde integratiekosten op, en een model dat op één lijn getraind is, is niet herbruikbaar op de volgende. Fabrieken laten kiezen beschermt de continuïteit, maar niet de waarde. Ons standpunt combineert de sterke kant van beide.</p>

<h2><span class="no">2</span>Business case: € {m(D['invest_total'])} mln, eerst een jaar securitybasis, terugverdiend in {jaar(B['payback'])}</h2>
<p>De business case (versie 7) rekent met waarde, niet met omzet. Vier toepassingen op één platform leveren bij volledige uitrol € {m(D['full_runrate'])} mln per jaar op {A}: voorspellend onderhoud € {m(U['Voorspellend onderhoud'])} mln, live OEE € {m(U['Live OEE'])} mln, AI-kwaliteitscontrole € {m(U['AI-kwaliteitscontrole'])} mln en AI-energieoptimalisatie € {m(U['AI-energieoptimalisatie'])} mln. De grootste post is extra verkoopbare output: de OEE stijgt van {OEE_B}% naar {OEE_T}% {A}, goed voor {pct(CAP,1)} extra capaciteit, waarvan we 60% verkoopbaar achten {A} tegen 47% brutomarge {A}.</p>
<p><b>Eén OEE-definitie.</b> OEE is beschikbaarheid × prestatie × kwaliteit over de geplande productietijd; geplande stilstand telt niet mee. De +{OEE_PT} punten komen uit beschikbaarheid (voorspellend onderhoud) en prestatie (live OEE). Minder afkeur telt alleen als bespaarde afkeurkosten, zodat niets dubbel wordt geteld. In 2027 meten we de nulwaarde met deze definitie in alle tien fabrieken; wijkt die af van 65%, dan schuift het doel mee, niet de verbetering.</p>
<div class="flag"><b>De casus bevat geen pilotcijfers.</b> Alle baten zijn aannames. Het OEE-doel van {OEE_T}% is ambitieus: het ligt boven het gemiddelde van ≈ 67% in discrete productie <span class="cite">(WorkTrek, 2025)</span>. We kiezen het omdat de vraag door de energietransitie stijgt {C}, zodat extra capaciteit te verkopen is; om dezelfde reden achten we 60% van de extra output verkoopbaar. Met een voorzichtige raming (OEE +3 punten, 50% verkoopbaar) is de terugverdientijd {jaar(VZ['payback'])} en de NCW over vijf jaar € {m(VZ['npv5'])} mln. De kostenhefbomen liggen al aan de bovenkant van openbare bandbreedtes <span class="cite">(Deloitte, 2024; International Energy Agency, 2025; Manufacturing Digital, z.d.)</span>. Batch 1 levert de eerste gemeten waarden; poort 1 toetst ze.</div>
<p><b>Waarom eerst een jaar securitybasis.</b> In 2027 bouwen we in alle tien fabrieken passieve OT-monitoring, isoleren we de XP-lijnen in een eigen cel, komt er een OT-DMZ in elke fabriek, veilige remote access, getest herstel en de NIS2-maatregelen. Dat kost € {m(ST['security_baseline'])} mln van tranche 1. Met dezelfde baten-aannames als versie 6 kostte deze herschikking een half jaar terugverdientijd (3,4 → {jaar(VZ['payback'])}). De CFO krijgt daarvoor terug dat na 2027 geen fabriek meer het hoogste cyberrisico draagt (§4), en dat Buderus voldoet aan plichten die volgens ons toch al gelden. Ter illustratie, een eigen schatting: tien productiedagen stilstand in één fabriek kosten ≈ € {m(D['incident_illustration']['two_weeks_one_plant'])} mln marge {A}.</p>
<figure>{cashflow_chart()}<figcaption>Figuur 1. Netto kasstroom per jaar in € mln (vóór belasting) en de cumulatieve stand. Bron: business case V7, bijlage G.</figcaption></figure>
<table><tr><th>€ mln</th><th class="n">2027</th><th class="n">2028</th><th class="n">2029</th><th class="n">2030</th><th class="n">2031</th></tr>
<tr><td>Baten</td>{''.join(f'<td class="n">{m(x)}</td>' for x in B['benefits'])}</tr>
<tr><td>Runkosten</td>{''.join(f'<td class="n">{m(-x)}</td>' for x in B['run'])}</tr>
<tr><td>Investering (tranches)</td>{''.join(f'<td class="n">{m(-x)}</td>' for x in B['invest'])}</tr>
<tr class="tot"><td>Netto kasstroom</td>{''.join(f'<td class="n">{m(x)}</td>' for x in B['net'])}</tr></table>
<p><b>Sales verkoopt het volume, of de case valt.</b> Extra capaciteit verdient zich alleen terug als het volume verkocht wordt. Daarom is Sales eigenaar van het extra volume en bevestigt het bij elke poort het verkoopbare deel. Verkoopt Sales 25% in plaats van 60% van de extra output, dan wordt de terugverdientijd {jaar(S['verkoopbaar_25']['payback'])} en de NCW over vijf jaar € {m(S['verkoopbaar_25']['npv5'])} mln; verkoopt Sales niets extra, dan verdient de investering zich niet terug (NCW vijf jaar € {m(S['verkoopbaar_0']['npv5'])} mln). Stijgt de OEE drie in plaats van vijf punten, dan is het {jaar(S['oee_3pt']['payback'])}; loopt de uitrol een jaar uit, {jaar(S['vertraging_1jr']['payback'])}. In het neerwaartse scenario (25% verkoopbaar, een jaar later, kosten +15%) is het {jaar(D['downside']['payback'])}. Daarom hangt het geld aan poorten: stopt de Raad na poort 1, dan is € {m(ST['exposure'])} mln uitgegeven (neerwaarts € {m(ST['exposure_downside'])} mln), blijven de drie fabrieken van batch 1 voorspellend onderhoud en live OEE gebruiken en blijft de securitybasis in alle tien fabrieken staan. De NCW over vijf jaar is in de basis € {m(B['npv5'])} mln bij 8% <span class="cite">(KPMG, 2026)</span>. De criteria per poort staan in bijlage E.</p>

<h2><span class="no">3</span>Besturing: de Steering Group adviseert, de Raad financiert, de fabriek houdt een veto</h2>
<p>De case vraagt governance tussen Operations, Business, Finance, IT en OT, met heldere besluitvorming, mandaten en escalatielijnen. Wij scheiden de rollen bewust. De <b>Raad van Bestuur</b> stelt doelen, de OT-risicobereidheid en het investeringskader vast, geeft per poort de volgende tranche vrij en is als bestuursorgaan verantwoordelijk voor de NIS2-maatregelen. De <b>Digital Operations Steering Group</b>, met Operations, Sales, Finance, IT, OT, Security en de fabrieken, prioriteert toepassingen, bewaakt waarde, risico en capaciteit, en adviseert de Raad bij elke poort; ze kan een stop van een fabriek of een securityblokkade niet opheffen. Voorgesteld is dat de COO haar voorzit en de CIO vicevoorzitter is.</p>
<p><b>Sales</b> is eigenaar van het extra volume; de <b>business owner</b> uit Operations van de kostenbaten, de procesverandering en de adoptie; <b>Finance</b> valideert vóór elke poort de meetmethode en de gerealiseerde baten. <b>Group IT</b> bouwt en beheert het platform en de standaarden. <b>OT/Engineering</b> tekent af voor elke koppeling en elke wijziging in OT en kan een test pauzeren. De <b>plantmanager</b> geeft vóór elke test of livegang met productie-impact een eigen go/no-go en leidt lokaal de incidentrespons. De <b>CISO</b> kan een uitrol blokkeren als het restrisico boven de risicobereidheid ligt en is eigenaar van het incidentproces en de NIS2-meldingen. De <b>Architecture &amp; Security Board</b> beheert de groepsstandaarden en beslist over tijdgebonden uitzonderingen, pas nadat de CISO het restrisico heeft bevestigd. De agile teams in de release train "Digital Operations" leveren; ze nemen geen investerings- of risicobesluiten.</p>
<figure class="fig-gate">{gate_diagram()}<figcaption>Figuur 2. Wie beslist bij poort 1 (december 2027) en poort 2 (december 2028). De plantmanager en de CISO hebben een eigen stopmandaat naast het besluit van de Raad.</figcaption></figure>
<p>Escalatie loopt langs vaste lijnen. Een risico in de fabriek: de plantmanager pauzeert en OT onderzoekt. Een securityrisico boven de risicobereidheid: de CISO blokkeert, dan de Steering Group en zo nodig de Raad. Een afwijking van een standaard: geen uitrol tot de Architecture &amp; Security Board heeft beslist. Een afwijking in baten of budget: de Steering Group, buiten de tranche de Raad. Een OT-incident: de fabriek isoleert lokaal, de CISO leidt en informeert COO en CIO direct en meldt binnen de NIS2-termijnen (§4). Kan een fabriek een stap van de securitybasis niet op tijd halen, dan alleen met een getekende risicoacceptatie van maximaal zes maanden met compenserende maatregelen.</p>

<h2><span class="no">4</span>Risico's: eerst de basis, dan koppelen, en voor elk risico een COBIT-eigenaar</h2>
<p>De case vraagt de belangrijkste cybersecurity-, privacy-, OT- en leveranciersrisico's met maatregelen, gekoppeld aan COBIT 2019 <span class="cite">(ISACA, 2018)</span>. COBIT bepaalt wie beslist en verantwoordt; IEC 62443 bepaalt hoe we OT technisch beveiligen. Per doelstelling staat in bijlage D in één zin wat ze voor Buderus betekent.</p>
<table class="sm"><tr><th>Onderwerp</th><th>Maatregel</th><th>Wanneer</th><th>COBIT 2019</th></tr>
<tr><td>Netwerksegmentatie</td><td>Passieve OT-monitoring en een OT-DMZ in alle tien fabrieken; zones per lijn vlak vóór die lijn koppelt</td><td>2027; lijnen 2028</td><td>Managed Security (APO13), Managed Security Services (DSS05)</td></tr>
<tr><td>Remote access</td><td>Centrale, redundante jump-host met MFA, persoonlijke tijdelijke accounts en sessie-opname; per fabriek een toegangsfirewall vanaf Q2; eerst met elke leverancier getest, dan pas tunnels dicht</td><td>H1 2027</td><td>Managed Vendors (APO10), Managed Security (APO13)</td></tr>
<tr><td>Machine- en sensorintegratie</td><td>OT-beoordeling vóór koppelen; alleen-lezen via de edge; test per zone</td><td>elke batch</td><td>Managed Requirements Definition (BAI02), Managed Configuration (BAI10)</td></tr>
<tr><td>Patch- en change; XP</td><td>XP-lijnen in 2027 in een eigen cel; OT-changeprocedure met terugvalplan; migratie in 2029</td><td>2027, 2029</td><td>Managed IT Changes (BAI06), Managed Operations (DSS01)</td></tr>
<tr><td>Van IT naar OT</td><td>Modellen en patches ondertekend, offline getest op een testopstelling, goedgekeurd onder OT-change, door de edge opgehaald via de IDMZ, altijd terug te draaien</td><td>vanaf 2027</td><td>Managed IT Change Acceptance and Transitioning (BAI07), Managed IT Changes (BAI06)</td></tr>
<tr><td>Leveranciersafhankelijkheid</td><td>Exit-, data-export- en supporteisen in de platformreview; OPC UA en MQTT</td><td>Q1 2027</td><td>Managed Vendors (APO10), Managed Risk (APO12)</td></tr>
<tr><td>Data-integriteit</td><td>Herkomst, tijdstempels, kwaliteitsregels, modelmonitoring; juistheid van meldingen als poortcriterium</td><td>vanaf 2027</td><td>Managed Data (APO14), Managed System of Internal Control (MEA02)</td></tr>
<tr><td>Incident en herstel</td><td>Offline back-ups van PLC- en SCADA-configuraties, herstel getest per lijnklasse, vast incidentproces, tabletop met de Raad</td><td>2027, daarna jaarlijks</td><td>Managed Service Requests and Incidents (DSS02), Managed Continuity (DSS04)</td></tr>
<tr><td>Productiecontinuïteit</td><td>Besturing en MES lokaal; edge buffert; go/no-go plantmanager</td><td>elke batch</td><td>Ensured Risk Optimization (EDM03), Managed Continuity (DSS04)</td></tr>
<tr><td>Privacy</td><td>Privacytoets vóór uitwisseling met de cloud; dataminimalisatie, rolgebaseerde toegang</td><td>vóór livegang platform</td><td>Managed Data (APO14), Managed Compliance With External Requirements (MEA03)</td></tr></table>
<p><b>Blootstelling per fabriek.</b> Het grootste risico is een aanval via de IT/OT-grens. De tabel laat zien hoe kans en impact per fabrieksgroep dalen. Na 2027 draagt geen fabriek nog hoog/hoog, mits de OT-DMZ's van de zeven volgende fabrieken eind 2027 live zijn en alle XP-cellen geïsoleerd zijn. Segmentatie verlaagt eerst vooral de kans. De impact daalt pas naar middel als de mitigerende maatregelen gerealiseerd zijn: zones per lijn (2028), getest herstel binnen de hersteltijd en de migratie van de XP-lijnen (2029). Daarom horen incidentrespons en herstel bij de basis.</p>
{exposure_table('sm')}
<p><b>Incidentrespons.</b> Detectie via OT-monitoring en de SOC; de fabriek isoleert de cel of fabriek en schakelt naar handbediening; de CISO leidt; herstel binnen de hersteltijd per lijnklasse, als voorstel 8 uur voor bottlenecklijnen, 24 uur voor standaardlijnen en 48 uur voor XP-lijnen {A}. In het derde kwartaal van 2027, vóór poort 1, oefenen plantmanagement, OT, de CISO en de Raad een ransomwarescenario.</p>
<p><b>NIS2 is nu al een plicht.</b> In Nederland geldt de Cyberbeveiligingswet sinds 15 augustus 2026 <span class="cite">(Rijksoverheid, 2026)</span>. Wij gaan ervan uit dat Buderus eronder valt als "belangrijke entiteit" {A}: grote fabrikanten van elektrische apparatuur en machines vallen onder bijlage II <span class="cite">(Europese Unie, 2022, bijlage II en art. 3; Eversheds Sutherland, 2024)</span>. Daarom handelen we alsof de plicht vandaag geldt: in januari aanvaardt de Raad zijn bestuursplichten, registreert Buderus zich uit voorzorg en staat het meldproces (24 uur, 72 uur, een maand, aan het CSIRT) <span class="cite">(Europese Unie, 2022, art. 23; ENISA, z.d.)</span>. Een juridische toets in het eerste kwartaal bevestigt de categorie, belangrijk of essentieel. De maatregelen uit artikel 21 (incidentbehandeling, continuïteit, leveranciersketen, MFA) zitten in de securitybasis van 2027; de Raad keurt ze goed en volgt training (artikel 20). Zo is een groot deel van de € {m(ST['security_baseline'])} mln geen AI-kosten, maar naleving die toch nodig is.</p>
<p>Drie restrisico's moet de Raad kennen. XP-systemen blijven onpatchbaar tot ze vervangen zijn; isoleren verkleint het risico, maar neemt het niet weg. Poort 1 rust op drie tot vijf maanden meetdata van batch 1. En 2027 vraagt veel van schaarse OT-engineers en leveranciers in tien fabrieken tegelijk; die capaciteit contracteren we in het eerste kwartaal.</p>

<h2><span class="no">5</span>Architectuur: hybride en federatief, met de runway steeds één batch vooruit</h2>
<p>De case vraagt een expliciete keuze voor edge-, cloud- of hybride verwerking en voor het IoT/data/AI-platform. Wij kiezen <b>hybride en federatief</b>. Volledig centraal in de cloud faalt op continuïteit: valt de verbinding weg, dan raakt dat de productie. Volledig lokaal per fabriek faalt op schaal: tien keer bouwen, geen gedeelde modellen. Hybride legt centraal wat gedeeld kan worden (data, modellen, standaarden) en lokaal wat moet blijven draaien (besturing, MES, edge).</p>
<figure class="fig-arch">{arch_diagram()}<figcaption>Figuur 3. Doelarchitectuur volgens de lagen van ISA-95/Purdue. Data gaat omhoog via de IDMZ; goedgekeurde modellen haalt de edge op; advies gaat naar de cockpit en Maximo. De enige schrijfverbinding naar de besturing is die voor categorie B (tabel hieronder).</figcaption></figure>
<p>Het groepsplatform heeft vijf bouwstenen: inname via MQTT, een lakehouse met tijdreeksen, een gemeenschappelijk datamodel volgens ISA-95 met de OEE-definitie, MLOps met ondertekende modellen, en een OEE-cockpit. Het product kiezen we in het eerste kwartaal van 2027 na een review op security, support, levensduur, data-export en exit. Groepsstandaard zijn het platform en datamodel, het IDMZ-patroon, de edge-referentiestack, OPC UA en MQTT, het MES-sjabloon, remote access via de jump-host en MLOps. De fabriek kiest zelf het merk PLC en SCADA, sensoren per lijn, onderhoudsvensters, de lokale MES-configuratie, de volgorde van lijnen en het go/no-go. Het Business Activity Model onderbouwt die knip (bijlage B).</p>
<p>De <b>architecture runway</b> is in SAFe het technische fundament dat klaar is vóórdat toepassingen erop gebouwd worden <span class="cite">(Scaled Agile, z.d.)</span>. Regel: de runway voor batch N+1 komt af terwijl batch N uitrolt. In het eerste halfjaar van 2027 komen het startplatform, het datamodel, MLOps, de minimale Maximo-koppeling en de IDMZ in de drie fabrieken van batch 1. In het tweede halfjaar, terwijl batch 1 live gaat, volgen de IDMZ's in de zeven volgende fabrieken en het ontwerp van MES-sjabloon en segmentatie. In 2028 volgen per fabriek het MES-sjabloon en de koppeling ERP-MES-Maximo vóór de livegang, plus het ontwerp van de legacy-gateways voor 2029.</p>
<p><b>Hoe ver AI gaat.</b> Eén tabel, dezelfde in deze paper en in de presentatie.</p>
{ai_table('sm')}
<p style="font-size:8.8pt">{AI_RULE}</p>

<h2><span class="no">6</span>Proces- en OT-impact: onderhoud verschuift van kalender naar conditie</h2>
<p>De grootste procesverandering zit in onderhoud. Monteurs werken nu met vaste intervallen en reageren op storingen; straks signaleert het systeem afwijkingen dagen vooruit en beslist een mens of en wanneer er wordt ingegrepen. De volgorde is vast: de edge leest de sensordata alleen-lezend en signaleert (1); het model schat het storingsrisico (2); de melding verschijnt in de onderhoudscockpit (3); de onderhoudsplanner bevestigt of wijst af (4); een bevestigde melding wordt een werkaanvraag in Maximo, die de planner omzet in een werkorder (5); de monteur voert uit in een gepland venster (6); de afmelding gaat terug naar het platform als leerdata (7). De Maximo-koppeling loopt van systeem naar systeem op kantoorniveau, zonder pad naar OT, en komt daarom al in 2027 voor batch 1. De pilotfabriek heeft volgens de inventarisatie nog geen Maximo {G}; daar voert de planner de werkaanvraag in het eigen onderhoudssysteem in tot de fabriek is aangesloten.</p>
<table class="sm"><tr><th>Proces</th><th>Van</th><th>Naar</th><th>OT-impact</th></tr>
<tr><td>Onderhoud</td><td>Vaste intervallen, na storing</td><td>Op conditie; planner beslist op advies</td><td>Sensoren alleen-lezend; geen ingreep in besturing</td></tr>
<tr><td>Productiesturing</td><td>OEE per fabriek anders gemeten</td><td>Eén OEE-definitie, live per lijn</td><td>Edge en lokale MES; koppeling in onderhoudsvenster</td></tr>
<tr><td>Kwaliteit</td><td>Eindcontrole, klachten achteraf</td><td>AI-camera bij het station</td><td>Vision-edge in eigen zone; operator beslist</td></tr>
<tr><td>Energie</td><td>Factuur per fabriek</td><td>Meting en advies per lijn</td><td>Submeters; alleen niet-productielasten automatisch, en pas na G2</td></tr>
<tr><td>Leverancierstoegang</td><td>Eigen tunnels van OEM's</td><td>Eén jump-host, tijdelijk, gelogd</td><td>OEM-contracten aanpassen</td></tr></table>
<p>Wat als het misgaat? Een foutieve melding markeert de planner als vals-positief; dat verbetert het model. Valt de verbinding weg, dan draait de productie door, buffert de edge de data en komen er tijdelijk geen adviezen. Bij een onverwachte machineconditie blijven de bestaande veiligheidsprocedures leidend.</p>

<h2><span class="no">7</span>Mensen: eerst meten, dan bouwen, met een champion in elke fabriek</h2>
<p>De casus noemt een duidelijke achterstand in data-, analytics-, AI- en OT/IT-integratievaardigheden {C}. Hoe groot die per rol is, schatten we nu {A} en meten we in 2027. Buderus hoeft geen softwarebedrijf te worden, maar moet toepassingen zelf kunnen beoordelen, beheren en veilig aanpassen. Wij <b>bouwen</b> zelf wat de machines raakt: OT/IT-integratie, OT-security, data-engineering en productownership vanuit Operations. Wij <b>kopen</b> het platform, de sensoren en standaardtraining. Wij <b>lenen</b> AI-specialisten en een implementatiepartner, met kennisoverdracht als voorwaarde. Het werkmodel is een centraal data- en AI-team in de release train "Digital Operations" plus in elke fabriek een digital champion en een vaste OT-engineer. Talentmanagement krijgt een loopbaanpad van monteur naar OT/IT-integrator, rotatie tussen fabrieken en Group IT, en certificering die meeloopt met de poorten.</p>
<p>Het leerpad volgt de roadmap. In 2027 meten we de vaardigheden in alle tien fabrieken, trainen we de OT-engineers op de securitybasis, benoemen we de champions, ontwerpen operators en monteurs van batch 1 de meldingen mee en volgt de Raad de NIS2-training en de tabletop. In 2028 traint elke batch vóór livegang. In 2029 gaat het leren over naar de normale HR-cyclus. <b>Verandermanagement:</b> de terughoudendheid in de fabrieken gaat over productiecontinuïteit, en dat is terecht. Ons antwoord is dat continuïteit is ingebouwd en niet beloofd: besturing en MES blijven lokaal, de edge buffert, AI adviseert en de plantmanager heeft een go/no-go die niemand opheft. Adoptie per fabriek is een poortcriterium.</p>

<h2><span class="no">8</span>Roadmap en volgende stappen: een fundamentjaar, drie batches, twee poorten</h2>
<figure class="fig-rm">{roadmap_diagram()}<figcaption>Figuur 4. Programmastructuur en roadmap 2027–2029: vijf werkstromen per jaar, met de uitrolplanning per kwartaal. 2027 legt de securitybasis in alle tien fabrieken en brengt batch 1 live; daarna twee batches achter poorten, elk met een kwartaal buffer. Doel: OEE van {OEE_B}% naar {OEE_T}% {A} en € {m(D['full_runrate'])} mln baten per jaar vanaf 2030.</figcaption></figure>
<p>De uitvoering loopt via SAFe, het werkmodel dat de directie heeft gekozen {C}: één release train "Digital Operations" met productteams per toepassing, waarin Operations, OT, data en IT samen zitten, en platformteams voor edge, data en AI, OT-security en integratie. De fabrieken plannen elk kwartaal mee.</p>
<p><b>De eerste honderd dagen.</b> In januari stellen we de Steering Group in, met Sales, stelt de Raad de OT-risicobereidheid vast, aanvaardt hij de NIS2-plichten en registreert Buderus zich uit voorzorg. In januari starten de OT-nulmeting, de OEE-nulmeting en de passieve monitoring in alle tien fabrieken, het NIS2-meldproces en de juridische toets. In februari kiezen we het platform en staat de centrale jump-host; elke fabriek krijgt in het eerste halfjaar een toegangsfirewall. Pas na een test met een leverancier gaat diens tunnel dicht, overal vóór eind Q3; een noodaccount vraagt twee mensen, OT-wachtdienst en CISO. In maart volgen de eerste PI-planning, de privacytoets, het XP-isolatieplan en het go/no-go van batch 1.</p>
<p>Wij vragen de Raad vandaag om de vijf besluiten. Daarmee start Buderus niet met een sprong, maar met een veilige basis en een batch die zichzelf moet bewijzen, en houdt de Raad bij elke stap de hand aan de kraan.</p>
"""

# ----------------------------------------------------------------------------- APPENDIX
inv_rows = "".join(f'<tr><td>{l["line"]}</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in l["years"]) + f'<td class="n">{m(l["total"])}</td><td class="label">{l["label"]}</td></tr>' for l in D["invest_lines"])
inv_rows += '<tr class="tot"><td>Totaal (= tranches)</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in D["invest_year"]) + f'<td class="n">{m(D["invest_total"])}</td><td></td></tr>'
pl_rows = "".join(f'<tr><td>{p["year"]}</td><td class="n">{m(p["benefits"])}</td><td class="n">{m(p["run"])}</td><td class="n">{m(p["ebitda"])}</td><td class="n">{m(p["depr"])}</td><td class="n">{m(p["ebit"])}</td></tr>' for p in D["pl"])
SENS_LIST = [("Basis", "basis"), ("Voorzichtige raming (OEE +3 punten, 50% verkoopbaar)", "voorzichtig"),
             ("25% i.p.v. 60% verkoopbaar", "verkoopbaar_25"), ("0% verkoopbaar", "verkoopbaar_0"), ("OEE +3 i.p.v. +5 punten", "oee_3pt"),
             ("Uitrol 1 jaar later", "vertraging_1jr"), ("Kosten 25% hoger", "kosten_plus_25")]
jt = lambda x: "> 8 jaar" if x is None else f"{m(x)} jaar"
sens_rows = "".join(f'<tr><td>{a}</td><td class="n">{jt(S[k]["payback"])}</td><td class="n">{m(S[k]["npv5"])}</td><td class="n">{m(S[k]["npv7"])}</td></tr>' for a, k in SENS_LIST)
LAB = {"case": "casus", "groep": "groep", "aanname": "aanname"}
basis_rows = "".join(f'<tr><td>{a}</td><td class="label">{LAB[b]}</td><td>{c}</td></tr>' for a, b, c in D["basis"])
g1, g2 = D["gates"]


def ul(xs):
    return "<ul style='margin:0;padding-left:4mm'>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"


refs = [
    "Agrawal, A., Gans, J., &amp; Goldfarb, A. (2018). <i>Prediction machines: The simple economics of artificial intelligence</i>. Harvard Business Review Press.",
    "Anderson MacGyver. (2022). <i>White paper multimodality: Business Activity Model</i>. Anderson MacGyver.",
    "Ariston Group. (2026, 3 maart). <i>FY 2025 results</i> [Persbericht]. https://www.aristongroup.com/en/investors",
    "BDR Thermea Group. (2026, 30 maart). <i>Annual review 2025</i>. https://www.bdrthermeagroup.com",
    "Deloitte. (2024). <i>Predictive maintenance</i> [Position paper]. https://www.deloitte.com/content/dam/assets-zone2/de/de/docs/about/2024/Deloitte_Predictive-Maintenance_PositionPaper.pdf",
    "ENISA. (z.d.). <i>NIS2 incident reporting</i> [Infographic]. https://enisa.europa.eu/topics/cybersecurity-education/awareness-campaigns/network-and-information-systems-directive-2-nis2/files/enisa_nis2_infogr05_incident-reporting.pdf",
    "Eversheds Sutherland. (2024, 21 oktober). <i>Determining the size of your organization under the NIS2 Directive and the SME Recommendation</i>. https://www.eversheds-sutherland.com/en/germany/insights/size-of-organization-under-the-nis-2-directive-and-the-sme-recommendation",
    "Europese Unie. (2022). <i>Richtlijn (EU) 2022/2555 (NIS2)</i>, art. 3, 20, 21 en 23 en bijlage II. Publicatieblad L 333, 27.12.2022. https://eur-lex.europa.eu/eli/dir/2022/2555/oj",
    "Gartner. (2025, 20 oktober). <i>Gartner identifies the top strategic technology trends for 2026</i> [Persbericht]. https://www.gartner.com/en/newsroom/press-releases/2025-10-20-gartner-identifies-the-top-strategic-technology-trends-for-2026",
    "International Electrotechnical Commission. (z.d.). <i>IEC 62443: Security for industrial automation and control systems</i> [Normenreeks]. IEC.",
    "International Energy Agency. (2025). <i>Energy and AI</i>. https://www.iea.org/reports/energy-and-ai",
    "ISACA. (2018). <i>COBIT 2019 framework: Governance and management objectives</i>. ISACA.",
    "KPMG. (2026). <i>The discount rate puzzle: Navigating between cost of capital, alphas and premiums. Cost of capital study 2026</i>. https://kpmg.com/de/en/insights/business-performance-and-resilience/capital-cost-study.html",
    "Manufacturing Digital. (z.d.). <i>Quality: How P&amp;G cut scrap up to 20% with AI inspection</i>. https://manufacturingdigital.com/news/quality-how-p-g-cut-scrap-up-to-20-with-ai-inspection",
    "Osterwalder, A., &amp; Pigneur, Y. (2010). <i>Business model generation</i>. Wiley.",
    "Rijksoverheid. (2026, 15 augustus). <i>Cyberbeveiligingswet en Wet weerbaarheid kritieke entiteiten vanaf vandaag van kracht</i>. https://www.rijksoverheid.nl/actueel/nieuws/2026/08/15/cyberbeveiligingswet-en-wet-weerbaarheid-kritieke-entiteiten-vanaf-vandaag-van-kracht",
    "Scaled Agile, Inc. (z.d.). <i>SAFe framework: Architectural runway; Agile Release Train; PI planning</i>. https://scaledagileframework.com",
    "WorkTrek. (2025). <i>Debunking 7 myths about OEE</i>. https://worktrek.com/blog/overall-equipment-effectiveness/",
]

COBIT = [
    ("Ensured Governance Framework Setting and Maintenance (EDM01)", "De Raad richt deze besturing in en is er eigenaar van, inclusief de NIS2-plicht"),
    ("Ensured Benefits Delivery (EDM02)", "Geld komt pas vrij als de vorige batch zijn waarde aantoont"),
    ("Ensured Risk Optimization (EDM03)", "De Raad stelt de OT-risicobereidheid vast; veiligheid en continuïteit gaan voor"),
    ("Managed Portfolio (APO05)", "De Steering Group kiest en ordent de toepassingen en bewaakt capaciteit"),
    ("Managed Human Resources (APO07)", "De juiste OT/IT-, data- en AI-vaardigheden, champions en loopbaanpaden"),
    ("Managed Vendors (APO10)", "Leveranciers en OEM's werken onder contract, toegangsregels en exitvoorwaarden"),
    ("Managed Risk (APO12)", "Eén risicoregister met eigenaren, maandelijks besproken"),
    ("Managed Security (APO13)", "Eén securitystandaard voor alle fabrieken, vastgesteld door de CISO"),
    ("Managed Data (APO14)", "Eén datamodel en OEE-definitie, datakwaliteit, privacy"),
    ("Managed Requirements Definition (BAI02)", "Geen lijn wordt gekoppeld voordat de OT-eisen bekend zijn"),
    ("Managed Solutions Identification and Build (BAI03)", "Toepassingen worden in productteams gebouwd en getest"),
    ("Managed Organizational Change (BAI05)", "Adoptie op de vloer wordt per batch gepland en gemeten"),
    ("Managed IT Changes (BAI06)", "Elke wijziging in OT gaat via OT-change control, met een weg terug"),
    ("Managed IT Change Acceptance and Transitioning (BAI07)", "Modellen en patches worden offline getest voordat ze OT in gaan"),
    ("Managed Configuration (BAI10)", "We kennen elk asset, elke verbinding en elke configuratie"),
    ("Managed Projects (BAI11)", "De securitybasis van 2027 is per fabriek gepland tegen echte capaciteit"),
    ("Managed Operations (DSS01)", "De dagelijkse productie blijft stabiel tijdens de uitrol"),
    ("Managed Service Requests and Incidents (DSS02)", "Een OT-incident wordt via een vast proces gedetecteerd, ingedamd en geëscaleerd"),
    ("Managed Continuity (DSS04)", "Lijnen zijn binnen de afgesproken hersteltijd terug te zetten uit geteste offline back-ups"),
    ("Managed Security Services (DSS05)", "IDMZ, jump-host, monitoring en SOC werken elke dag"),
    ("Managed Business Process Controls (DSS06)", "Een mens controleert AI-advies voordat het een actie wordt"),
    ("Managed System of Internal Control (MEA02)", "Datakwaliteit en modeljuistheid worden gecontroleerd"),
    ("Managed Compliance With External Requirements (MEA03)", "NIS2 (Cyberbeveiligingswet) en AVG worden nageleefd en aangetoond"),
]


appendix = f"""
<section class="appx brk">
<div class="eyebrow">Bijlagen · buiten de paginatelling</div>
<h1 style="font-size:17pt">Bijlagen bij de Point of View</h1>

<h2>A · Business Model Canvas en AI Canvas</h2>
<p>Business Model Canvas van het programma "Digitale Fabriek" <span class="cite">(Osterwalder &amp; Pigneur, 2010)</span>. De klant is intern: de waarde ontstaat in de fabrieken. Bedragen zijn aannames uit business case V7.</p>
<div class="canvas">
  <div style="grid-column:1;grid-row:1/3"><b>Partners</b>Platformleverancier (na review) · implementatiepartner · OEM's (via jump-host) · AI-partner met kennisoverdracht · sensorleveranciers · incidentrespons-retainer</div>
  <div style="grid-column:2;grid-row:1"><b>Kernactiviteiten</b>Fabrieken veilig aansluiten · data modelleren · modellen trainen en uitrollen · advies naar werkorders</div>
  <div style="grid-column:3;grid-row:1/3"><b>Waardepropositie</b>Minder ongeplande stilstand, hogere OEE ({OEE_B} → {OEE_T}%), minder afkeur, lagere energiekosten, zonder risico voor productiecontinuïteit</div>
  <div style="grid-column:4;grid-row:1"><b>Relatie</b>Productteams met Operations erin; champion per fabriek; PI-planning per kwartaal</div>
  <div style="grid-column:5;grid-row:1/3"><b>Klantsegmenten</b>Plantmanagement · onderhoud · operators · kwaliteit · energiebeheer · Sales (extra volume); indirect klanten via leverbetrouwbaarheid</div>
  <div style="grid-column:2;grid-row:2"><b>Middelen</b>Groepsplatform · IDMZ per fabriek · edge · data- en AI-team · OT-engineers · pilotdata</div>
  <div style="grid-column:4;grid-row:2"><b>Kanalen</b>OEE-cockpit · onderhoudscockpit en Maximo · MES</div>
  <div style="grid-column:1/3;grid-row:3"><b>Kostenstructuur</b>€ {m(D['invest_total'])} mln investering in drie tranches ({TR}); € {m(D['run_year'][4])} mln runkosten per jaar vanaf 2030</div>
  <div style="grid-column:3/6;grid-row:3"><b>Opbrengsten (waarde)</b>€ {m(D['full_runrate'])} mln per jaar bij volledige uitrol: marge op verkoopbare extra output € {m(LV['output'])} · onderhoud € {m(LV['onderhoud'])} · afkeur € {m(LV['kwaliteit'])} · energie € {m(LV['energie'])} mln</div>
</div>
<p>AI Canvas per toepassing <span class="cite">(Agrawal et al., 2018)</span>: welke voorspelling, welk menselijk oordeel, welke actie.</p>
<table><tr><th></th><th>Voorspellend onderhoud</th><th>AI-kwaliteitscontrole</th><th>AI-energieoptimalisatie</th></tr>
<tr><td>Voorspelling</td><td>Kans op storing per machine in de komende dagen</td><td>Kans dat een product bij dit station afwijkt</td><td>Verbruik en pieken per lijn</td></tr>
<tr><td>Oordeel (mens)</td><td>Onderhoudsplanner: bevestigen of afwijzen; monteur voert uit</td><td>Operator: afkeuren, herstellen of vrijgeven</td><td>Ploegleider: schakelen of niet</td></tr>
<tr><td>Actie</td><td>Werkaanvraag in Maximo, uitvoering in gepland venster</td><td>Product uit de lijn; oorzaak aanpakken</td><td>Stand-by en pieken van niet-productielasten afschakelen</td></tr>
<tr><td>Uitkomst</td><td>Minder stilstand, lager onderhoud</td><td>Minder afkeur en claims</td><td>Lagere kosten, minder CO₂</td></tr>
<tr><td>Data (input / training / feedback)</td><td>Trilling, temperatuur, stroom; Maximo-historie; afgewezen meldingen</td><td>Camerabeelden; gelabelde fouten; MES-afkeur</td><td>Submeters; productieplan; schakelresultaat</td></tr>
<tr><td>Risico</td><td>Vals-positieven, oververtrouwen</td><td>Gemiste fouten, drift door nieuw product</td><td>Verstoring van productie bij afschakelen</td></tr></table>

<h2>B · Business Activity Model</h2>
<p>Per activiteit, niet per systeem, bepalen we de modaliteit <span class="cite">(Anderson MacGyver, 2022)</span>. Dit onderbouwt de knip tussen groepsstandaard en fabriek.</p>
<div class="bam">
  <div></div><div class="axh">Stabiel</div><div class="axh">Responsief</div>
  <div class="ax">Specifiek</div>
  <div class="q"><b>Specialized · lokaal</b>Productielijnen veilig besturen · OT-security per fabriek (zones op maat). Mandaat bij plantmanager en OT.</div>
  <div class="q"><b>Distinct · productteam</b>Storingen voorspellen met AI (nu één lijn) · nieuwe AI-toepassingen (kwaliteit, energie). Business case en poorten; na bewijs naar Adaptive.</div>
  <div class="ax">Generiek</div>
  <div class="q"><b>Common · groepsstandaard</b>Finance en ERP · onderhoud plannen en registreren: één groepsproces in Maximo, lokale uitvoering in onderhoudsvensters.</div>
  <div class="q"><b>Adaptive · groepsplatform</b>Machinedata verzamelen en ontsluiten · OEE-rapportage met één definitie.</div>
</div>
<p>Consequentie: Common en Adaptive horen bij Group IT als standaard; Specialized blijft lokaal; Distinct start als productteam. Onderhoud plannen is Common omdat het proces overal gelijk is; de fabriek houdt de regie over het moment van uitvoering.</p>

<h2>C · Gartner Top Strategic Technology Trends 2026: onze top 3</h2>
<p>Gartner noemt tien trends <span class="cite">(Gartner, 2025)</span>. Wij kiezen er drie die direct bij de digitale fabriek passen. Dit is onze selectie, geen rangorde van Gartner.</p>
<table><tr><th>Trend</th><th>Keuze</th><th>Waarom wel / niet voor Buderus</th></tr>
<tr><td><b>Physical AI</b></td><td><b>1</b></td><td>AI in machines en apparatuur die waarnemen, beslissen en handelen. Bij Buderus begint dit bij conditiebewaking en onderhoudsadvies; automatisch handelen via de PLC alleen volgens de AI-autonomietabel (§5).</td></tr>
<tr><td><b>AI Security Platforms</b></td><td><b>2</b></td><td>Zicht op en beveiliging van eigen en ingekochte AI-modellen. Nodig zodra modellen op 120 lijnen en aan de edge draaien; sluit aan op de ondertekening en het testen van modellen (IT→OT-keten). Geen vervanging van OT-segmentatie.</td></tr>
<tr><td><b>Domain-Specific Language Models</b></td><td><b>3</b></td><td>Taalmodellen getraind op een vakgebied. Voor monteurs: onderhoudsdocumentatie en storingshistorie doorzoeken. Begrensd tot gevalideerde bronnen, categorie A in de AI-tabel, nooit voor besturing.</td></tr>
<tr><td>Preemptive Cybersecurity</td><td>alternatief voor 3</td><td>Aanvallen voorkomen in plaats van achteraf reageren. Sterk relevant door de XP-lijnen; inhoudelijk gedekt door de securitybasis van 2027 (monitoring, isolatie, jump-host).</td></tr>
<tr><td>Multiagent Systems</td><td>niet</td><td>Samenwerkende AI-agents: te vroeg zolang AI adviseert.</td></tr>
<tr><td>Digital Provenance</td><td>niet</td><td>Herkomst van software en data: gedekt door ondertekening en datalineage.</td></tr>
<tr><td>AI-Native Development Platforms, AI Supercomputing Platforms, Confidential Computing</td><td>niet</td><td>Gericht op softwareontwikkeling en rekenkracht op grote schaal; niet het knelpunt van Buderus.</td></tr>
<tr><td>Geopatriation</td><td>niet</td><td>Workloads terug naar een regionale cloud: een exit-eis in de platformreview, geen eigen spoor.</td></tr></table>

<h2>D · COBIT 2019 in gewone taal</h2>
<table><tr><th>Doelstelling (code)</th><th>Wat het voor Buderus betekent</th></tr>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in COBIT)}</table>
<p class="cite" style="font-size:8pt">Namen volgens het ISACA-kernmodel <span class="cite">(ISACA, 2018)</span>. Incidentbehandeling en continuïteit zijn aparte doelstellingen en staan apart.</p>

<h2>E · Poorten en criteria (besluit 3)</h2>
<table><tr><th style="width:15%"></th><th>{g1['gate']} · {g1['when']} · {g1['releases']} € {m(g1['amount'])} mln · {g1['batch']}</th><th>{g2['gate']} · {g2['when']} · {g2['releases']} € {m(g2['amount'])} mln · {g2['batch']}</th></tr>
<tr><td><b>Waarde</b><br><span class="label">Finance valideert; Sales bevestigt</span></td><td>{ul(g1['waarde'])}</td><td>{ul(g2['waarde'])}</td></tr>
<tr><td><b>Risico</b><br><span class="label">CISO en OT</span></td><td>{ul(g1['risico'])}</td><td>{ul(g2['risico'])}</td></tr>
<tr><td><b>Gereedheid</b><br><span class="label">plantmanager</span></td><td>{ul(g1['gereedheid'])}</td><td>{ul(g2['gereedheid'])}</td></tr>
<tr><td><b>Wie besluit</b></td><td colspan="2">De Steering Group adviseert; de Raad besluit over de tranche; de plantmanager geeft per fabriek een go/no-go; de CISO kan blokkeren.</td></tr></table>
<table><tr><th>Uitkomst</th><th>Wanneer</th><th>Wat er gebeurt</th></tr>{''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in D['gate_outcomes'])}</table>
<p class="cite" style="font-size:8pt">De streefwaarden zijn een voorstel van de groep (aanname) dat de Raad vaststelt. Binnen een batch doorloopt elke toepassing kleinere poorten (G0 selectie tot G3 waardebewijs); die beslist de Steering Group binnen de vrijgegeven tranche.</p>

<h2>F · Risicomatrix en blootstelling</h2>
<table><tr><th>#</th><th>Risico</th><th>Kans</th><th>Impact</th><th>Maatregel</th><th>COBIT 2019</th></tr>{''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>' for a, b, c, d, e, f in RISKS)}</table>
<p class="cite" style="font-size:8pt">Kans en impact: inschatting van de groep (aanname). Privacy is een vrijgavevoorwaarde: Managed Data (APO14), Managed Compliance With External Requirements (MEA03).</p>
{exposure_table()}
<p class="cite" style="font-size:8pt">Welke fabrieken de 18 XP-lijnen hebben, is nog niet bekend (groep; de OT-nulmeting bevestigt het). Waar een XP-lijn niet op tijd geïsoleerd kan worden: getekende risicoacceptatie van maximaal zes maanden, met alarmering op die cel, remote access uit, USB geblokkeerd en een reserve-image klaar.</p>

<h2>G · Business case V7: tabellen</h2>
<h3>Investering per jaar (€ mln)</h3>
<table><tr><th>Post</th><th class="n">2027</th><th class="n">2028</th><th class="n">2029</th><th class="n">Totaal</th><th>Label</th></tr>{inv_rows}</table>
<h3>Winst- en verliesrekening (€ mln)</h3>
<table><tr><th>Jaar</th><th class="n">Baten</th><th class="n">Run</th><th class="n">EBITDA</th><th class="n">Afschr.</th><th class="n">EBIT</th></tr>{pl_rows}</table>
<h3>Gevoeligheid</h3>
<table><tr><th>Scenario</th><th class="n">Terugverdientijd</th><th class="n">NCW 5 jr</th><th class="n">NCW 7 jr</th></tr>{sens_rows}
<tr><td>Neerwaarts (25% verkoopbaar, 1 jaar later, kosten +15%)</td><td class="n">{jt(D['downside']['payback'])}</td><td class="n">{m(D['downside']['npv5'])}</td><td class="n">{m(D['downside']['npv7'])}</td></tr></table>

<h2>H · Aannameregister</h2>
<p>Casus = staat in de casus. Groep = input van de groep, te bevestigen (bijvoorbeeld door de OT-nulmeting). Aanname = schatting met bron of eigen onderbouwing. Volledige bronnen: context/sources.md.</p>
<table><tr><th>Wat</th><th>Label</th><th>Onderbouwing</th></tr>
<tr><td>Multinational in de energiesector met meerdere productie- en assemblagelocaties; succesvolle sensorpilot in één fabriek; OT bedrijfskritisch; terughoudendheid bij wijzigingen</td><td class="label">casus</td><td>Casusbeschrijving groep 3</td></tr>
<tr><td>Achterstand in data-, analytics-, AI- en OT/IT-integratievaardigheden</td><td class="label">casus</td><td>Casusbeschrijving groep 3</td></tr>
<tr><td>Budget van de RvC voor IoT, AI/ML, dataplatforms en training; SAFe als werkmodel</td><td class="label">casus</td><td>Casusbeschrijving groep 3</td></tr>
<tr><td>Vlakke netwerken, OEM-tunnels, 18 XP-lijnen, pilotfabriek zonder Maximo</td><td class="label">groep</td><td>Inventarisatie van de groep; te bevestigen door de OT-nulmeting 2027</td></tr>
{basis_rows}
<tr><td>Hersteltijden 8 / 24 / 48 uur per lijnklasse</td><td class="label">aanname</td><td>Voorstel van de groep; vast te stellen met de plantmanagers</td></tr>
<tr><td>NIS2: Buderus is een belangrijke entiteit</td><td class="label">aanname</td><td>Redenering op bijlage II en de omvang; we handelen alsof de plicht nu geldt; juridische toets van de categorie in Q1 2027</td></tr>
<tr><td>Incidentillustratie € {m(D['incident_illustration']['two_weeks_one_plant'])} mln</td><td class="label">aanname</td><td>{D['incident_illustration']['note']}</td></tr></table>

<h2>I · Bronnen (APA)</h2>
<div style="font-size:8.3pt;line-height:1.4">{''.join(f'<p style="padding-left:6mm;text-indent:-6mm;margin:0 0 1.2mm">{r}</p>' for r in refs)}</div>
</section>
"""


def page(html_body, title):
    return f"""<!doctype html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{CSS}</style></head><body>{html_body}</body></html>"""


os.makedirs(os.path.join(EXPORTS, "build"), exist_ok=True)
full = os.path.join(EXPORTS, "buderus-point-of-view.html")
open(full, "w", encoding="utf-8").write(page(cover + body + appendix, "Buderus Point of View"))
render_pdf(full, os.path.join(EXPORTS, "buderus-point-of-view.pdf"))
# body-only render, to count the body pages
bodyonly = os.path.join(EXPORTS, "_body-only.html")
open(bodyonly, "w", encoding="utf-8").write(page(body, "body"))
render_pdf(bodyonly, os.path.join(EXPORTS, "build", "pov-body-only.pdf"))
os.remove(bodyonly)
import pypdf  # noqa: E402
n_body = len(pypdf.PdfReader(os.path.join(EXPORTS, "build", "pov-body-only.pdf")).pages)
_pages = pypdf.PdfReader(os.path.join(EXPORTS, "buderus-point-of-view.pdf")).pages
n_all = len(_pages)
# round 3: count the body in the final PDF (after the cover, before the appendix)
n_body = next(i for i, pg in enumerate(_pages) if "BIJLAGEN · BUITEN DE PAGINATELLING" in pg.extract_text()) - 1
words = len(__import__("re").sub(r"<[^>]+>", " ", body).split())
print(f"body pages: {n_body}, total pages: {n_all}, body words incl. tables: {words}")
