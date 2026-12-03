# Builds exports/buderus-point-of-view.html and .pdf (A4, Dutch). Body 6-8 pages + appendix.
# Run from anywhere: python3 exports/src/build_pov.py
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (MODEL, FONTFACE, TOKENS, DIAGRAM_CSS, EXPORTS, m, arch_diagram, roadmap_diagram,  # noqa: E402
                    gate_diagram, cashflow_chart, besluiten_html, render_pdf)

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
.fig-arch{font-size:9.6pt} .fig-rm{font-size:7.6pt} .fig-gate{font-size:9.4pt}
ol.dec{margin:1mm 0 3mm;padding:0;list-style:none;counter-reset:d}
ol.dec li{counter-increment:d;display:grid;grid-template-columns:7mm 1fr;padding:1.4mm 0;border-bottom:1px solid var(--border);font-size:9.6pt}
ol.dec li::before{content:counter(d);color:var(--interactive);font-weight:600}
.cite{color:var(--text-secondary)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:6mm}
.brk{break-before:page}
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
"""

dec = besluiten_html()


def pct(x):
    return f"{round(x*100)}%"


# ----------------------------------------------------------------------------- BODY
body = f"""
<div class="eyebrow">Point of View · CIO · ter besluitvorming in het directieoverleg van 16 december 2026</div>
<h1>Eén digitaal fundament, lokale regie: zo maken we data, AI en IoT structureel in productie en onderhoud</h1>
<div class="meta"><span>Aan: Bert Smit (CEO) en de Raad van Bestuur, met Hubert Zwiers (CFO) · ter info: Raad van Commissarissen</span><span>Van: Louw Fokker, CIO · Groep 3</span></div>

<div class="thesis"><b>Ons standpunt.</b> Buderus standaardiseert het digitale fundament op groepsniveau: één data- en AI-platform, één manier om fabrieken veilig aan te sluiten en één besturing van de uitrol. De fabrieken passen dat fundament toe binnen hun eigen OT-, veiligheids- en continuïteitsgrenzen: de besturing van machines blijft lokaal en de plantmanager houdt een go/no-go die geen centraal besluit opheft. We schalen per fabriek en per toepassing op, in drie batches van 2027 tot 2029, en alleen als waarde, technische geschiktheid en continuïteit zijn aangetoond. Daarvoor vragen wij vandaag vijf besluiten en € 48 mln in drie tranches, terugverdiend in {m(B['payback'])} jaar.</div>

<p>De pilot in één fabriek heeft laten zien dat sensordata voorspellend onderhoud, hogere beschikbaarheid en betere kwaliteit binnen bereik brengt. De pilot schaalt alleen niet vanzelf. Hij draait als losse proefomgeving op een moderne lijn, terwijl de andere fabrieken vlakke netwerken, leveranciers met eigen toegangstunnels en 18 legacy-lijnen op Windows XP en Profibus hebben. De werkelijke bottleneck is dus niet het AI-model, maar de grens tussen IT en OT: segmentatie, integratie en eigenaarschap. Deze Point of View beantwoordt de vraag van de CEO: hoe optimaliseren we de IT/OT-besturing zodat data-analyse, AI en IoT structureel deel worden van productie en onderhoud, met grip op veiligheid, continuïteit en schaalbaarheid? Het antwoord op de kernspanning, groepsstandaard tegenover plant-specifieke OT, is een scherpe knip: wat gedeeld kan worden is standaard, wat moet blijven draaien is lokaal.</p>

<h3>Vijf besluiten die wij u vragen</h3>
{dec}
<p>De Raad van Commissarissen heeft budget goedgekeurd voor IoT, AI/ML, dataplatforms en opleiding. De vraag is dus niet óf Buderus investeert, maar hoe en onder welke voorwaarden. De rest van dit stuk onderbouwt de vijf besluiten in de volgorde waarin de Raad ze zal toetsen: waarde, besturing, risico, architectuur, proces, mensen en planning.</p>

<h2><span class="no">1</span>Twee voor de hand liggende alternatieven, en waarom we ze niet kiezen</h2>
<p><b>"Rol de pilot nu overal uit."</b> Dat lijkt snel, maar de pilot draait op een lijn met moderne PLC's en OPC UA. Op standaardlijnen met twee PLC-families en op legacy-lijnen werkt dezelfde oplossing niet zonder extra koppelingen. Belangrijker: elke koppeling op een vlak netwerk vergroot het risico dat een aanval of storing van kantoor naar de lijn loopt. Groepsbreed uitrollen zonder OT-DMZ maakt van één pilot honderdtwintig nieuwe risico's, en dat raakt precies de productiecontinuïteit waar de fabrieken terecht terughoudend over zijn.</p>
<p><b>"Laat elke fabriek zelf kiezen."</b> Dat respecteert de lokale OT, maar levert tien platforms, tien OEE-definities en tien keer dezelfde integratiekosten op. Een AI-model dat op één lijn is getraind, is dan niet herbruikbaar op de volgende. De business case draait juist om schaal: het platform is een vaste kost die zich terugbetaalt met elke lijn die aansluit. Fabrieken laten kiezen beschermt de continuïteit, maar niet de waarde. Ons standpunt combineert de sterke kant van beide: centraal wat gedeeld kan worden, lokaal wat moet blijven draaien.</p>

