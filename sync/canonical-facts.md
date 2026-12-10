# Canonical facts (round 2)

The single list of agreed values. Every deliverable takes its values from here. Round 2 (4 December 2026); the round-1 list is in `sync/round-1/canonical-facts.md`.

**Labels (C9):**
- **case fact**: stated in the case text (`materials/case/case-description-group-3.jpg`).
- **group input**: provided by the group in the repo (concept, drafts, roadmap, governance proposal, own estimates). Facts about the as-is are *working hypotheses* to be confirmed by the OT baseline.
- **assumption**: with its basis, either a cited source (code in `context/sources.md`) or "own estimate" with reasoning.

Model figures come from `deliverables/business-case/model_v7.py` → `sync/model-v7.json` (BC V7).

## 1. Case and people

| Fact | Value | Label |
|---|---|---|
| Company | Buderus (fictional), multinational in the energy sector, several production and assembly sites | case fact |
| Demand and pressure | Demand grew through the energy transition; pressure on production efficiency, quality and operating costs | case fact |
| Landscape | Mix of legacy applications, industrial systems, sensors and local OT solutions | case fact |
| Pilot | One site, successful, sensor data to monitor installations and products online; potential for predictive maintenance, higher availability, better quality; **no figures in the case** | case fact |
| Constraints | OT business-critical; not all equipment easy to integrate; reluctance towards changes that could affect production continuity | case fact |
| Skills | "Een duidelijke achterstand in data-, analytics-, AI- en OT/IT-integratieskills" | **case fact** (round-1 reviewers wrongly called this invented) |
| Budget | Supervisory board (RvC) approved investment budget for IoT, AI/ML, data platforms and training; amount not given | case fact |
| People | CEO Bert Smit; CFO Hubert Zwiers (interested, critical on investment, payback, risk); CIO Louw Fokker (author) | case fact |
| Board meeting | 16 december 2026 (directieoverleg) | case fact |
| Working model | SAFe | case fact |
| Plants / lines | 10 plants, 120 lines, of which 102 standard and 18 legacy | group input (concept v1), working hypothesis |
| Legacy details | 18 legacy lines on Windows XP/7, S7-300 on Profibus; flat plant networks; OEM tunnels (TeamViewer/VPN); Maximo per plant; pilot on Hydra MES | group input (architecture deck v1), working hypothesis for the OT baseline |
| Revenue all plants | € 2,0 mld | assumption, own estimate, plausibility check bron V1/V2 |

## 2. Roadmap (step 1, round 2)

| Fact | Value | Label |
|---|---|---|
| Title | Buderus ICT-roadmap 2027–2029 | group input |
| Outcomes | hogere OEE • minder stilstand • betere kwaliteit • lagere kosten | group input |
| Phases | **2027 Bouwen en valideren** (round 3, group slide of 8 Dec 2026; was Fundament & bewijzen, before that Bewijzen & leren; OI-R2-01 closed) · 2028 Opschalen & standaardiseren · 2029 Optimaliseren & uitbreiden | group input + C1 |
| 2027 security baseline (all 10 plants, tranche 1) | Passive OT monitoring; cell isolation of the 18 XP lines; IDMZ in all 10 plants; central redundant jump host with an access firewall per plant from Q2, tested with suppliers, then tunnels closed (Q2–Q3); offline backups with tested restore; NIS2 measures | C1, C7, C12, C15, C17 |
| Batch 1 | Pilot plant + 2 plants, 30 standard lines; PdM + live OEE; **live Q3 2027** | group input + C1 |
| Volgende batches | 7 plants, 72 standard lines; **live Q2–Q4 2028** | group input + C1 |
| Legacy-batch | 18 legacy lines, **isolated 2027, migrated Q2–Q4 2029** | group input + C1, C16 |
| Gates | Poort 1 december 2027 (tranche 2), poort 2 december 2028 (tranche 3); criteria waarde • risico • gereedheid | group input + C5 |
| Gate outcomes | Opschalen • Doorgaan • Aanpassen • Stoppen | group input + C5 |
| SAFe cycle | Prioriteren → PI-plan → Bouwen → Valideren → Meten → Leren → Aanpassen | group input |
| Use-case sequence | 2027 voorspellend onderhoud + live OEE · 2028 AI-kwaliteitscontrole · 2029 AI-energieoptimalisatie | group input |
| Runway rule | Runway for batch N+1 delivered while batch N rolls out; batch-2 IDMZs in H2 2027 from tranche 1; Maximo link 2027 | C12, C13 |
| Remote-access order | Central jump host live (Q1) → access firewall per plant (Q1–Q2) → tested with each supplier → tunnels closed per plant (Q2–Q3; off by default until then) → break-glass with two people | C17 |

