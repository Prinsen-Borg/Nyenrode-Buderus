# Netwerkindeling in OT/IT omgeving

## In een OT/IT omgeving wat zijn zones en conduits

In een OT/IT-omgeving zijn zones en conduits de kernconcepten uit de IEC 62443-norm (de internationale standaard voor industriële cybersecurity) om netwerken veilig te segmenteren en te beschermen.

1. Zones (Veiligheidszones)

Een zone is een logische of fysieke groepering van systemen, apparaten of assets (zoals PLC's, sensoren, SCADA-servers of kantoor-pc's) die dezelfde beveiligingseisen delen.
• Doel: Het isoleren van kritieke productieprocessen van minder betrouwbare netwerken (zoals het kantoornetwerk of internet). Als er een cyberaanval plaatsvindt in één zone, voorkomt de segmentatie dat deze zich vrijelijk verspreidt naar de rest van de fabriek of installatie.
• Voorbeelden:
	• Enterprise Zone (IT): Kantoorcomputers, e-mailservers, ERP-systemen.
	• DMZ (Demilitarized Zone): Een bufferzone tussen IT en OT waar data wordt uitgewisseld (bijv. een historian-server).
	• Control Zone (OT): SCADA-systemen en HMI's (bedieningspanelen).
	• Field/Process Zone (OT): PLC's, sensoren en actuatoren op de werkvloer.

2. Conduits (Verbindingskanalen)

Een conduit is het gecontroleerde communicatiekanaal (de "brug" of "pijpleiding") dat gegevensverkeer tussen twee of meer zones mogelijk maakt.
• Doel: Ervoor zorgen dat informatie alleen op een veilige, gecontroleerde en geautoriseerde manier van de ene zone naar de andere stroomt. Alle communicatie die niet expliciet via een conduit is toegestaan, wordt geblokkeerd.
• Voorbeelden:
	• Een firewall met strikte regels (Access Control Lists) tussen het kantoornetwerk en de productievloer.
	• Een data-diode (een fysiek apparaat dat data maar in één richting doorlaat, bijvoorbeeld van OT naar IT voor monitoring, zonder dat er iets terug kan).
	• Een versleutelde VPN-verbinding voor een leverancier die op afstand onderhoud moet plegen aan een machine.

Samenvatting in één vergelijking


Concept	Betekenis	Analogie (Huis/Gebouw)	Technische invulling
Zone	Groep systemen met gelijk risicoprofiel	Kamers met verschillende beveiligingsniveaus (hal, kantoor, kluis)	VLAN's, fysiek gescheiden netwerken
Conduit	Beveiligde verbinding tussen zones	Beveiligde deuren, sluizen en pasjessystemen tussen de kamers	Firewalls, routers, data-diodes, VPN's

Als je wilt, kan ik je helpen dit concreter te maken. Laat me weten:
• Om wat voor type omgeving of sector het gaat (bijv. productie, waterbeheer, energie)
• Wat je huidige doel is (bijv. een netwerkontwerp opzetten, voldoen aan NIS2/IEC 62443, of een bestaande situatie in kaart brengen)
Dan kan ik een passend voorbeeld van een zone-indeling voor je schetsen.

## Toepassing in Industriele manufactoring in de energiesector, bv warmtepompen

In een fabriek voor industriële manufacturing in de energiesector (zoals de productie van warmtepompen), is een strikte scheiding tussen OT en IT cruciaal. Je hebt niet alleen te maken met de continuïteit van de assemblagelijnen, maar vaak ook met testopstellingen (waar koudemiddelen, hoge druk en elektriciteit bij elkaar komen) en slimme producten die tijdens de productie al van firmware of certificaten worden voorzien.
Hieronder staat een concreet voorbeeld van hoe je zones en conduits inricht voor een warmtepompenfabriek, gebaseerd op het Purdue-model en IEC 62443.

### Voorbeeld Zone-indeling (Van boven naar beneden)


1. Enterprise Zone (IT - Kantoor)

• Wat zit erin: ERP-systemen (bijv. SAP voor inkoop/orders), e-mail, kantoor-pc's.
• Risicoprofiel: Hoog risico op phishing/ransomware via internet, maar geen directe fysieke schade bij uitval.

2. Industrial DMZ (IDMZ - De Bufferzone)

• Wat zit erin: Jump-hosts (voor remote onderhoud), patch-management servers, en een Historian-mirror (kopie van productiedata).
• Doel: Er is geen direct verkeer toegestaan tussen IT en OT. Alle data moet via deze bufferzone.

3. Manufacturing Operations Zone (OT - Aansturing)

• Wat zit erin: MES (Manufacturing Execution System dat werkorders naar de lijn stuurt), SCADA-servers en centrale kwaliteitsregistratie.
• Doel: Coördineert wat er gebouwd wordt en slaat testresultaten van elke geproduceerde warmtepomp op (traceability).

4. Cell / Area Zones (OT - De Productielijnen)

In plaats van één groot productienetwerk, deel je de vloer op in losse zones per productiestap, zodat een storing in één cel niet de hele fabriek platlegt:
• Zone 4A (Assemblagelijn): PLC's van transportbanden, robots en schroefmachines.
• Zone 4B (Vul- en Lekteststations): Machines die koudemiddel vullen en vacuümtesten doen.
• Zone 4C (End-of-Line Testbanken - Kritiek!): Hier worden warmtepompen onder hoogspanning en druk getest. Deze zone heeft een hoog veiligheidsrisico (Safety) en moet extra zwaar geïsoleerd worden.
• Zone 4D (Firmware & Provisioning): Het station waar de besturingsprintplaat van de warmtepomp wordt geflasht met software en unieke IoT-certificaten (zodat de eindklant hem later met een app kan bedienen).