<h2><span class="no">2</span>Business case: € 48 mln, terugverdiend in {m(B['payback'])} jaar, met poorten die het verlies begrenzen</h2>
<p>De business case (versie 6, R1) rekent met waarde, niet met omzet. Vier toepassingen op één platform leveren bij volledige uitrol € {m(D['full_runrate'])} mln per jaar op: voorspellend onderhoud € {m(D['usecase_runrate']['Voorspellend onderhoud'])} mln, live OEE € {m(D['usecase_runrate']['Live OEE'])} mln, AI-kwaliteitscontrole € {m(D['usecase_runrate']['AI-kwaliteitscontrole'])} mln en AI-energieoptimalisatie € {m(D['usecase_runrate']['AI-energieoptimalisatie'])} mln. De grootste post is extra verkoopbare output: de OEE stijgt van 65% naar 68%, goed voor 5% extra capaciteit, waarvan we de helft verkoopbaar achten tegen 47% brutomarge.</p>
<div class="flag"><b>De casus bevat geen pilotcijfers.</b> Alle baten zijn aannames van de groep of openbare benchmarks <span class="cite">(Deloitte, 2024; IEA, 2025; Manufacturing Digital, 2024; WorkTrek, 2025)</span> en blijven ruim onder wat de beste fabrieken halen <span class="cite">(World Economic Forum, 2025)</span>. Batch 1 levert de eerste gemeten waarden; poort 1 toetst ze.</div>
<p>Ten opzichte van versie 5 volgen de cijfers nu de roll-outroadmap. Baten komen pas binnen nadat een batch live is, en de toepassingen volgen elkaar op: voorspellend onderhoud en live OEE in 2027, AI-kwaliteit in 2028, AI-energie in 2029. Daarnaast bevat V6 € 11 mln aan kosten die V5 niet had: OT-nulmeting, batenmeting, het MES-sjabloon, legacy-integratie, security- en continuïteitstests en extra training. De investering stijgt daardoor van € 37 naar € 48 mln en de terugverdientijd van 2,5 naar {m(B['payback'])} jaar. Dat is minder mooi, maar wel verdedigbaar tegenover de CFO.</p>
<figure>{cashflow_chart()}<figcaption>Figuur 1. Netto kasstroom per jaar in € mln (vóór belasting) en de cumulatieve stand. Bron: business case V6, bijlage G.</figcaption></figure>
<table><tr><th>€ mln</th><th class="n">2027</th><th class="n">2028</th><th class="n">2029</th><th class="n">2030</th><th class="n">2031</th></tr>
<tr><td>Baten</td>{''.join(f'<td class="n">{m(x)}</td>' for x in B['benefits'])}</tr>
<tr><td>Runkosten</td>{''.join(f'<td class="n">{m(-x)}</td>' for x in B['run'])}</tr>
<tr><td>Investering (tranches)</td>{''.join(f'<td class="n">{m(-x)}</td>' for x in B['invest'])}</tr>
<tr class="tot"><td>Netto kasstroom</td>{''.join(f'<td class="n">{m(x)}</td>' for x in B['net'])}</tr></table>
<p>Voor de CFO tellen drie aannames het zwaarst. Is maar een kwart van de extra output verkoopbaar, dan wordt de terugverdientijd {m(S['verkoopbaar_25']['payback'])} jaar en is de netto contante waarde over vijf jaar licht negatief (€ {m(S['verkoopbaar_25']['npv5'])} mln). Stijgt de OEE twee in plaats van drie punten, dan is het {m(S['oee_2pt']['payback'])} jaar; loopt de uitrol een jaar uit, {m(S['vertraging_1jr']['payback'])} jaar. In het neerwaartse scenario, alle drie tegelijk ongunstig, verdient Buderus de investering pas na {m(D['downside']['payback'])} jaar terug. Daarom koppelen we het geld aan poorten: elke tranche hoort bij één batch en komt pas vrij als de vorige batch zijn criteria haalt. Stopt de Raad na batch 1, dan is € 16 tot 22 mln uitgegeven, houden drie fabrieken voorspellend onderhoud en live OEE, en blijft het platform bruikbaar. De netto contante waarde over vijf jaar is in het basisscenario € {m(B['npv5'])} mln bij 8% <span class="cite">(KPMG, 2026)</span>.</p>
<p>Het Business Model Canvas en het AI Canvas per toepassing staan in bijlage A <span class="cite">(Osterwalder &amp; Pigneur, 2010; Agrawal et al., 2018)</span>. Ze laten zien dat de waarde intern ligt, bij Operations en onderhoud, en dat elke toepassing een menselijke beslissing ondersteunt in plaats van vervangt.</p>

<h2><span class="no">3</span>Besturing: de Steering Group adviseert, de Raad financiert, de fabriek houdt een veto</h2>
<p>De case vraagt governance tussen Operations, Business, Finance, IT en OT (R2), met heldere besluitvorming, mandaten en escalatielijnen (R3). Wij scheiden de rollen bewust. De <b>Raad van Bestuur</b> stelt doelen, risicobereidheid en investeringskader vast en geeft per poort de volgende tranche vrij. De <b>Digital Operations Steering Group</b>, met Operations, Finance, IT, OT, Security en vertegenwoordigers van de fabrieken, prioriteert toepassingen, bewaakt waarde, risico en capaciteit, en adviseert de Raad bij elke poort; ze kan een stop van een fabriek of een securityblokkade niet opheffen. Voorgesteld is dat de COO haar voorzit en de CIO vicevoorzitter is. Bij verschil van inzicht legt de voorzitter de opties voor aan wie bevoegd is: de Raad voor investering en opschaling, de plantmanager voor lokale vrijgave, de CISO voor securityrisico.</p>
<p>De <b>Architecture &amp; Security Board</b> beheert de groepsstandaarden en beslist over tijdgebonden uitzonderingen, pas nadat de CISO heeft bevestigd dat het restrisico binnen de risicobereidheid blijft; wie een uitzondering aanvraagt, beslist er niet over mee. De <b>business owner</b> is eigenaar van de uitkomst, de procesverandering, de adoptie en de gerealiseerde baten; <b>Finance</b> valideert vóór elke poort de business case, de meetmethode en de gerealiseerde baten. <b>OT/Engineering</b> tekent af voor integratie, OT-veiligheid, test en wijziging, en kan een test pauzeren. De <b>plantmanager</b> geeft vóór elke test of livegang met productie-impact zijn eigen go/no-go en kan direct pauzeren. De <b>CISO</b> kan een uitrol blokkeren als het restrisico boven de risicobereidheid ligt. Besluiten, risico-eigenaren en uitzonderingen komen in één centraal register.</p>
<figure class="fig-gate">{gate_diagram()}<figcaption>Figuur 2. Wie beslist bij poort 1 (eind 2027) en poort 2 (eind 2028). De plantmanager en de CISO hebben een eigen stopmandaat naast het besluit van de Raad.</figcaption></figure>
<p>Binnen elke batch doorloopt iedere toepassing vier kleinere poorten (G0 selectie, G1 ontwerp en investering, G2 plant gereed en test, G3 waardebewijs en opschaling). Die beslist de Steering Group binnen de vrijgegeven tranche; ze zijn geen extra bestuursbesluiten. Geen poort leidt automatisch tot uitrol naar alle fabrieken: haalt een toepassing de criteria niet, dan wordt ze aangepast, beperkt, uitgesteld of gestopt. De Steering Group komt maandelijks bijeen; de agile teams plannen per kwartaal in een PI-planning waar de fabrieken aan tafel zitten. De PI-planning vertaalt prioriteiten naar werk en neemt geen investerings- of risicobesluiten.</p>
<p>Escalatie loopt langs vijf lijnen. Een risico in de fabriek: de plantmanager pauzeert en OT onderzoekt. Een afwijking van een standaard: geen uitrol tot de Architecture &amp; Security Board heeft beslist. Een securityrisico boven de risicobereidheid: de CISO blokkeert, dan de Steering Group en zo nodig de Raad. Een afwijking in baten of budget: de Steering Group, en buiten haar mandaat de Raad. Een incident in meerdere fabrieken: direct COO, CIO en CISO, waarna de Steering Group het herstel coördineert. De volledige RACI staat in bijlage E. COBIT 2019 is het kader achter deze rollen: wie beslist, wie is eigenaar en hoe meten we <span class="cite">(ISACA, 2018)</span>.</p>

