# Canonical facts

The single list of agreed values. Every deliverable takes its values from here. Label: **case** (case text), **roadmap** (leading roadmap), **gov** (governance proposal / risk analysis), **BC v6** (business case V6, `deliverables/business-case/model_v6.py`), **bron** (public source in `context/sources.md`), **aanname** (group assumption). Status per step at the bottom.

## 1. Case and people

| Fact | Value | Label |
|---|---|---|
| Company | Buderus (fictional), multinational in the energy sector, several production and assembly sites | case |
| CEO | Bert Smit | case |
| CFO | Hubert Zwiers | case |
| CIO (author, presenter) | Louw Fokker | case |
| Supervisory board | Raad van Commissarissen (RvC); has approved investment budget for IoT, AI/ML, data platforms and training; amount not given | case |
| Board meeting | 16 december 2026 (directieoverleg) | case |
| Working model | SAFe | case |
| Pilot | One site; sensor data to monitor installations and products online; **no figures in the case** | case |
| Plants / lines | 10 plants, 120 lines, of which 102 standard and 18 legacy | aanname (group concept), used since BC v2 |
| Revenue all plants | € 2,0 mld | aanname, plausibility check bron V1/V2 |

## 2. Roadmap (step 1)

| Fact | Value | Label |
|---|---|---|
| Title | Buderus ICT-roadmap 2027–2029 | roadmap |
| Outcomes | hogere OEE • minder stilstand • betere kwaliteit • lagere kosten | roadmap |
| Phases | 2027 Bewijzen & leren · 2028 Opschalen & standaardiseren · 2029 Optimaliseren & uitbreiden | roadmap |
| Tracks | 01 Business & toepassingen · 02 Architectuur & data · 03 IT/OT & beveiliging · 04 Governance & SAFe · 05 Mensen & verandering | roadmap |
| Batch 1 (2027) | Pilotfabriek + 2 fabrieken; standaardlijnen; voorspellend onderhoud en live OEE | roadmap |
| Volgende batches (2028) | Standaardlijnen in de overige 7 fabrieken | roadmap + aanname (7) |
| Legacy-batch (2029) | 18 legacy-lijnen | roadmap |
| Gates | Poort 1 (eind 2027), poort 2 (eind 2028); criteria waarde • risico • gereedheid | roadmap |
| Gate outcomes | Doorgaan • Aanpassen • Opschalen • Stoppen | roadmap |
| SAFe cycle | Prioriteren → PI-plan → Bouwen → Valideren → Meten → Leren → Aanpassen | roadmap |
| Use-case sequence | 2027 voorspellend onderhoud + live OEE · 2028 AI-kwaliteitscontrole · 2029 AI-energieoptimalisatie | roadmap |

## 3. Governance and risk (step 2)

| Fact | Value | Label |
|---|---|---|
| Bodies | Raad van Bestuur · Digital Operations Steering Group · Architecture & Security Board · ART "Digital Operations" | gov |
| Steering Group members | Operations, Finance, CIO/Group IT, OT/Engineering, CISO/privacy, business owners, fabrieken | gov |
| Steering Group chair | Voorstel: COO, CIO vicevoorzitter (zoals boarddeck v3); definitief bij instelling in januari | gov + deck v3 (open point 10) |
| Steering Group role at a gate | Adviseert; de Raad besluit over de tranche | gov |
| Plant manager | Eigen go/no-go vóór elke test of livegang met productie-impact; kan direct pauzeren; geen centraal besluit heft dit op | gov |
| CISO | Kan een uitrol blokkeren boven de risicobereidheid | gov |
| Use-case gates | G0 selectie · G1 ontwerp en investering · G2 plant gereed en test · G3 waardebewijs en opschaling (binnen elke batch) | gov |
| Cadence | Steering Group maandelijks; PI-planning per kwartaal met de fabrieken; PI-planning neemt geen investerings- of risicobesluiten | gov + deck v3 |
| Exceptions | Architecture & Security Board beslist over tijdgebonden uitzonderingen, na bevestiging door de CISO dat het restrisico binnen de risicobereidheid blijft; aanvrager beslist niet mee | gov + deck v3 |
| Benefits ownership | Business owner eigenaar van uitkomst, adoptie en gerealiseerde baten; Finance valideert business case, meetmethode en baten vóór elke poort | gov + deck v3 |
| Register | Eén centraal register voor besluiten, risico-eigenaren en uitzonderingen | gov + deck v3 |
| Escalation | Risico in fabriek → plantmanager pauzeert, OT onderzoekt · afwijking standaard → geen uitrol tot A&SB beslist · security boven bereidheid → CISO blokkeert → SG → Raad · baten/budget → SG, buiten mandaat → Raad · incident meer fabrieken → COO, CIO, CISO; SG coördineert herstel | gov + deck v3 |
| Gate fail | Toepassing wordt aangepast, beperkt, uitgesteld of gestopt; geen automatische groepsbrede uitrol | gov + deck v3 |
| Write-back to control | Alleen met aparte safety- (OT/Engineering), change- en securitygoedkeuring (CISO) plus go/no-go plantmanager | gov |
| Risks | 7 prioritised (P1 cyber OT/IT-grens … P7 leveranciersafhankelijkheid) + privacy as release condition | gov (risk slide v2) |
| COBIT 2019 objectives used | EDM02, EDM03, APO05, APO07, APO10, APO12, APO13, APO14, BAI02, BAI03, BAI05, BAI06, BAI10, DSS01, DSS04, DSS05, DSS06, MEA02, MEA03 | gov + bron F1 |

