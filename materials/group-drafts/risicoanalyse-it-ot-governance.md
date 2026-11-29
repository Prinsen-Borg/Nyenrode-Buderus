# Risicoanalyse IT/OT-governance

**Status:** groepsconcept, 29 november 2026
**Scope:** belangrijkste risico's bij het opschalen van data-analyse, AI en IoT naar Buderus-fabrieken. Dit document werkt vooral case-eis R7 uit; het vervangt niet de volledige Point of View.

## Kernconclusie

De grootste samenhangende risico's zijn dat digitale opschaling de productie raakt, of dat de voordelen niet aantoonbaar zijn voordat Buderus over meerdere fabrieken uitrolt. De case noemt een succesvolle pilot, maar bevat geen meetbare pilotresultaten. De risico's hieronder zijn aandachtspunten voor de fictieve case, geen vastgestelde incidenten bij een echte onderneming.

## Risico's en beheersmaatregelen

| Prioriteit | Risico en mogelijk gevolg | Maatregelen en COBIT 2019 |
|---|---|---|
| **1** | **Productiecontinuïteit.** Uitval van netwerk, edge of platform, of een onveilige wijziging, kan productie verstoren. OT is bedrijfskritisch; bovendien zijn sommige installaties lastig te integreren. | Houd PLC/SCADA en veiligheidsfuncties lokaal autonoom. Buffer data aan de edge en test continuïteit, terugval en stopcriteria. De plantmanager krijgt lokaal go/no-go en kan een test of uitrol pauzeren. **EDM03, DSS01, DSS04.** |
| **2** | **Cyberrisico op de OT/IT-grens.** Onvoldoende netwerksegmentatie, onnodige datastromen of onbeheerde OEM-tunnels kunnen ongewenste toegang tot productienetwerken geven. | Richt een OT-DMZ per fabriek in, met zones en conduits, alleen noodzakelijke verbindingen, monitoring en periodieke review. Beheer remote access via één toegangspunt met persoonlijke accounts, tijdgebonden autorisatie en logging. **Segmentatie: APO13, DSS05, BAI10. Remote access: APO10, APO13, DSS05.** |
| **3** | **Onveilige integratie en wijzigingen.** Sensoren en gateways kunnen bestaande OT-systemen beïnvloeden. Patches of wijzigingen kunnen juist op oudere apparatuur tot storingen leiden; de workpage noemt Windows XP als voorbeeld van een systeem dat mogelijk niet patchbaar is. | Inventariseer apparatuur en verbindingen; doe vóór aansluiting een OT-beoordeling en veilige test. Gebruik changeprocedures, onderhoudsvensters en een getest terugvalplan. Isoleer systemen die niet veilig patchbaar zijn. **Integratie: BAI02, BAI03, BAI10. Patch- en changemanagement: BAI06, BAI10, DSS01.** |
| **4** | **Data-integriteit en AI-advies.** Onjuiste, ontbrekende of gemanipuleerde data kan leiden tot onbetrouwbare voorspellingen. Modellen kunnen bovendien verouderen of fout-positieven geven. Het succesvolle pilotverhaal bewijst op zichzelf niet dat AI-adviezen betrouwbaar zijn. | Leg herkomst en tijdstempels vast; voer datakwaliteitscontroles en modelmonitoring uit. Laat mensen adviezen beoordelen en zorg voor duidelijke gebruiksgrenzen en handmatige fallback. AI bestuurt geen veiligheidskritische functies. Terugschrijven naar besturing vereist aparte veiligheids- en changegoedkeuring. **Data-integriteit: APO14, BAI10, MEA02. AI-advies: EDM03, APO12, BAI03, DSS06.** |
| **5** | **Leveranciersafhankelijkheid.** De nog open keuze voor platform en leveranciers kan Buderus afhankelijk maken van één partij voor support, beveiligingsupdates, data-export of toekomstige migratie. | Toets vóór de platformkeuze support, security, lifecycle, data-export en exitmogelijkheden. Behandel dit als onderdeel van de architectuur- en leveranciersbeslissing, niet pas als contractdetail. **APO10, APO12, APO05.** |

### Privacy als vrijgavevoorwaarde

Telemetrie of logs kunnen persoonsgegevens bevatten. Breng daarom vóór cloud-uitwisseling in kaart welke gegevens persoonsgegevens zijn en voer een privacytoets uit. Pas dataminimalisatie, rolgebaseerde toegang en bewaartermijnen toe; deel geen persoonsgegevens met het platform zonder die toets. **COBIT: APO14, APO13, MEA03.**

## Open beslispunten en voorwaarden voor opschaling

De workpage kiest als richting voor een **hybride architectuur**: lokale besturing en edge, met een centraal platform. De platformkeuze is nog open; ook het conflict tussen een centrale MES en lokale productiecontinuïteit staat nog als open punt geregistreerd. Behandel de hybride opzet dus als richting, niet als volledig afgerond ontwerp. De MES-keuze moet aantoonbaar borgen dat een fabriek bij verbindingsuitval kan doorwerken.

Valideer pilotbaten met controleerbare cijfers voordat je opschaalt. De case bevat die cijfers niet. Externe benchmarks, waaronder de in `context/sources.md` genoemde waarschuwing over fout-positieven, zijn indicatief en geen resultaten van Buderus' pilot. Maak opschaling afhankelijk van bewezen waarde én veilige, continue werking op een volgende plant.

## Bronnen in de repository

- `CASE.md` — situatie, OT-beperkingen en case-eisen R4, R7 en R9.
- `tools/pov-workpage/index.html` — architectuurrichting (§7), mandaten en escalatie (§9), risico's en COBIT-koppelingen (§11), proces- en OT-impact (§13).
- `context/open-points.md` — open platformkeuze en spanning rond centrale MES.
- `context/frameworks.md` — gebruik van COBIT 2019, IEC 62443 en ISO/IEC 27001.
- `context/sources.md` — bronnen voor externe benchmarks; benchmarks zijn geen Buderus-pilotcijfers.