<h2><span class="no">4</span>Risico's: de grootste zitten op de IT/OT-grens, en elk heeft een maatregel en een COBIT-eigenaar</h2>
<p>De case vraagt de cybersecurity-, privacy-, OT- en third-party risico's expliciet te maken (R8) en de maatregelen te koppelen aan COBIT 2019 (R9). De tabel noemt per onderwerp uit de case de maatregel, het moment in de roadmap en de COBIT-doelstelling. De volledige mapping en de risicomatrix staan in bijlage D en F.</p>
<table><tr><th>Onderwerp</th><th>Maatregel</th><th>Wanneer</th><th>COBIT 2019</th></tr>
<tr><td>Netwerksegmentatie</td><td>OT-DMZ per fabriek, zones en conduits (IEC 62443), alleen noodzakelijke stromen, monitoring</td><td>2027 (3), 2028 (10)</td><td>APO13, DSS05, BAI10</td></tr>
<tr><td>Remote access</td><td>Eén jump-host met MFA, persoonlijke en tijdelijke accounts, sessie-opname; OEM-tunnels dicht</td><td>per batch</td><td>APO10, APO13, DSS05</td></tr>
<tr><td>Machine- en sensorintegratie</td><td>OT-beoordeling vóór aansluiten; alleen-lezen via edge; test per zone</td><td>elke batch</td><td>BAI02, BAI03, BAI10</td></tr>
<tr><td>Patch- en changemanagement</td><td>OT-changeprocedure, onderhoudsvensters, getest terugvalplan; XP-systemen isoleren</td><td>2028, legacy 2029</td><td>BAI06, BAI10, DSS01</td></tr>
<tr><td>Leveranciersafhankelijkheid</td><td>Exit-, data-export- en supporteisen in de platformreview; OPC UA en MQTT</td><td>Q1 2027</td><td>APO10, APO12, APO05</td></tr>
<tr><td>Data-integriteit</td><td>Herkomst, tijdstempels, kwaliteitsregels, modelmonitoring; juistheid van meldingen meten</td><td>vanaf 2027</td><td>APO14, BAI10, MEA02</td></tr>
<tr><td>Productiecontinuïteit</td><td>Besturing en MES lokaal; edge buffert; continuïteitstests; go/no-go plantmanager</td><td>elke batch (G2)</td><td>EDM03, DSS01, DSS04</td></tr>
<tr><td>Privacy</td><td>Privacytoets vóór cloud-uitwisseling; dataminimalisatie, rolgebaseerde toegang, bewaartermijnen</td><td>vóór livegang platform</td><td>APO14, APO13, MEA03</td></tr></table>
<p>COBIT bepaalt wie beslist en verantwoordt; IEC 62443 bepaalt hoe we OT technisch beveiligen. Drie restrisico's moet de Raad kennen. Legacy-lijnen op Windows XP blijven onpatchbaar tot ze vervangen worden; isoleren verkleint het risico, maar neemt het niet weg. Poort 1 beoordeelt batch 1 op hooguit zes maanden meetdata. En open standaarden beperken de afhankelijkheid van één platformleverancier, maar heffen haar niet op.</p>

<h2><span class="no">5</span>Architectuur: hybride en federatief, met de runway steeds één batch vooruit</h2>
<p>De case vraagt een expliciete keuze voor edge-, cloud- of hybride verwerking en voor het IoT/data/AI-platform (R4). Wij kiezen <b>hybride en federatief</b>. Een volledig centrale cloudoplossing faalt op continuïteit: valt de verbinding weg, dan raakt dat de productie. Een volledig lokale oplossing per fabriek faalt op schaal: tien keer bouwen, tien OEE-definities, geen gedeelde modellen. Zo werkt de pilot nu. Hybride combineert beide: centraal wat gedeeld kan worden (data, modellen, standaarden), lokaal wat moet blijven draaien (besturing, MES, edge).</p>
<figure class="fig-arch">{arch_diagram()}<figcaption>Figuur 3. Doelarchitectuur 2029 volgens de lagen van ISA-95/Purdue. Data gaat omhoog via de IDMZ, modellen gaan naar de edge en advies naar MES en Maximo.</figcaption></figure>
<p>Het platform is één groepsplatform met vijf bouwstenen: inname via MQTT, opslag in een lakehouse met tijdreeksen, een gemeenschappelijk datamodel volgens ISA-95 met één OEE-definitie, MLOps om modellen te trainen, te registreren en naar de edge uit te rollen, en een OEE-cockpit. Het product kiezen we in het eerste kwartaal van 2027 na een eisen- en leveranciersreview op security, support, levensduur, data-export en exit. De pilotomgeving is een leerbron, geen standaard. MES draait lokaal in elke fabriek vanuit een groepssjabloon, zodat de productie doorgaat als het netwerk uitvalt.</p>
<p>Groepsstandaard zijn: het platform en datamodel, het IDMZ-patroon, de edge-referentiestack, OPC UA en MQTT, het MES-sjabloon, remote access via de jump-host en MLOps. De fabriek kiest zelf: merk van PLC en SCADA, sensoren per lijn, onderhoudsvensters, lokale MES-configuratie, de volgorde van lijnen en het go/no-go. Het Business Activity Model onderbouwt die knip <span class="cite">(Anderson MacGyver, 2022)</span>: generieke activiteiten zoals machinedata verzamelen en OEE-rapportage zijn groepsstandaard; specifieke en stabiele activiteiten zoals het veilig besturen van een lijn blijven lokaal; nieuwe AI-toepassingen starten als productteam en schuiven na bewezen waarde op naar de standaard (bijlage B).</p>
<p>De <b>architecture runway</b> is in SAFe het technische fundament dat klaar moet zijn vóór de toepassingen erop gebouwd worden. Wij laten hem steeds één batch voorlopen. In 2027 komen het startplatform, het datamodel, MLOps, de OT-nulmeting in alle tien fabrieken, de IDMZ in de drie fabrieken van batch 1 en de jump-host. In 2028 volgen de platformbouwstenen, het MES-sjabloon met de koppeling ERP-MES-Maximo (advies wordt werkorder), de IDMZ in alle fabrieken en de energiemeters. In 2029 worden de legacy-lijnen eerst geïsoleerd en daarna alleen-lezend gekoppeld via gateways.</p>

