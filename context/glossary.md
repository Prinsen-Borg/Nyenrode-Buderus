# Begrippenlijst

Begrippen uit de risico-slide en de toelichting daarbij (2 december 2026). In het Nederlands, omdat de slides en de business case v5 Nederlands zijn. Voeg nieuwe begrippen toe in de juiste groep.

## Fabriek en techniek (OT)

| Begrip | Betekenis |
|---|---|
| **OT** (Operational Technology) | De techniek die de fabriek zelf laat draaien: machines, besturingen, sensoren. Tegenhanger van IT. Bij OT gaan continuïteit en veiligheid vóór alles. |
| **IT** (Information Technology) | De kantoor- en bedrijfssystemen: ERP, data, netwerk, cloud. |
| **OT/IT-grens** | De overgang tussen het fabrieksnetwerk en het kantoornetwerk. Hier ontstaan de meeste risico's zodra fabrieksdata naar de cloud gaat. |
| **PLC** (Programmable Logic Controller) | De industriële computer die een machine direct aanstuurt (motor aan, klep open). |
| **SCADA** (Supervisory Control and Data Acquisition) | Software waarmee operators een hele lijn bewaken en bedienen: schermen, alarmen, meetwaarden. Zit boven de PLC's. |
| **WinCC** | SCADA- en bedieningssoftware van Siemens. In de case draait een oude versie (v6.0) op Windows XP. |
| **Windows XP** | Windows-versie uit 2001 zonder beveiligingsupdates meer. Niet meer veilig te houden, alleen af te schermen. |
| **S7-300 / S7-1500** | PLC-families van Siemens: S7-300 is de oude generatie (legacy), S7-1500 de moderne. |
| **Profibus** | Oud industrieel communicatieprotocol tussen machines en PLC's; lastig te koppelen aan moderne data- en cloudsystemen. |
| **Legacy-lijn** | Productielijn met verouderde apparatuur en systemen. In ons model 18 van de 120 lijnen: een **aanname van de groep** (15%, uit het concept van de business case en werkdeck-slide 4), niet uit de casetekst. Welke lijnen en in welke fabrieken is niet vastgelegd. |
| **Retrofit** | Bestaande apparatuur achteraf uitrusten met nieuwe techniek (sensoren, moderne aansluiting) zonder de machine te vervangen. |
| **Patch / patchen** | Software-update die fouten of beveiligingslekken dicht. In OT lastig, omdat een update een machine kan verstoren. |
| **Vlak netwerk** | Netwerk zonder interne scheidingen: wie binnen is, kan overal bij. Een aanval verspreidt zich makkelijk. |
| **Edge** (edge-gateway, bufferen) | Kleine computer in de fabriek die machinedata verzamelt, voorbewerkt en doorstuurt. Bufferen: data tijdelijk opslaan als de verbinding wegvalt, zodat niets verloren gaat en de fabriek doordraait. |

## Beveiliging

| Begrip | Betekenis |
|---|---|
| **OT-DMZ** (demilitarized zone) | Tussenzone tussen fabrieksnetwerk en kantoornetwerk. Data gaat alleen via deze gecontroleerde zone over; er is nooit een directe verbinding tussen kantoor of cloud en de machines. |
| **Zones en conduits** | Principe uit IEC 62443: het netwerk opdelen in **zones** met hetzelfde beveiligingsniveau en verkeer alleen via **conduits** laten lopen, vaste bewaakte doorgangen. Vergelijk de compartimenten van een schip. |
| **IEC 62443** | Internationale normenreeks voor de beveiliging van industriële systemen (OT); het technische handboek voor OT-security. |
| **OEM** (Original Equipment Manufacturer) | De leverancier die de machine heeft gebouwd. |
| **OEM-tunnel** | Rechtstreekse verbinding op afstand die een machineleverancier zelf heeft aangelegd voor onderhoud, vaak buiten het zicht van IT. Handig, maar een open achterdeur. |
| **TeamViewer** | Software om op afstand een computer over te nemen; in de case gebruikt als OEM-tunnel. |
| **VPN** (Virtual Private Network) | Versleutelde verbinding via internet naar een netwerk. Veilig als centraal beheerd, riskant als elke leverancier zijn eigen heeft. |
| **Remote access** | Toegang op afstand tot systemen. Maatregel: één beheerd toegangspunt met persoonlijke, tijdelijke accounts en logging. |
| **CISO** (Chief Information Security Officer) | Eindverantwoordelijke voor informatiebeveiliging; mag volgens het governancevoorstel een uitrol blokkeren. |
| **Privacytoets** | Check of data persoonsgegevens bevat (bijvoorbeeld wie een machine bediende) en welke waarborgen nodig zijn onder de AVG. |
| **Vrijgavevoorwaarde** | Iets wat geregeld móét zijn voordat een stap mag starten; wordt niet afgewogen zoals een risico. |

## Data en AI

| Begrip | Betekenis |
|---|---|
| **Platform** (data- en AI-platform) | De centrale omgeving, meestal in de cloud, waar data uit alle fabrieken samenkomt en AI-modellen draaien. |
| **Fout-positief** (vals-positief) | Melding die alarm slaat terwijl er niets aan de hand is. Te veel daarvan en operators negeren de meldingen. |
| **Datakwaliteit** | Of data juist, volledig en op tijd is. |
| **Modelmonitoring** | Bijhouden of een AI-model nog goed voorspelt; modellen verslechteren als omstandigheden veranderen (drift). |
| **Terugschrijven naar machines** (write-back) | AI die zelf een instelling in de besturing aanpast in plaats van te adviseren. Bij ons alleen met aparte goedkeuring. |
| **Open standaarden** | Publieke afspraken over communicatie die elke leverancier kan gebruiken; voorkomen lock-in. |
| **OPC UA** | Open standaard voor het uitwisselen van machinedata, merkonafhankelijk. |
| **MQTT** | Licht berichtenprotocol om sensordata efficiënt te versturen; veel gebruikt in IoT. |
| **Lock-in** (leveranciersafhankelijkheid) | Zo vastzitten aan één leverancier dat overstappen duur of onmogelijk is. |
| **Data-export / exit-eisen** | Afspraken dat je je data kunt meenemen en naar een andere leverancier kunt overstappen. |

