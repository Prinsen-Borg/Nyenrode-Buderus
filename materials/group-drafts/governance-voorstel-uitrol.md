# Governancevoorstel voor de uitrol van de digitale transformatie

**Status:** groepsconcept, 29 november 2026
**Doel:** besluitrechten en beheersing beschrijven voor de gefaseerde uitrol van data, AI en IoT naar de Buderus-fabrieken. Dit document werkt vooral case-eisen R2, R3 en R5 uit; het vervangt niet de volledige Point of View.

## 1. Uitgangspunt

Standaardiseer het digitale fundament op groepsniveau. Fabrieken passen dit toe binnen hun lokale OT-, veiligheids- en continuïteitsgrenzen. Schaal per fabriek en per usecase op zodra waarde, technische geschiktheid en continuïteit zijn aangetoond.

De Raad van Bestuur stelt kaders en investeringsruimte vast. De Digital Operations Steering Group stuurt het portfolio en doet voorstellen voor fasebesluiten. De Raad besluit over vrijgave van financiering per fase. De plantmanager behoudt een zelfstandig lokaal go/no-go voor productie-impact; een centraal besluit kan een lokale stop vanwege veiligheid of continuïteit niet opheffen.

## 2. Governanceorganen en mandaten

| Orgaan of rol | Samenstelling | Verantwoordelijkheid en besluitrecht |
|---|---|---|
| **Raad van Bestuur** | CEO, CFO, COO en CIO | Stelt doelen, risicobereidheid en investeringskader vast. Beslist over vrijgave van financiering per fase en groepsbrede opschaling op advies van de Steering Group. Delegeert geen lokale veiligheids- of continuïteitsbesluiten. |
| **Digital Operations Steering Group** | Operations, Finance, CIO/Group IT, OT/Engineering, CISO/security en privacy, business-eigenaren en vertegenwoordigers van fabrieken | Prioriteert usecases binnen het goedgekeurde kader; bewaakt baten, risico's, capaciteit en afhankelijkheden; beoordeelt fase-uitkomsten en adviseert de Raad. Is niet bevoegd om een lokale plant-go/no-go of een securityblokkade op te heffen. |
| **Architecture & Security Board** | Group IT-architectuur, OT/Engineering, security/privacy en relevante plantvertegenwoordiging | Beheert groepsstandaarden voor platform, integratie, OT-segmentatie en remote access. Beoordeelt architectuurafwijkingen en security-uitzonderingen. De indiener van een uitzondering is niet de enige of doorslaggevende goedkeurder. |
| **Business-/usecase-eigenaar** | Verantwoordelijke uit Operations of de business | Is accountable voor het beoogde bedrijfsresultaat, de procesverandering, adoptie en het realiseren en rapporteren van baten. |
| **CFO / Finance** | Finance vertegenwoordigd in de Steering Group | Valideert businesscase, meetmethode, aannames en gerealiseerde baten vóór een investerings- of opschalingsbesluit. |
| **CIO / Group IT** | Group IT en platformteams | Is eigenaar van groepsarchitectuur, centrale platformdiensten, integratiestandaarden en IT-roadmap. Beheert het MES-groepssjabloon; lokale MES-instanties blijven onder operationeel beheer van de plant. |
| **OT / Engineering** | Centrale OT-expertise en lokale engineering | Is verantwoordelijk voor machine- en sensorintegratie, OT-veiligheid, technische beoordeling, test- en wijzigingsprocedures en de inventarisatie en isolatie van legacy-systemen. |
| **Plantmanager** | Plantleiding, met lokale Operations | Beslist over lokale productie-impact, onderhoudsvensters, operationele acceptatie en het go/no-go voor elke test of uitrol op de plant. Kan een activiteit direct pauzeren. |
| **CISO / security- en privacyfunctie** | Centrale security- en privacyverantwoordelijken | Stelt security- en privacy-eisen, beoordeelt restrisico's en kan een uitrol blokkeren als het risico de vastgestelde risicobereidheid overschrijdt. |
| **SAFe ART en teams** | ART "Digital Operations", productteams per usecase en platformteams | Leveren de goedgekeurde roadmap in toetsbare stappen. PI-planning vertaalt portfolio-prioriteiten naar uitvoerbaar werk; teams accepteren geen restrisico namens directie of plant. |

### Voorzitterschap en besluitvorming

**Voorstel:** de COO zit de Steering Group voor; de CIO is vicevoorzitter. Dit is nog een groepsbesluit (`context/open-points.md`, punt 10). De COO past bij de operationele waarde van het programma; de CIO bewaakt de samenhang met architectuur en platform.

De Steering Group streeft naar consensus. Als die uitblijft, legt de voorzitter het verschil en de opties voor aan de bevoegde beslisser: de Raad voor investering en groepsbrede opschaling, de plantmanager voor lokale productieacceptatie en de bevoegde security- of architectuurrisico-eigenaar voor uitzonderingen. Besluiten, onderbouwing, risico-eigenaar en eventuele voorwaarden worden in een centraal besluiten- en uitzonderingenregister vastgelegd.