<h2><span class="no">6</span>Proces- en OT-impact: onderhoud verschuift van kalender naar conditie</h2>
<p>De grootste procesverandering zit in onderhoud. Monteurs werken nu met vaste intervallen en reageren op storingen; straks signaleert het systeem afwijkingen dagen vooruit en beoordeelt de monteur of en wanneer hij ingrijpt. Het advies komt binnen als werkorder in Maximo. Productie krijgt per lijn live OEE in plaats van CSV-exports van gisteren. Kwaliteit verschuift van controle aan het eind van de lijn naar camera's bij het station.</p>
<table><tr><th>Proces</th><th>Van</th><th>Naar</th><th>OT-impact</th></tr>
<tr><td>Onderhoud</td><td>Vaste intervallen, na storing</td><td>Op conditie; monteur beslist op advies</td><td>Sensoren alleen-lezend; geen ingreep in besturing</td></tr>
<tr><td>Productiesturing</td><td>OEE per fabriek anders, CSV per dag</td><td>Eén OEE-definitie, live per lijn</td><td>Edge en lokale MES; koppeling in onderhoudsvenster</td></tr>
<tr><td>Kwaliteit</td><td>Eindcontrole, klachten achteraf</td><td>AI-camera bij het station</td><td>Vision-edge in eigen zone; geen terugkoppeling naar PLC</td></tr>
<tr><td>Energie</td><td>Factuur per fabriek</td><td>Meting en sturing per lijn</td><td>Submeters; AI adviseert schakelmomenten</td></tr>
<tr><td>Leverancierstoegang</td><td>Eigen tunnels van OEM's</td><td>Eén jump-host, tijdelijk, gelogd</td><td>OEM-contracten aanpassen</td></tr></table>
<p>Wat als het misgaat? Een foutieve melding markeert de monteur als vals-positief; die terugkoppeling verbetert het model. Valt de verbinding met het platform weg, dan draait de productie door, buffert de edge de data en komen er tijdelijk geen adviezen. Bij een onverwachte machineconditie blijven de bestaande veiligheidsprocedures leidend; AI adviseert alleen.</p>

<h2><span class="no">7</span>Mensen: eerst meten, dan bouwen, met een champion in elke fabriek</h2>
<p>De case noemt een duidelijke achterstand in data-, analytics-, AI- en OT/IT-integratievaardigheden (R6, R7). Buderus hoeft geen softwarebedrijf te worden, maar moet toepassingen zelf kunnen beoordelen, beheren en veilig aanpassen. Wij <b>bouwen</b> zelf wat de machines raakt: OT/IT-integratie, OT-security, data-engineering en productownership vanuit Operations. Wij <b>kopen</b> het platform, de sensoren en standaardtraining. Wij <b>lenen</b> AI-specialisten en een implementatiepartner, met de afspraak dat zij kennis overdragen. Het werkmodel is een centraal team (een data- en AI-team van circa vijftien mensen en platformteams in de release train "Digital Operations") plus in elke fabriek een digital champion en een vaste OT-engineer. Talentmanagement krijgt een loopbaanpad van monteur naar OT/IT-integrator, rotatie tussen fabrieken en Group IT, en certificering die meeloopt met de poorten.</p>
<p>Het leerpad volgt de roadmap. In 2027 meten we de vaardigheden in alle tien fabrieken, benoemen we de champions en ontwerpen operators en monteurs van batch 1 de meldingen en dashboards mee. In 2028 traint elke batch vóór livegang en vertelt de pilotfabriek haar verhaal aan de volgende fabrieken. In 2029 gaat het leren over naar de normale HR-cyclus. Het mensenprogramma kost € 6 mln aan investering plus € 0,5 mln per jaar voor de champions.</p>
<p><b>Verandermanagement.</b> De terughoudendheid in de fabrieken gaat over productiecontinuïteit, en dat is terecht. Ons antwoord is dat continuïteit is ingebouwd en niet beloofd: besturing en MES blijven lokaal, de edge buffert, en de plantmanager heeft een go/no-go die niemand opheft. Daarnaast betrekken we operators vóór het ontwerp, maken we zichtbaar welke beslissingen AI ondersteunt en welke bij mensen blijven, en is adoptie per fabriek een poortcriterium. Zo wordt verandering iets wat de fabriek zelf mee vormgeeft.</p>