## Programma en governance

| Begrip | Betekenis |
|---|---|
| **Golf / golven** | De drie uitrolfasen uit business case v5: 2027 pilot + 2 fabrieken, 2028 standaardlijnen, 2029 legacy. |
| **Poort G0–G3** | Beslismomenten uit het governancevoorstel; pas door als aan de criteria is voldaan. **G0** selectie usecase · **G1** ontwerp en investering (Finance valideert de business case) · **G2** plant gereed en test (technisch, security- en lokaal akkoord) · **G3** waardebewijs en opschaling. |
| **Go/no-go** (plantmanager) | Het recht van de plantmanager om een test of uitrol in zijn fabriek wel of niet te laten doorgaan, of direct te stoppen. |
| **Waardebewijs** | Gemeten aantonen dat een toepassing echt oplevert wat beloofd is. |
| **Verkoopbaar deel** | Deel van de extra productie dat ook echt verkocht kan worden; in v5 50%, bij 25% wordt de terugverdientijd 3,4 jaar. |
| **Terugverdientijd** | Hoe lang het duurt voordat de investering is terugverdiend; in v5 2,5 jaar. |
| **SAFe** (Scaled Agile Framework) | Methode om agile werken op te schalen naar veel teams; door de case voorgeschreven. |
| **ART** (Agile Release Train) | Binnen SAFe een vaste groep teams die samen aan één doel werkt; bij ons de ART "Digital Operations". |
| **PI-planning** (Program Increment) | Gezamenlijke planningssessie, meestal per kwartaal, waarin alle teams van de ART het werk afstemmen; bij ons schuiven de fabrieken aan. |
| **Productteam** | Vast team dat één toepassing bouwt en beheert (bijvoorbeeld voorspellend onderhoud), met mensen uit operations, OT, data en IT. |
| **Digital champion** | Medewerker per fabriek die de digitale werkwijze trekt, collega's helpt en problemen terugmeldt. |
| **Adoptie** | Of mensen een nieuw systeem ook echt gaan gebruiken. |
| **As-is / to-be** | De huidige situatie / de gewenste situatie. |
| **PoV** (Point of View) | Ons standpunt met advies aan de Raad van Bestuur; de groepsopdracht. |
| **R7** | Eis 7 uit de case: risico's benoemen en maatregelen koppelen aan COBIT 2019 (zie `CASE.md`). |
| **Risicomatrix** | Raster van kans × impact waarin je risico's plaatst om prioriteit te bepalen. |
| **Kans / impact** | Hoe waarschijnlijk een risico is / hoe erg het is als het gebeurt. |

## COBIT 2019

**COBIT 2019** is het raamwerk van ISACA voor het besturen en beheersen van IT: wie beslist, wie is eigenaar en hoe meet je. Het heeft 40 doelstellingen in vijf domeinen; de letters geven het domein aan.

| Prefix | Domein | Waar het over gaat |
|---|---|---|
| **EDM** | Evaluate, Direct and Monitor | Bestuur: kaders stellen en toezicht houden |
| **APO** | Align, Plan and Organise | Plannen en organiseren |
| **BAI** | Build, Acquire and Implement | Bouwen, inkopen en invoeren |
| **DSS** | Deliver, Service and Support | Dagelijkse uitvoering en beheer |
| **MEA** | Monitor, Evaluate and Assess | Toetsen en verantwoorden |

Doelstellingen op de risico-slide (v2):

| Code | Officiële naam | In gewone woorden | Risico op de slide |
|---|---|---|---|
| **EDM02** | Ensured Benefits Delivery | Zorgen dat investeringen hun beloofde waarde opleveren | 3 |
| **APO05** | Managed Portfolio | De juiste projecten kiezen en prioriteren | 3 |
| **APO07** | Managed Human Resources | Zorgen voor de juiste mensen en skills | 5 |
| **APO10** | Managed Vendors | Leveranciers kiezen, contracteren en sturen | 7 |
| **APO12** | Managed Risk | Risico's structureel in kaart brengen en beheersen | 7 |
| **APO13** | Managed Security | Beveiligingsbeleid en -systeem opzetten | 1 |
| **APO14** | Managed Data | Data als bezit beheren: kwaliteit, eigenaarschap, privacy | 6, privacy |
| **BAI02** | Managed Requirements Definition | Eisen goed vastleggen vóór je bouwt of koppelt | 4 |
| **BAI05** | Managed Organizational Change | Verandering in de organisatie begeleiden (adoptie) | 5 |
| **BAI06** | Managed IT Changes | Wijzigingen gecontroleerd en getest doorvoeren | 4 |
| **DSS01** | Managed Operations | De dagelijkse operatie stabiel laten draaien | 2 |
| **DSS04** | Managed Continuity | Continuïteit bij uitval: uitwijk en herstel | 2 |
| **DSS05** | Managed Security Services | Beveiliging in de praktijk: toegang, netwerk, monitoring | 1 |
| **DSS06** | Managed Business Process Controls | Controles in bedrijfsprocessen, zoals een mens die AI-advies checkt | 6 |

**COBIT én IEC 62443?** COBIT zegt *wie* beslist en verantwoordt (governance); IEC 62443 zegt *hoe* je OT technisch beveiligt.
