# Wijzigingen voor deck v3: governance

**Status:** doorgevoerd in [`v3-board-presentation.pptx`](v3-board-presentation.pptx) op 3 december 2026, met [`build-v3.py`](build-v3.py). Voor A, B en C uit [Eerst beslissen](#eerst-beslissen) is het advies gevolgd; die punten blijven open voor de groep.
**Basis:** [`v2-board-presentation.pptx`](v2-board-presentation.pptx) (laatste boarddeck)
**Bron:** [`materials/group-drafts/governance-voorstel-uitrol.md`](../../materials/group-drafts/governance-voorstel-uitrol.md) (groepsconcept, 29 november 2026)

Dit document beschrijft welke wijzigingen nodig zijn om het boarddeck in lijn te brengen met het governancevoorstel. De deck blijft Engelstalig; de voorgestelde slideteksten staan daarom in het Engels. Alleen slides 2, 5, 6 en 9 veranderen. Slides 1, 3, 4, 7 en 8 blijven zoals ze zijn.

## Werkwijze

1. Neem eerst de groepsbesluiten onder [Eerst beslissen](#eerst-beslissen) door. Die bepalen een paar teksten.
2. Kopieer `v2-board-presentation.pptx` naar `v3-board-presentation.pptx` en wijzig alleen v3.
3. Houd de opmaak van v2 aan: tabel en kaders 12 pt, besluittekst 13 pt. Houd nieuwe teksten even lang als de huidige, zodat niets overloopt.
4. `build-v2.ps1` past niet meer bij v3 nadat je de .pptx met de hand wijzigt. Gebruik het script dan niet meer voor v3.
5. Werk na afloop de tabellen in [`README.md`](README.md) (deliverables) en de hoofd-[`README.md`](../../README.md) bij: v3 wordt de laatste versie.

## Overzicht

| Slide | Wat verandert | Waarom (voorstel §) |
|---|---|---|
| 2 · Decisions | Besluit 2 en 4 scherper | Steering Group adviseert, Raad besluit (§1, §3); write-back (§4) |
| 5 · Governance | Titel, mandaten, één rol erbij, vijf escalatielijnen | Scheiding advies/besluit (§2, §3), veto's (§4), escalatie (§5) |
| 6 · Architecture | MES-tekst minder stellig | MES nog niet definitief (§4, architectuur) |
| 9 · Roadmap | Programmastructuur: wie adviseert, wie besluit, cadans | Fasepoorten (§3), werkroutine (§6) |

---

## Slide 2 · Decisions requested

### Besluit 2 · Ownership

| | Tekst |
|---|---|
| Nu | Install a Digital Operations Steering Group with the mandates and escalation lines proposed, including a local go/no-go for production impact. |
| Nieuw | Install a Digital Operations Steering Group that advises; the Board releases funding per phase. Plant managers keep a go/no-go that no central decision overrides. |

Reden: het voorstel scheidt advies (Steering Group) van besluit (Raad), en een lokale stop kan centraal niet worden opgeheven (§1).

### Besluit 4 · Risk limits

| | Tekst |
|---|---|
| Nu | Confirm that safety and continuity lead: AI advises, people decide. Writing back to machine control needs separate approval. |
| Nieuw | Confirm that safety and continuity lead: AI advises, people decide. Writing back to machine control needs separate safety, change and security approval. |

Reden: het voorstel noemt drie aparte goedkeuringen: OT/Engineering, CISO en het go/no-go van de plantmanager (§4, write-back).

### Besluit 3 · Investment

De slidetekst blijft gelijk. Voeg aan de **speaker notes** toe:

> The recurring funding gates carry out decision 3. They are not extra board decisions on top of the five.

---

## Slide 5 · Governance

### Titel

| | Tekst |
|---|---|
| Nu | A Steering Group decides; plants keep a veto on safety |
| Nieuw | The Steering Group advises, the Board funds; plants keep a veto on safety |

De huidige titel zegt dat de Steering Group besluit. Dat botst met het voorstel.

### Tabel met rollen

Eén rij erbij (Architecture & Security Board, direct onder de Steering Group). De overige rijen krijgen scherpere mandaten.

| Rol | Nu | Nieuw |
|---|---|---|
| Board | Sets goals, risk appetite and investment frame; decides on group-wide scaling | Sets goals, risk appetite and investment frame; releases funding per phase and decides on group-wide scaling |
| Digital Operations Steering Group (chair: COO) | Prioritises use cases, tracks value, risk and capacity; prepares gate decisions | Prioritises use cases, tracks value, risk and capacity; advises the Board at each gate. Cannot override a plant stop or a security block |
| **Architecture & Security Board** (nieuw) | – | Owns group standards for platform, integration, OT segmentation and remote access; rules on time-bound exceptions |
| Business owner (was: Operations / business owner) | Owns the use case, the process change and the outcome | Accountable for the outcome, process change, adoption and realised benefits |
| CFO / Finance | Validates business case, benefit measurement and budget deviations | Validates business case, measurement method and realised benefits before each gate |
| CIO / Group IT | Owns architecture, platform, integration standards and IT roadmap | Ongewijzigd |
| OT / Engineering | Machine integration, OT safety, test and change procedures | Machine integration, OT safety, test and change sign-off; can pause a test |
| Plant manager | Local go/no-go for production impact, maintenance windows and acceptance | Own go/no-go before every test or roll-out with production impact; can pause at once |
| CISO | Sets security and privacy requirements; can block a roll-out | Sets security and privacy requirements; blocks a roll-out above the risk appetite |

De rolnaam van de Steering Group hangt af van besluit B in [Eerst beslissen](#eerst-beslissen). Het voorstel noemt de COO nog een voorstel, geen besluit; gebruik dan `(proposed chair: COO)`.

De tabel krijgt 10 rijen in plaats van 9. Controleer na het invullen dat de tabel niet over het label *Escalation* heen loopt. Zo niet, verlaag de tabel- en kadertekst naar 11 pt.

### Escalatie

Vijf kaders in plaats van vier. Maak de kaders smaller (ongeveer 5,8 cm breed in plaats van 7,2 cm, met dezelfde tussenruimte) zodat ze op één rij passen.

| Situatie | Nu | Nieuw |
|---|---|---|
| Plant risk | → Plant manager pauses | → Plant manager pauses; OT investigates |
| Exception to a standard | → Architecture / Security Board | → No roll-out until the Architecture & Security Board rules |
| **Security risk above appetite** (nieuw) | – | → CISO blocks; Steering Group, then Board |
| Budget deviation | → Steering Group, then Board | → Steering Group; outside mandate to the Board |
| Multi-plant incident | → CIO, COO and CISO directly | → COO, CIO and CISO; Steering Group coordinates recovery |

### Speaker notes

Vervang de huidige notes door:

> Governance between Operations, Business, Finance, IT and OT. Roles are separated on purpose: the Steering Group assesses and advises, the Board releases funding per phase, and the plant manager decides on local operational release. No central decision overrides a local stop for safety or continuity. A security exception needs the CISO to confirm that residual risk stays within the risk appetite before the Architecture & Security Board can approve it; whoever asks for the exception does not approve it. Decisions, risk owners and exceptions go into one central register. The Steering Group meets monthly. We propose the COO as chair, because the value is created in the plants, with the CIO as vice-chair. COBIT 2019 is the accountability frame behind these roles.

---

## Slide 6 · Future state architecture

### Laag L3 · Plant: MES and edge

| | Tekst |
|---|---|
| Nu | Local MES instance from a central template. Edge gateways collect and buffer data and run validated models. |
| Nieuw | MES runs locally or local-redundant; a central template is an option, not a final design. Edge gateways buffer data and run validated models. |

Reden: het voorstel legt een centraal MES niet vast. De keuze moet borgen dat productie doorgaat bij verbindingsuitval; lokale instanties blijven onder lokaal OT-beheer (§4, architectuur en leveranciers). Open punt 2 in [`context/open-points.md`](../../context/open-points.md) is nog niet besloten.

### Ontwerpprincipe 4

| | Tekst |
|---|---|
| Nu | 4  Advice flows back through Maximo and MES; write-back to control only after separate approval. |
| Nieuw | 4  Advice flows back through Maximo and MES; write-back to control only after safety, change and security approval. |

### Speaker notes

Vervang de tweede zin door:

> The group concept placed a central MES in Amsterdam. MES runs production execution and must keep working when the network fails, so it runs locally or local-redundant. A central template can carry group standards; local instances and plant integrations stay under local OT management. The final MES design follows the requirements and supplier review.

---

## Slide 9 · Program structure & roadmap

De vier fasen en hun gates blijven staan. Alleen het kader **Program structure** onderaan verandert.

| | Tekst |
|---|---|
| Nu | Digital Operations Steering Group (chair COO) → one SAFe Agile Release Train 'Digital Operations' → product teams per use case + platform teams. Quarterly PI planning with the plants. Each gate is a board-level checkpoint on value, technical fit and safety. |
| Nieuw | At each gate the Steering Group advises, the Board releases the next funding phase and the plant manager gives a local go/no-go per plant. One SAFe Agile Release Train 'Digital Operations' with product and platform teams. Monthly Steering Group, quarterly PI planning with the plants. |

### Speaker notes

Voeg toe:

> Within each phase every use case passes four gates: selection, design and investment, plant-ready and test, value proof and scaling. No gate leads automatically to a roll-out across all plants. If the criteria are not met, the use case is adjusted, limited, postponed or stopped. PI planning turns priorities into work; it does not take investment or risk decisions.

---

## Eerst beslissen

Deze punten bepalen een deel van de teksten hierboven. Het voorstel laat ze open of ze botsen met andere stukken.

| | Vraag | Waarom het ertoe doet | Advies |
|---|---|---|---|
| A | Uit wie bestaat de Raad van Bestuur? | Het voorstel noemt CEO, CFO, COO en CIO. De case en business case v5 noemen alleen CEO en CFO; een COO komt in de case niet voor. Zit de CIO in de Raad, dan besluit hij mee over zijn eigen voorstel. Dat botst met de regel dat de indiener niet mee beslist. | Op de slide alleen "Board" noemen, zonder samenstelling, tot de groep besluit. |
| B | Wie zit de Steering Group voor? | Open punt 10. v2 toont "chair: COO" al als besluit. | "(proposed chair: COO)" tot de groep besluit. |
| C | Centraal MES-template of niet? | Open punt 2. | Tekst zoals op slide 6 hierboven: optie, geen definitief ontwerp. |
| D | Welk fasemodel geldt? | Deck v2 heeft vier fasen (Q1 2027 tot na 2028). Business case v5 heeft drie golven (€ 20 / 12 / 5 mln, 2027–2029). Het voorstel heeft vier poorten per usecase (G0–G3). | Buiten de scope van deze governancewijziging, maar wel vóór 16 december gelijktrekken. Anders vraagt de jury welk model geldt. |

## Wat het voorstel niet raakt

- **Slide 7 (organisatie en talent)** blijft gelijk. Het voorstel gaat over R2, R3 en R5; talent (R6) en de digital champion staan er niet in.
- **Slide 8 (risico's en COBIT)** blijft gelijk. De COBIT-koppeling staat in [`risicoanalyse-it-ot-governance.md`](../../materials/group-drafts/risicoanalyse-it-ot-governance.md).
- **Maximaal vijf besluiten (R10)** blijft overeind: de fasepoorten voeren besluit 3 uit en zijn geen extra bestuursbesluiten.
- **Budgettolerantie:** het voorstel en de deck noemen geen grens waarboven een budgetafwijking naar de Raad gaat. Dit kan in de speaker notes zodra de groep een grens kiest.