<h2><span class="no">8</span>Roadmap en volgende stappen: drie batches, twee poorten, één release train</h2>
<figure class="fig-rm">{roadmap_diagram()}<figcaption>Figuur 4. Buderus ICT-roadmap 2027–2029 met vijf sporen, drie batches en twee poorten. Doel: van één pilot naar 120 gekoppelde lijnen, OEE van 65% naar 68%, € 37,9 mln baten per jaar bij volledige uitrol.</figcaption></figure>
<p>De uitvoering loopt via SAFe, het werkmodel dat de directie heeft gekozen (R14): één Agile Release Train "Digital Operations" met productteams per toepassing, waarin Operations, OT, data en IT samen zitten, en platformteams voor edge, data en AI, OT-security en integratie. Zo integreren we de business- en IT-ketens: dezelfde teams leveren en beheren, en de fabrieken plannen elk kwartaal mee.</p>
<p><b>De eerste honderd dagen.</b> Na het besluit stellen we in januari de Steering Group in en stelt de Raad de risicobereidheid vast. In januari start de OT-nulmeting in alle tien fabrieken en sluiten we de OEM-tunnels in de fabrieken van batch 1. In februari kiezen we het platform, maken we de pilotcijfers controleerbaar (nulmeting OEE, stilstand, hersteltijd, vals-positieven) en benoemen we de tien champions. In maart volgt de eerste PI-planning met de fabrieken, de privacytoets en het go/no-go van de plantmanagers van batch 1.</p>
<p>Wij vragen de Raad vandaag om de vijf besluiten. Daarmee start Buderus niet met een sprong, maar met een batch die zichzelf moet bewijzen, en houdt de Raad bij elke stap de hand aan de kraan.</p>
"""

# ----------------------------------------------------------------------------- APPENDIX
inv_rows = "".join(f'<tr><td>{l["line"]}</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in l["years"]) + f'<td class="n">{m(l["total"])}</td><td class="label">{l["label"]}</td></tr>' for l in D["invest_lines"])
inv_rows += '<tr class="tot"><td>Totaal (= tranches)</td>' + "".join(f'<td class="n">{m(v)}</td>' for v in D["invest_year"]) + f'<td class="n">{m(D["invest_total"])}</td><td></td></tr>'
pl_rows = "".join(f'<tr><td>{p["year"]}</td><td class="n">{m(p["benefits"])}</td><td class="n">{m(p["run"])}</td><td class="n">{m(p["ebitda"])}</td><td class="n">{m(p["depr"])}</td><td class="n">{m(p["ebit"])}</td></tr>' for p in D["pl"])
sens_rows = "".join(f'<tr><td>{a}</td><td class="n">{m(S[k]["payback"])} jaar</td><td class="n">{m(S[k]["npv5"])}</td></tr>' for a, k in [
    ("Basis", "basis"), ("25% i.p.v. 50% verkoopbaar", "verkoopbaar_25"), ("OEE +2 i.p.v. +3 punten", "oee_2pt"),
    ("Uitrol 1 jaar later", "vertraging_1jr"), ("Kosten 25% hoger", "kosten_plus_25")])

refs = [
    "Agrawal, A., Gans, J., &amp; Goldfarb, A. (2018). <i>Prediction machines: The simple economics of artificial intelligence</i>. Harvard Business Review Press.",
    "Anderson MacGyver. (2022). <i>White paper multimodality: Business Activity Model</i>. Anderson MacGyver.",
    "Ariston Group. (2026, 3 maart). <i>FY 2025 results</i> [Persbericht]. https://www.aristongroup.com/en/investors",
    "BDR Thermea Group. (2026, 30 maart). <i>Annual review 2025</i>. https://www.bdrthermeagroup.com",
    "Bosch. (2026). <i>Business year 2025 of the Bosch Home Comfort Group in figures</i>. https://www.bosch-presse.de/pressportal/de/en/business-year-2025-of-the-bosch-home-comfort-group-in-figures-280903.html",
    "Deloitte. (2024). <i>Predictive maintenance</i> [Position paper]. https://www.deloitte.com/content/dam/assets-zone2/de/de/docs/about/2024/Deloitte_Predictive-Maintenance_PositionPaper.pdf",
    "Gartner. (2025, 20 oktober). <i>Gartner identifies the top strategic technology trends for 2026</i> [Persbericht]. https://www.gartner.com/en/newsroom/press-releases/2025-10-20-gartner-identifies-the-top-strategic-technology-trends-for-2026",
    "International Electrotechnical Commission. (z.d.). <i>IEC 62443: Security for industrial automation and control systems</i> [Normenreeks]. IEC.",
    "International Energy Agency. (2025). <i>Energy and AI</i>. https://www.iea.org/reports/energy-and-ai",
    "ISACA. (2018). <i>COBIT 2019 framework: Governance and management objectives</i>. ISACA.",
    "KPMG. (2026). <i>Cost of capital study 2026</i>. https://kpmg.com/de/en/insights/business-performance-and-resilience/capital-cost-study.html",
    "Manufacturing Digital. (2024). <i>How P&amp;G cut scrap up to 20% with AI inspection</i>. https://manufacturingdigital.com/news/quality-how-p-g-cut-scrap-up-to-20-with-ai-inspection",
    "McKinsey &amp; Company. (2020). <i>Products and platforms: Is your technology operating model ready?</i> McKinsey &amp; Company.",
    "Osterwalder, A., &amp; Pigneur, Y. (2010). <i>Business model generation</i>. Wiley.",
    "Scaled Agile, Inc. (z.d.). <i>SAFe framework: Architectural runway; Agile Release Train; PI planning</i>. https://scaledagileframework.com",
    "Siemens. (2024). <i>The true cost of downtime 2024</i>. https://assets.new.siemens.com/siemens/assets/api/uuid:1b43afb5-2d07-47f7-9eb7-893fe7d0bc59/TCOD-2024_original.pdf",
    "Tractian. (2025). <i>The true cost of a condition monitoring program</i>. https://tractian.com/en/blog/the-true-cost-of-a-condition-monitoring-program",
    "World Economic Forum. (2025, januari). <i>Global Lighthouse Network 2025</i> [Persbericht]. https://www.weforum.org",
    "WorkTrek. (2025). <i>Debunking 7 myths about OEE</i>. https://worktrek.com/blog/overall-equipment-effectiveness/",
]

appendix = f"""
<section class="appx brk">
<div class="eyebrow">Bijlagen · buiten de paginatelling</div>
<h1 style="font-size:17pt">Bijlagen bij de Point of View</h1>