5. Safety Zone (SIS - Safety Instrumented Systems)

• Wat zit erin: Noodstops, gasdetectie (bijv. bij gebruik van brandbare koudemiddelen zoals propaan/R290 in de fabriek) en brandblusinstallaties.
• Doel: Volledig gescheiden van het reguliere besturingsnetwerk om manipulatie uit te sluiten.

### Belangrijke Conduits (De verbindingen)


Van Zone	Naar Zone	Type Conduit & Beveiliging	Welk verkeer mag erdoor?
Enterprise (IT)	IDMZ	Firewall (strikt gefilterd)	ERP stuurt productieorders naar de IDMZ; IT haalt KPI-rapportages op uit de Historian-mirror.
IDMZ	Operations (OT)	Firewall (andere fabrikant/regels)	MES haalt orders op uit de IDMZ. Data-diode (of eenrichtingsverkeer) stuurt productiedata naar de IDMZ.
Leverancier (Extern)	Cell Zone (bijv. Testbank)	Versleutelde VPN + MFA via Jump-host in IDMZ	Alleen tijdelijk opengezet door een operator voor onderhoud aan een specifieke testbank.
Operations (MES)	Zone 4D (Provisioning)	Geïsoleerd VLAN + Firewall	Alleen de specifieke firmware-image en het unieke certificaat voor dat ene serienummer.
Zone 4C (Testbank)	Operations (MES)	Firewall (alleen specifieke poorten)	Alleen het "Pass/Fail"-testrapport van de warmtepomp (bijv. via OPC UA of MQTT).


### Specifiek aandachtspunt voor warmtepompen (NIS2 & CRA)

Omdat warmtepompen een rol spelen in de energietransitie en vaak verbonden zijn met het internet (slimme netten / smart grids), krijg je waarschijnlijk te maken met zowel de NIS2-richtlijn (beveiliging van je eigen productieproces) als de Cyber Resilience Act (CRA) (beveiliging van het product dat je verkoopt).
De scheiding van Zone 4D (Provisioning) is hierbij essentieel: je wilt voorkomen dat malware vanuit je fabriek direct op de printplaten van duizenden nieuwe warmtepompen wordt geïnstalleerd.
Wil je hier verder op inzoomen? Laat me weten of je hulp wilt bij:
• Het uittekenen van een netwerkdiagram (bijv. in tekst/ASCII of structuur voor Visio)
• Het opstellen van concreet firewall-beleid voor een specifieke conduit
• De specifieke eisen rondom NIS2 of de Cyber Resilience Act (CRA) voor jouw fabriek


## Wat is het Purdue-model 

Het Purdue-model (officieel het Purdue Enterprise Reference Architecture of PERA) is een hiërarchisch referentiemodel dat een fabrieksnetwerk opdeelt in zes overzichtelijke lagen om de scheiding tussen IT (kantoor) en OT (productievloer) veilig in te richten.
Het model helpt om te bepalen welke systemen met elkaar mogen communiceren en waar beveiligingsmaatregelen (zoals firewalls) moeten komen.

### De opbouw van het Purdue-model (van onder naar boven)


OT-domein (Operationele Technologie)

• Level 0 – Het fysieke proces: De daadwerkelijke hardware op de vloer die het werk doet. Denk aan sensoren, kleppen, motoren, temperatuursensoren en robots in de assemblagelijn.
• Level 1 – Basisbesturing (Control): De apparaten die Level 0 aansturen en uitlezen, zoals PLC's (Programmable Logic Controllers) en RTU's.
• Level 2 – Toezicht en bediening (Supervisory): De systemen waarmee operators het proces op de lijn volgen en bijsturen, zoals SCADA-systemen en HMI's (touchscreens op de machines).
• Level 3 – Productiebeheer (Operations): De overkoepelende fabriekssystemen die de productie plannen, kwaliteit bewaken en data verzamelen, zoals een MES (Manufacturing Execution System) en de centrale Historian.

De Scheidingslijn

• Level 3.5 – Industrial DMZ (IDMZ): De verplichte bufferzone tussen OT en IT. Hier staan tussenstations (zoals jump-hosts en kopieën van databases) zodat systemen uit Level 4 nooit rechtstreeks in Level 3 of lager kunnen kijken.

IT-domein (Informatietechnologie)

• Level 4 – Bedrijfsplanning & Logistiek (Enterprise): Het reguliere kantoornetwerk met systemen voor inkoop, voorraadbeheer, financiën en klantorders (zoals ERP/SAP en e-mail).
• Level 5 – Extern / Internet: Alles buiten het bedrijfsnetwerk, zoals clouddiensten, leveranciers voor onderhoud op afstand en verbindingen met het internet.

### Hoe verhoudt het Purdue-model zich tot Zones en Conduits?

Je kunt het Purdue-model zien als de plattegrond van je fabriek, terwijl zones en conduits (uit de IEC 62443-norm) de beveiligingsregels op die plattegrond zijn:
1. Horizontale scheiding (Purdue): Je scheidt de verschillende functies van elkaar (kantoor vs. productiebeheer vs. machinebesturing).
2. Verticale scheiding (Zones): Binnen één Purdue-laag (bijvoorbeeld Level 1/2) maak je losse zones per productielijn (bijv. assemblagelijn vs. testbank).
3. Conduits: Je plaatst firewalls of data-diodes tussen de verschillende Purdue-lagen en tussen de losse zones om het dataverkeer strikt te controleren.
Wil je zien hoe dit er visueel uitziet? Ik kan een overzichtelijk diagram voor je uittekenen waarin de Purdue-lagen zijn gecombineerd met de zones en conduits voor een warmtepompenfabriek. Laat maar weten of je dat wilt!