## 3. Governance and risk (step 2, round 2)

| Fact | Value | Label |
|---|---|---|
| Bodies | Raad van Bestuur · Digital Operations Steering Group · Architecture & Security Board · ART "Digital Operations" | group input |
| Steering Group members | Operations, **Sales**, Finance, CIO/Group IT, OT/Engineering, CISO/privacy, business owners, fabrieken | group input + C6 |
| Steering Group chair | Voorstel: COO, CIO vicevoorzitter; definitief bij instelling in januari | group input |
| Sales | Eigenaar van het extra volume (sellable share of the output lever, € 43,4 mln of € 57,8 mln); bevestigt vóór elke poort | C6 |
| Board's own role | Sets OT risk appetite; releases tranches; accountable for NIS2 measures (Art. 20); joins the tabletop | C15 |
| Plant manager | Own go/no-go; can pause at once; decides category-B AI per line at G2; time-limited risk acceptance (max. 6 months) for a deferred baseline step | group input + C8, C16 |
| CISO | Can block above appetite; owns incident process and NIS2 reporting | group input + C7, C15 |
| Incident reporting (NIS2) | Early warning 24 h, notification 72 h, final report one month | bron N3 |
| NIS2 scope | Likely an "important entity" (Annex II manufacturing, large enterprise); treated as a present duty: board accepts duties and precautionary registration in January 2027, legal check of the category in Q1 | assumption with reasoning, bron N1–N2 |
| Dutch NIS2 law | Cyberbeveiligingswet in force since 15 August 2026 | bron N4 |
| RTO / RPO | Critical lines 8 h / 24 h · standard 24 h / 7 days · legacy 48 h / last approved configuration | assumption, own estimate |
| Tabletop | Q3 2027, before poort 1, with plant management and the board | C7 |
| AI autonomy | Category A (advises, person decides) by default; category B only as a fixed PLC function with hard limits and fail-safe, released by the AI over one write conduit per line, for AI quality reject (from 2029) and switching climate, lighting and standby of non-production equipment (not compressed air); three binding approvals (safety, OT change, CISO), then the plant manager per line at G2 | C8 |
| Risks | 15 rows (02 §2.6), priority P1–P7 as in round 1 | group input + C7, C15, C17 |
| COBIT 2019 objectives used | EDM01, EDM02, EDM03, APO05, APO07, APO10, APO12, APO13, APO14, BAI02, BAI03, BAI05, BAI06, BAI07, BAI10, BAI11, DSS01, DSS02, DSS04, DSS05, DSS06, MEA02, MEA03 — always with name and meaning (02 §2.11) | bron F1, C11 |
| RACI | Working document in `02-governance-risk.md` §2.5; **not in the paper** | C3 |

## 4. Architecture (step 3, round 2)

| Fact | Value | Label |
|---|---|---|
| Choice | Hybride en federatief: één groepsplatform (cloud), edge + lokale MES + IDMZ per fabriek, besturing lokaal | group input |
| Platform product | Open; keuze Q1 2027 | group input |
| OEE computed | At the edge and in the local MES per line; the platform aggregates | C4 |
| Maximo sequence | Detect (edge) → predict → advise in cockpit → **planner confirms** → work request/order in Maximo (L4) → planned and executed → findings back as labels | C13 |
| Pilot plant Maximo | None in the as-is (Hydra MES); interim manual work request (OI-R2-07) | group input |
| IT → OT chain | Sign → integrity check → off-line staging and test → OT change approval → edge pulls from the IDMZ → rollback | C17 |
| Runway 2027 | Starter platform, data model + OEE definition, MLOps with signing, Maximo link; security baseline in 10 plants; IDMZ ×10 | C1, C12 |
| Runway 2028 | Building blocks, MES template and ERP↔MES↔Maximo per plant, vision edge, sub-metering, per-line segmentation | C12 |
| Runway 2029 | Optimise platform; read-only gateways Profibus → OPC UA; legacy migration | C12 |

## 5. Business case V7 (step 4)