<h2>A · Business Model Canvas en AI Canvas</h2>
<p>Business Model Canvas van het programma "Digitale Fabriek" <span class="cite">(Osterwalder &amp; Pigneur, 2010; sjabloon in de cursusliteratuur)</span>. De klant is intern: de waarde ontstaat in de fabrieken.</p>
<div class="canvas">
  <div style="grid-column:1;grid-row:1/3"><b>Partners</b>Platformleverancier (na review) · implementatiepartner · OEM's (via jump-host) · AI-partner met kennisoverdracht · sensorleveranciers</div>
  <div style="grid-column:2;grid-row:1"><b>Kernactiviteiten</b>Fabrieken veilig aansluiten · data modelleren · modellen trainen en uitrollen · advies in werkorders</div>
  <div style="grid-column:3;grid-row:1/3"><b>Waardepropositie</b>Minder ongeplande stilstand, hogere OEE (65 → 68%), minder afkeur, lagere energiekosten, zonder risico voor productiecontinuïteit</div>
  <div style="grid-column:4;grid-row:1"><b>Relatie</b>Productteams met Operations erin; champion per fabriek; PI-planning per kwartaal</div>
  <div style="grid-column:5;grid-row:1/3"><b>Klantsegmenten</b>Plantmanagement · onderhoud · operators · kwaliteit · energie- en facilitair beheer; indirect klanten via leverbetrouwbaarheid</div>
  <div style="grid-column:2;grid-row:2"><b>Middelen</b>Groepsplatform · IDMZ per fabriek · edge · data- en AI-team · OT-engineers · pilotdata</div>
  <div style="grid-column:4;grid-row:2"><b>Kanalen</b>OEE-cockpit · Maximo-werkorders · meldingen op de vloer · MES</div>
  <div style="grid-column:1/3;grid-row:3"><b>Kostenstructuur</b>€ 48 mln investering in drie tranches; € 8,5 mln runkosten per jaar vanaf 2030 (platform, team, beheer, governance, champions)</div>
  <div style="grid-column:3/6;grid-row:3"><b>Opbrengsten (waarde)</b>€ 37,9 mln per jaar bij volledige uitrol: marge op verkoopbare extra output € 23,5 · onderhoud € 4,0 · afkeur € 8,0 · energie € 2,4 mln (aannames)</div>
</div>
<p>AI Canvas per toepassing <span class="cite">(Agrawal et al., 2018)</span>: welke voorspelling, welk menselijk oordeel, welke actie.</p>
<table><tr><th></th><th>Voorspellend onderhoud</th><th>AI-kwaliteitscontrole</th><th>AI-energieoptimalisatie</th></tr>
<tr><td>Voorspelling</td><td>Kans op storing per machine in de komende dagen</td><td>Kans dat een product bij dit station afwijkt</td><td>Verbruik en pieken per lijn</td></tr>
<tr><td>Oordeel (mens)</td><td>Monteur: wel of niet ingrijpen, wanneer</td><td>Operator: afkeuren, herstellen of vrijgeven</td><td>Teamleider: schakelen of niet</td></tr>
<tr><td>Actie</td><td>Werkorder in Maximo, in gepland onderhoud</td><td>Product uit de lijn; oorzaak aanpakken</td><td>Stand-by en pieken afschakelen</td></tr>
<tr><td>Uitkomst</td><td>Minder stilstand, lager onderhoud</td><td>Minder afkeur en claims</td><td>Lagere kosten, minder CO₂</td></tr>
<tr><td>Data (input / training / feedback)</td><td>Trilling, temperatuur, stroom; Maximo-historie; vals-positief-knop</td><td>Camerabeelden; gelabelde fouten; MES-afkeur</td><td>Submeters; productieplan; schakelresultaat</td></tr>
<tr><td>Risico</td><td>Vals-positieven, oververtrouwen</td><td>Gemiste fouten, drift door nieuw product</td><td>Verstoring van productie bij afschakelen</td></tr></table>

<h2>B · Business Activity Model</h2>
<p>Per activiteit, niet per systeem, bepalen we de modaliteit <span class="cite">(Anderson MacGyver, 2022)</span>. Dit is de onderbouwing van de knip tussen groepsstandaard en fabriek (R13).</p>
<div class="bam">
  <div></div><div class="axh">Stabiel</div><div class="axh">Responsief</div>
  <div class="ax">Specifiek</div>
  <div class="q"><b>Specialized · lokaal</b>Productielijnen veilig besturen · OT-security per fabriek (zones op maat). Mandaat bij plantmanager en OT.</div>
  <div class="q"><b>Distinct · productteam</b>Storingen voorspellen met AI (nu één lijn) · nieuwe AI-toepassingen (kwaliteit, energie). Business case en poorten; na bewijs naar Adaptive.</div>
  <div class="ax">Generiek</div>
  <div class="q"><b>Common · groepsstandaard</b>Finance en ERP · onderhoud plannen en registreren (één groepsproces in Maximo, lokale uitvoering).</div>
  <div class="q"><b>Adaptive · groepsplatform</b>Machinedata verzamelen en ontsluiten · OEE-rapportage met één definitie.</div>
</div>
<p>Consequentie: Common en Adaptive horen bij Group IT als standaard; Specialized blijft lokaal; Distinct start als productteam. Open punt voor de groep: is "onderhoud plannen" echt Common, of maakt de fabriek het Specialized?</p>

<h2>C · Gartner Top Strategic Technology Trends 2026: onze top 3</h2>
<p>Gartner noemt tien trends in drie thema's <span class="cite">(Gartner, 2025)</span>. Wij kiezen er drie die direct bij de digitale fabriek passen. Dit is onze selectie, geen rangorde van Gartner.</p>
<table><tr><th>Trend</th><th>Keuze</th><th>Waarom wel / niet voor Buderus</th></tr>
<tr><td><b>Physical AI</b></td><td><b>1</b></td><td>AI in machines en apparatuur die waarnemen, beslissen en handelen. Bij Buderus begint dit bij conditiebewaking en onderhoudsadvies; autonoom handelen op de lijn pas na aparte veiligheidsvalidatie (besluit 4).</td></tr>
<tr><td><b>AI Security Platforms</b></td><td><b>2</b></td><td>Zicht op en beveiliging van eigen en ingekochte AI-modellen. Nodig zodra modellen op 120 lijnen en aan de edge draaien; onderdeel van de securityarchitectuur, geen vervanging van OT-segmentatie.</td></tr>
<tr><td><b>Domain-Specific Language Models</b></td><td><b>3</b></td><td>Taalmodellen getraind op een vakgebied. Voor monteurs: onderhoudsdocumentatie en storingshistorie doorzoeken. Begrensd tot gevalideerde bronnen, nooit voor besturing.</td></tr>
<tr><td>Preemptive Cybersecurity</td><td>alternatief</td><td>Sterk relevant door de XP-lijnen; de groep overweegt deze in plaats van DSLM. Nu gedekt door IDMZ, SOC en isolatie.</td></tr>
<tr><td>Multiagent Systems</td><td>niet</td><td>Samenwerkende AI-agents: te vroeg zolang AI alleen adviseert.</td></tr>
<tr><td>Digital Provenance</td><td>niet</td><td>Herkomst van software en data: deels gedekt door datalineage (APO14); geen aparte trend nodig.</td></tr>
<tr><td>AI-Native Development Platforms, AI Supercomputing Platforms, Confidential Computing</td><td>niet</td><td>Gericht op softwareontwikkeling en rekenkracht op grote schaal; niet het knelpunt van Buderus.</td></tr>
<tr><td>Geopatriation</td><td>niet</td><td>Workloads terug naar nationale cloud: relevant voor de platformreview (exit-eisen), geen eigen spoor.</td></tr></table>
<p class="cite" style="font-size:8pt">De trendnamen komen uit openbare zoekresultaten bij het Gartner-persbericht; de pagina zelf was vanuit de bouwomgeving niet bereikbaar. Controleer de lijst vóór 16 december.</p>