## 3. Fasepoorten en besluitrechten

De fasen sluiten aan op de roadmap in de boardpresentatie. De rollen bij elke poort zijn bewust gescheiden: de Steering Group beoordeelt en adviseert, de Raad besluit over financiering, en de plantmanager beslist over lokale operationele vrijgave.

| Poort | Beoordeling en vereiste input | Besluit |
|---|---|---|
| **G0 · Selectie** | Business-eigenaar beschrijft probleem, verwachte waarde, procesimpact, data en risico's. Finance en OT geven een eerste haalbaarheidscheck. | Steering Group bepaalt of de usecase naar uitwerking gaat, binnen het bestaande mandaat en budget. |
| **G1 · Ontwerp en investeringsfase** | Finance valideert de businesscase en meetmethode. Architecture & Security Board beoordeelt architectuur en standaarden. OT/Engineering beoordeelt machine-integratie, veiligheid en testbaarheid. Security en privacy beoordelen toegang, gegevens en restrisico's. | Steering Group doet een onderbouwd advies; de Raad geeft de volgende financieringsfase wel of niet vrij. |
| **G2 · Plantgereed en test** | OT/Engineering tekent technisch en wijzigingsmatig af; security- en privacyvoorwaarden zijn ingevuld; test-, terugval- en continuïteitsplan zijn beproefd. Operators en onderhoud zijn betrokken en geïnstrueerd. | De Raad besluit op advies van de Steering Group over voortzetting en financiering van de fase. Daarnaast geeft de plantmanager een zelfstandig lokaal go/no-go vóór elke test met productie-impact. Zonder alle vereiste technische, security- en lokale goedkeuringen start de test niet; een financieringsbesluit vervangt het lokale akkoord niet. |
| **G3 · Waardebewijs en opschaling** | Finance valideert meetresultaten; business-eigenaar rapporteert baten en procesadoptie; OT en Security bevestigen technische geschiktheid, incidentenstatus en continuïteit. De Steering Group beoordeelt afhankelijkheden en capaciteit. | Steering Group adviseert; de Raad beslist over de volgende financieringsfase en groepsbrede opschaling. Voor iedere nieuwe plant blijft het lokale go/no-go van de plantmanager verplicht. |

Geen poort leidt automatisch tot een uitrol naar alle fabrieken. Als de criteria niet zijn gehaald, wordt de usecase aangepast, beperkt, uitgesteld of gestopt. De roadmap in de boardpresentatie noemt expliciet validatie van pilotcijfers, een tweede plant, daarna gefaseerde uitrol en een aparte aanpak voor legacy-lijnen.

De terugkerende financieringspoorten zijn de uitvoering van het bestuursbesluit over gefaseerde investering; ze zijn geen extra categorie bestuursbesluiten naast de maximaal vijf besluiten in de PoV.

## 4. Veto's, uitzonderingen en conflicten

### Veiligheid en continuïteit

- De plantmanager of OT/Engineering pauzeert een lokale test of uitrol bij risico voor veiligheid, kwaliteit of productiecontinuïteit.
- Een lokale stop geldt totdat het risico is beoordeeld en de plantmanager opnieuw akkoord geeft. Geen centrale financierings- of architectuurbeslissing heft deze stop op.
- Bij onenigheid over een oplossing wordt het ontwerp aangepast of een alternatieve aanpak uitgewerkt; de productiegrens zelf is geen uitzondering die centraal kan worden goedgekeurd.

### Security en privacy

- De CISO kan een uitrol blokkeren zolang een securityrisico onaanvaardbaar is of een verplichte maatregel ontbreekt.
- Een security-uitzondering wordt schriftelijk beoordeeld door de CISO en de Architecture & Security Board, met eigenaar, einddatum, compenserende maatregelen en restrisico. De Architecture & Security Board besluit alleen over de uitzondering als de CISO vaststelt dat het restrisico binnen de vastgestelde risicobereidheid blijft; de indiener beslist niet mee over de eigen aanvraag.
- Een afwijking die het restrisico boven de door de Raad vastgestelde risicobereidheid brengt, wordt niet operationeel goedgekeurd. De Raad kan het risicokader herzien, maar een ongedocumenteerde uitzondering of lokale omzeiling is niet toegestaan.
- De privacyfunctie beoordeelt vóór cloud-uitwisseling of telemetrie of logs persoonsgegevens bevatten en welke waarborgen nodig zijn.

### Architectuur en leveranciers