## 4. Architecture (step 3)

| Fact | Value | Label |
|---|---|---|
| Choice | Hybride en federatief: één groepsplatform (cloud), edge + lokale MES + IDMZ per fabriek, besturing lokaal | sync 03 |
| Platform product | Open; keuze na eisen- en leveranciersreview in Q1 2027 (Architecture & Security Board) | gov / open point 11 |
| Protocols | OPC UA, MQTT | sync 03 |
| MES | Lokaal per fabriek; centraal MES-sjabloon (2028), product open | sync 03 |
| Capabilities | C1–C12; six shared by all four use cases (C2, C5, C6, C7, C8, C12) | architecture deck v1 |
| Runway 2027 | Startplatform, datamodel v1, MLOps, edge-stack; OT-nulmeting 10 fabrieken; IDMZ in 3 fabrieken; jump-host | sync 03 |
| Runway 2028 | Platformbouwstenen, MES-sjabloon en integratie ERP↔MES↔Maximo, vision-edge, submetering; IDMZ in alle 10 | sync 03 |
| Runway 2029 | Platform optimaliseren; legacy isoleren, read-only gateways Profibus → OPC UA | sync 03 |

## 5. Business case V6 (step 4)

| Fact | Value | Label |
|---|---|---|
| Investment | € 48 mln | BC v6 |
| Tranches | € 15 mln (batch 1, besluit 16 dec 2026) · € 23 mln (volgende batches, poort 1) · € 10 mln (legacy, poort 2) | BC v6 |
| Run costs | € 4,5 / 7,0 / 8,0 mln (2027–2029); € 8,5 mln per jaar vanaf 2030 | BC v6 |
| Benefits per year at full roll-out | € 37,9 mln, vanaf 2030 | BC v6 (aannames + bron) |
| Benefits 2027 / 2028 / 2029 | € 3,5 / 18,6 / 34,0 mln | BC v6 |
| Per use case at full roll-out | Voorspellend onderhoud € 16,9 · Live OEE € 10,6 · AI-kwaliteitscontrole € 8,0 · AI-energieoptimalisatie € 2,4 mln | BC v6 |
| Net cash flow 2027–2031 | −16,0 / −11,4 / +16,0 / +29,4 / +29,4 | BC v6 |
| Payback | 3,4 jaar (voorjaar 2030) | BC v6 |
| NPV (8%) | € −11,9 mln over 3 jaar; **€ 29,8 mln over 5 jaar** | BC v6 |
| EBITDA effect | −1,0 / 11,6 / 26,0 / 29,4 / 29,4 | BC v6 |
| Sensitivities (payback / NPV5) | 25% verkoopbaar 4,7 jr / −2,5 · OEE +2 pt 4,1 jr / 8,3 · 1 jaar later 4,5 jr / 1,8 · kosten +25% 4,0 jr / 12,2 | BC v6 |
| Downside | 25% verkoopbaar, 1 jaar later, kosten +15%: 6,8 jaar, NPV5 € −30,7 mln | BC v6 |
| Stop after gate 1 | € 16 mln uitgegeven (neerwaarts € 22 mln); batch 1 levert ≈ € 7,0 mln per jaar | BC v6 |
| OEE | 65% → 68% (+5% capaciteit) | aanname |
| Sellable share / margin | 50% / 47% | aanname / bron |

## 6. People (step 5)

| Fact | Value | Label |
|---|---|---|
| Champions | 1 digital champion per fabriek (0,5 fte) | sync 05 |
| Central data and AI team | ≈ 15 fte | aanname |
| Target group for training | ≈ 3.000 medewerkers productie, onderhoud, engineering | aanname |
| People investment | € 6,0 mln (2,0 / 2,5 / 1,5) | BC v6 |

## 7. Glossary of agreed terms

| Use | Not |
|---|---|
| batch 1 / volgende batches / legacy-batch | golf 1–3, fase 1–4 |
| poort 1 / poort 2 (batch gates); G0–G3 (use-case gates) | gate (in Dutch text) |
| tranche | golf (for money) |
| Raad van Bestuur / de Raad | directie (except where quoting the case) |
| IDMZ / OT-DMZ (same thing) | – |
| AI-energieoptimalisatie | AI-energiesturing (V5) |
| Voorspellend onderhoud | predictive maintenance (in Dutch text) |

## Status

| Step | Status |
|---|---|
| 1 Roadmap | done |
| 2 Governance and risk | done |
| 3 Architecture | done |
| 4 Business case V6 | done |
| 5 People and talent | done; no change to V6 |