<h2>D · COBIT 2019-mapping</h2>
<table><tr><th>Code</th><th>Doelstelling (ISACA)</th><th>Gebruikt voor</th></tr>
<tr><td>EDM02</td><td>Ensured Benefits Delivery</td><td>Tranches alleen na waardebewijs</td></tr>
<tr><td>EDM03</td><td>Ensured Risk Optimization</td><td>Risicobereidheid door de Raad; continuïteit; AI-advies</td></tr>
<tr><td>APO05</td><td>Managed Portfolio</td><td>Steering Group prioriteert; leveranciersrisico</td></tr>
<tr><td>APO07</td><td>Managed Human Resources</td><td>Skills, champions, talentpad</td></tr>
<tr><td>APO10</td><td>Managed Vendors</td><td>Remote access van OEM's; platformleverancier</td></tr>
<tr><td>APO12</td><td>Managed Risk</td><td>Risicoregister; AI-advies; leveranciers</td></tr>
<tr><td>APO13</td><td>Managed Security</td><td>Segmentatie, remote access, privacy</td></tr>
<tr><td>APO14</td><td>Managed Data</td><td>Data-integriteit, privacy, lineage</td></tr>
<tr><td>BAI02 / BAI03</td><td>Managed Requirements Definition / Solutions Identification and Build</td><td>Machine- en sensorintegratie; AI-oplossingen</td></tr>
<tr><td>BAI05</td><td>Managed Organizational Change</td><td>Adoptie per batch</td></tr>
<tr><td>BAI06</td><td>Managed IT Changes</td><td>Patch- en changemanagement in OT</td></tr>
<tr><td>BAI10</td><td>Managed Configuration</td><td>Assetinventaris, conduits, configuratie</td></tr>
<tr><td>DSS01 / DSS04</td><td>Managed Operations / Managed Continuity</td><td>Productiecontinuïteit, terugval</td></tr>
<tr><td>DSS05</td><td>Managed Security Services</td><td>IDMZ, jump-host, SOC</td></tr>
<tr><td>DSS06</td><td>Managed Business Process Controls</td><td>Mens beoordeelt AI-advies</td></tr>
<tr><td>MEA02 / MEA03</td><td>Managed System of Internal Control / Compliance With External Requirements</td><td>Datakwaliteit; privacy (AVG)</td></tr></table>

<h2>E · RACI</h2>
<table><tr><th>Activiteit</th><th>Raad</th><th>SG</th><th>A&amp;SB</th><th>Group IT</th><th>BO</th><th>Plant</th><th>OT</th><th>ART</th><th>CISO</th><th>Finance</th></tr>
<tr><td>Tranche vrijgeven bij poort</td><td>A</td><td>R</td><td>C</td><td>C</td><td>C</td><td>C</td><td>C</td><td>I</td><td>C</td><td>C</td></tr>
<tr><td>Toepassingen prioriteren (G0)</td><td>I</td><td>A</td><td>I</td><td>C</td><td>C</td><td>C</td><td>C</td><td>R</td><td>C</td><td>C</td></tr>
<tr><td>Business case, meetmethode valideren</td><td>I</td><td>C</td><td>–</td><td>C</td><td>C</td><td>–</td><td>C</td><td>C</td><td>–</td><td>A/R</td></tr>
<tr><td>Baten realiseren, adoptie, procesverandering</td><td>–</td><td>C</td><td>–</td><td>–</td><td>A</td><td>R</td><td>C</td><td>R</td><td>–</td><td>C</td></tr>
<tr><td>Architectuur, platform, standaarden</td><td>I</td><td>C</td><td>R</td><td>A</td><td>–</td><td>C</td><td>C</td><td>R</td><td>C</td><td>–</td></tr>
<tr><td>Uitzondering op standaard</td><td>–</td><td>I</td><td>A</td><td>C</td><td>C</td><td>C</td><td>C</td><td>I</td><td>R</td><td>–</td></tr>
<tr><td>OT-segmentatie en IDMZ</td><td>–</td><td>I</td><td>C</td><td>R</td><td>–</td><td>C</td><td>A</td><td>R</td><td>C</td><td>–</td></tr>
<tr><td>Remote access</td><td>–</td><td>I</td><td>C</td><td>R</td><td>–</td><td>I</td><td>R</td><td>–</td><td>A</td><td>–</td></tr>
<tr><td>Machine-integratie, OT-change, test</td><td>–</td><td>I</td><td>C</td><td>C</td><td>–</td><td>C</td><td>A/R</td><td>R</td><td>C</td><td>–</td></tr>
<tr><td>Go/no-go test of livegang</td><td>I</td><td>I</td><td>–</td><td>C</td><td>C</td><td>A/R</td><td>C</td><td>I</td><td>C</td><td>–</td></tr>
<tr><td>Toepassingen bouwen en beheren</td><td>–</td><td>I</td><td>–</td><td>C</td><td>C</td><td>C</td><td>C</td><td>A/R</td><td>C</td><td>–</td></tr>
<tr><td>Security- en privacy-eisen, blokkade</td><td>I</td><td>I</td><td>C</td><td>C</td><td>–</td><td>I</td><td>C</td><td>I</td><td>A/R</td><td>–</td></tr>
<tr><td>Skills en champions</td><td>I</td><td>C</td><td>–</td><td>R</td><td>C</td><td>A</td><td>R</td><td>C</td><td>C</td><td>–</td></tr></table>
<p class="cite" style="font-size:8pt">SG = Digital Operations Steering Group (voorgesteld: COO voorzitter, CIO vicevoorzitter); A&amp;SB = Architecture &amp; Security Board; BO = business owner (Operations); ART = Agile Release Train "Digital Operations".</p>