- Architecture & Security Board kan tijdgebonden afwijkingen van groepsarchitectuurstandaarden goedkeuren als geen onaanvaardbaar security-, safety- of continuïteitsrisico ontstaat.
- De platformkeuze blijft open tot de eisen- en leveranciersbeoordeling is afgerond. Deze beoordeelt ten minste security, support, lifecycle, data-export, interoperabiliteit en exitmogelijkheden.
- Een centraal MES is niet als definitief ontwerp vastgelegd. De keuze moet borgen dat productie-uitvoering lokaal of lokaal-redundant kan doorgaan bij verbindingsuitval. Een centraal MES-template kan groepsstandaarden ondersteunen; lokale instanties en plantintegraties blijven onder lokaal OT-beheer.

### Write-back naar besturing

AI geeft standaard advies; operators of onderhoudsmedewerkers beoordelen dat advies. Terugschrijven naar machinebesturing is niet toegestaan zonder afzonderlijke safety- en changegoedkeuring. OT/Engineering voert de technische veiligheidsbeoordeling en changegoedkeuring uit, de CISO beoordeelt security, en de plantmanager geeft het lokale go/no-go. Een board- of Steering Group-besluit vervangt deze goedkeuringen niet.

## 5. Escalatie

| Situatie | Eerste actie | Escalatie |
|---|---|---|
| Lokale dreiging voor veiligheid, kwaliteit of continuïteit | Plantmanager pauzeert test of uitrol; OT/Engineering onderzoekt | Operations/COO en CIO; bij ernstig securityrisico ook CISO |
| Securityrisico boven de vastgestelde risicobereidheid | CISO blokkeert de uitrol en documenteert het restrisico | Steering Group beoordeelt herstelopties; bij een besluit over risicobereidheid naar de Raad |
| Afwijking van architectuurstandaard | Geen productie-uitrol zolang de uitzondering niet is beoordeeld | Architecture & Security Board; security- of veiligheidsrisico volgt de aparte escalatielijn hierboven |
| Afwijking in baten, budget of fasecriteria | Business-eigenaar en Finance actualiseren de prognose en impact | Steering Group; financiering of opschaling buiten mandaat naar de Raad |
| Incident of risico met gevolgen voor meerdere fabrieken | Betrokken plantmanagers en OT/Engineering coördineren lokale beheersing | Direct naar COO/Operations, CIO en CISO; de Steering Group coördineert herstel en hervatting |

## 6. Werkroutine en informatievoorziening

**Voorgestelde cadans, te bevestigen door de groep:**

- De Steering Group komt maandelijks bijeen voor portfolio, baten, risico's, capaciteit en uitzonderingen.
- De ART organiseert de kwartaal-PI-planning met de fabrieken en vertaalt de goedgekeurde portfolio-prioriteiten naar werk. De PI-planning creëert geen tweede, concurrerend investerings- of risicobesluit.
- Fasepoorten worden alleen gehouden wanneer bewijs beschikbaar is; incidenten en acute stopbesluiten worden direct geëscaleerd.

Voor elk usecase registreert het team minimaal: business-eigenaar, plantcontact, batenhypothese en meetmethode, risico-eigenaren, architectuur- en securitybeoordeling, privacybeoordeling indien relevant, gatecriteria, test- en terugvalplan, besluiten en open uitzonderingen. Rapportages aan de Steering Group en Raad maken onderscheid tussen gemeten resultaten, casefeiten, openbare bronnen en aannames.

## 7. Aansluiting op de case en kaders

- **COBIT 2019:** ondersteunt eigenaarschap, risicobeheersing, fasebesluiten en verantwoording; de risicoanalyse met specifieke control-doelstellingen staat in `materials/group-drafts/risicoanalyse-it-ot-governance.md`.
- **IEC 62443:** ondersteunt OT-zones, conduits en beveiliging van de OT/IT-grens.
- **SAFe:** organiseert de uitvoering in een ART met productteams per usecase en platformteams voor gedeelde diensten; plantvertegenwoordiging is betrokken bij PI-planning.
- **Centrale boodschap:** groepsstandaarden voor het digitale fundament, lokale zeggenschap over OT, veiligheid en continuïteit, en gefaseerde opschaling alleen na aantoonbare waarde en technische fit.

## Bronnen in de repository

- `CASE.md` — casevraag, kernspanning en eisen R2, R3, R5, R7 en R9.
- `tools/pov-workpage/index.html` — architectuur (§7), governance en escalatie (§9), rollen en SAFe (§10), risico's en COBIT (§11), OT-impact (§13).
- `context/open-points.md` — voorzitterschap van de Steering Group, platformkeuze en MES-vraag.
- `deliverables/presentation/v2-board-presentation.pptx` — bestuursbesluiten, mandaten, architectuur, risicogrenzen en gefaseerde roadmap.
- `deliverables/business-case/v5-business-case-board.pdf` — investeringsfasen, aannames en validatie van baten.
- `materials/group-drafts/risicoanalyse-it-ot-governance.md` — risicogroepen, beheersmaatregelen en COBIT-koppelingen.