| Fact | Value | Label |
|---|---|---|
| Investment | **€ 55,3 mln** | BC V7 |
| Tranches | **€ 21,1 mln** (batch 1 + securitybasis, besluit 16 dec 2026) · **€ 24,4 mln** (volgende batches, poort 1) · **€ 9,8 mln** (legacy, poort 2) | BC V7 |
| Run costs | € 5,1 / 7,9 / 8,9 mln (2027–2029); € 9,4 mln per jaar vanaf 2030 | BC V7 |
| Benefits at full roll-out | € 57,8 mln per jaar, vanaf 2030 (raised in round 2b at the group's request; first V7 draft € 37,9 mln) | BC V7 (assumptions) |
| Benefits 2027 / 2028 / 2029 | € 3,0 / 24,9 / 51,3 mln | BC V7 |
| Per use case at full roll-out | Voorspellend onderhoud € 27,8 · Live OEE € 19,6 · AI-kwaliteitscontrole € 8,0 · AI-energieoptimalisatie € 2,4 mln | BC V7 |
| Net cash flow 2027–2031 | −23,2 / −7,4 / +32,6 / +48,4 / +48,4 | BC V7 |
| Deepest cumulative position | € −30,6 mln (2028) | BC V7 |
| Payback | **2,9 jaar (eind 2029)**; first V7 draft with the earlier assumptions: 3,9 jaar (sensitivity "voorzichtig") | BC V7 |
| NPV (8%) | € −2,0 mln over 3 jaar; **€ 66,6 mln over 5 jaar**; € 125,4 mln over 7 jaar | BC V7 |
| EBITDA effect | −2,1 / 17,0 / 42,4 / 48,4 / 48,4 | BC V7 |
| Sensitivities (payback / NPV5) | voorzichtig (OEE +3 pt, 50% verkoopbaar) 3,9 jr / 14,7 · 25% verkoopbaar 4,5 jr / 0,6 · 0% verkoopbaar > 8 jr / −46,5 · OEE +3 i.p.v. +5 pt 3,7 jr / 21,3 · 1 jaar later 4,1 jr / 22,8 · kosten +25% 3,4 jr / 46,6 | BC V7 |
| Downside | 25% verkoopbaar, 1 jaar later, kosten +15%: 6,4 jaar, NPV5 € −33,8 mln | BC V7 |
| Stop after poort 1 | € 23,2 mln blootstelling (neerwaarts € 30,1 mln); batch 1 levert ≈ € 12,1 mln per jaar; € 7,6 mln securitybasis blijft | BC V7 |
| Segmentation (bottom-up) | € 8,7 mln: IDMZ € 0,25 mln × 10, € 0,045 mln × 102 lines, edge € 0,10 mln × 10, jump host € 0,6 mln; XP isolation € 0,05 mln × 18 = € 0,9 mln | BC V7, C14 (assumption, own estimate) |
| Incident illustration | 10 days standstill in one plant ≈ € 3,8 mln contribution | own estimate |
| OEE | **OEE = beschikbaarheid × prestatie × kwaliteit over de geplande productietijd; geplande stilstand valt buiten de noemer.** Baseline 65%, doel 70% in 2030 (+5 punten = +7,7% capaciteit, exact; raised from 68% in round 2b, above the typical 60–67% benchmark). The +5 points come from beschikbaarheid and prestatie; kwaliteit is valued only as scrap cost | C4; assumption (bron V8) |
| OEE targets per phase | 2027: nulmeting in 10 fabrieken, batch 1 ≥ +1 punt · 2028: batch 1 ≥ +2, volgende batches ≥ +1 · 2029: ≥ 68% op live lijnen · 2030: 70% op alle 120 lijnen | C4, C5 |
| Sellable share / margin | 60% (owner Sales; raised from 50% in round 2b) / 47% | assumption, own estimate / derived from bron V1 |

## 6. People (step 5)

| Fact | Value | Label |
|---|---|---|
| Champions | 1 digital champion per fabriek (0,5 fte) | group input |
| Central data and AI team | ≈ 15 fte | assumption, own estimate |
| Target group for training | ≈ 3.000 medewerkers productie, onderhoud, engineering | assumption (scale check bron S1) |
| People investment | € 6,0 mln (2,0 / 2,5 / 1,5) | BC V7 |

## 7. Glossary of agreed terms

| Use | Not |
|---|---|
| batch 1 / volgende batches / legacy-batch | golf 1–3, fase 1–4 |
| poort 1 / poort 2 (batch gates); G0–G3 (use-case gates) | gate (in Dutch text) |
| tranche | golf (for money) |
| securitybasis (2027) | nulmeting (that is the assessment only) |
| geïsoleerd (2027) vs gemigreerd (2029) for the XP lines | – |
| Raad van Bestuur / de Raad | directie (except where quoting the case) |
| IDMZ / OT-DMZ (same thing) | – |
| COBIT objective name with code in brackets | a bare code |
| werkhypothese (as-is facts not in the case) | "de case noemt…" |

## Status

| Step | Status |
|---|---|
| 1 Roadmap | round 2 done (C1, C12, C16, C17) |
| 2 Governance and risk | round 2 done (C5, C6, C7, C8, C11, C15, C16, C17) |
| 3 Architecture | round 2 done (C4, C7, C8, C9, C12, C13, C17) |
| 4 Business case V7 | done; bridge in `04b-buca-v6-v7-bridge.md` |
| 5 People and talent | round 2 done; no change to V7 |