<h2>F · Risicomatrix</h2>
<table><tr><th>#</th><th>Risico (prioriteit)</th><th>Kans</th><th>Impact</th><th>Geborgd in</th><th>COBIT</th></tr>
<tr><td>1</td><td>Cyberaanval via de OT/IT-grens (vlak netwerk, OEM-tunnels, XP)</td><td>hoog</td><td>hoog</td><td>Architectuur: IDMZ, jump-host</td><td>APO13, DSS05</td></tr>
<tr><td>2</td><td>Productiestilstand door koppeling of wijziging</td><td>middel</td><td>hoog</td><td>Architectuur + G2, go/no-go</td><td>DSS01, DSS04</td></tr>
<tr><td>3</td><td>Baten niet aantoonbaar of output niet verkoopbaar</td><td>middel</td><td>hoog</td><td>Programma: poorten 1 en 2</td><td>EDM02, APO05</td></tr>
<tr><td>4</td><td>Legacy-lijnen niet veilig te koppelen</td><td>hoog</td><td>middel</td><td>Programma: legacy-batch 2029</td><td>BAI02, BAI06</td></tr>
<tr><td>5</td><td>Te weinig skills, geen adoptie</td><td>middel</td><td>middel</td><td>Programma: ART, champions</td><td>APO07, BAI05</td></tr>
<tr><td>6</td><td>Onbetrouwbare data of AI-advies</td><td>middel</td><td>middel</td><td>Platform + G3</td><td>APO14, DSS06</td></tr>
<tr><td>7</td><td>Afhankelijk van één platformleverancier</td><td>laag</td><td>middel</td><td>Architectuur: open standaarden</td><td>APO10, APO12</td></tr></table>
<p class="cite" style="font-size:8pt">Kans en impact: inschatting van de groep (aanname). Privacy is een vrijgavevoorwaarde (APO14, APO13, MEA03).</p>

<h2>G · Business case V6: tabellen en aannames</h2>
<h3>Investering per jaar (€ mln)</h3>
<table><tr><th>Post</th><th class="n">2027</th><th class="n">2028</th><th class="n">2029</th><th class="n">Totaal</th><th>Label</th></tr>{inv_rows}</table>
<div class="two"><div>
<h3>Winst- en verliesrekening (€ mln)</h3>
<table><tr><th>Jaar</th><th class="n">Baten</th><th class="n">Run</th><th class="n">EBITDA</th><th class="n">Afschr.</th><th class="n">EBIT</th></tr>{pl_rows}</table></div><div>
<h3>Gevoeligheid</h3>
<table><tr><th>Scenario</th><th class="n">Terugverdientijd</th><th class="n">NCW 5 jr</th></tr>{sens_rows}
<tr><td>Neerwaarts (25%, 1 jaar later, kosten +15%)</td><td class="n">{m(D['downside']['payback'])} jaar</td><td class="n">{m(D['downside']['npv5'])}</td></tr></table></div></div>
<h3>Aannames</h3>
<table><tr><th>Aanname</th><th>Waarde</th><th>Label</th></tr>
<tr><td>Fabrieken / lijnen</td><td>10 / 120 (102 standaard, 18 legacy)</td><td class="label">aanname</td></tr>
<tr><td>Omzet alle fabrieken</td><td>€ 2,0 mld (peers: Ariston € 2,7 mld, BDR Thermea € 1,9 mld)</td><td class="label">aanname, bron</td></tr>
<tr><td>OEE vandaag → doel; extra capaciteit</td><td>65% → 68%; 5%</td><td class="label">aanname (bron: 60–67% typisch)</td></tr>
<tr><td>Verkoopbaar deel / brutomarge</td><td>50% / 47%</td><td class="label">aanname / bron</td></tr>
<tr><td>Onderhoud / afkeur / energie</td><td>€ 40 / 40 / 30 mln per jaar; −10% / −20% / −8%</td><td class="label">aanname / bron</td></tr>
<tr><td>Batches</td><td>30 lijnen medio 2027; 72 in 2028; 18 legacy in 2029; halfjaareffect</td><td class="label">roadmap, aanname</td></tr>
<tr><td>Discontovoet / afschrijving</td><td>8% / 5 jaar</td><td class="label">bron / aanname</td></tr></table>

<h2>H · Bronnen (APA)</h2>
<div style="font-size:8.3pt;line-height:1.4">{''.join(f'<p style="padding-left:6mm;text-indent:-6mm;margin:0 0 1.2mm">{r}</p>' for r in refs)}</div>
</section>
"""


def page(html_body, title):
    return f"""<!doctype html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{CSS}</style></head><body>{html_body}</body></html>"""


os.makedirs(os.path.join(EXPORTS, "build"), exist_ok=True)
full = os.path.join(EXPORTS, "buderus-point-of-view.html")
open(full, "w", encoding="utf-8").write(page(body + appendix, "Buderus Point of View"))
render_pdf(full, os.path.join(EXPORTS, "buderus-point-of-view.pdf"))
# body-only render, to count the body pages
bodyonly = os.path.join(EXPORTS, "_body-only.html")
open(bodyonly, "w", encoding="utf-8").write(page(body, "body"))
render_pdf(bodyonly, os.path.join(EXPORTS, "build", "pov-body-only.pdf"))
os.remove(bodyonly)
import pypdf  # noqa: E402
n_body = len(pypdf.PdfReader(os.path.join(EXPORTS, "build", "pov-body-only.pdf")).pages)
n_all = len(pypdf.PdfReader(os.path.join(EXPORTS, "buderus-point-of-view.pdf")).pages)
words = len(__import__("re").sub(r"<[^>]+>", " ", body).split())
print(f"body pages: {n_body}, total pages: {n_all}, body words incl. tables: {words}")
