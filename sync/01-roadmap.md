# 01 · Leading roll-out roadmap (step 1), round 3

Round 2 (4 December 2026) changes the roadmap itself (C1): 2027 becomes the runway and security-baseline year. Everything below the roadmap in the order of authority is recalibrated to section R2. Section R1 further down is the round-1 transcription of the group's roadmap slide; it stays as the record of the source picture.

## R3. Program structure after change round 3 (10 December 2026, leading)

The group redesigned the roadmap slide on 8 December 2026 (Google Slides board deck, slide "Program Structure & Roadmap", in English). Round 3 takes it over, in Dutch, in `exports/src/common.py` (`ROADMAP_YEARS`, `ROADMAP_CELLS`, `roadmap_funding`, `GANTT`). Content, plants, lines, tranches and gates are unchanged from R2; what changes is the wording and the added quarterly rollout plan.

| Year | Phase name |
|---|---|
| 2027 | Bouwen en valideren (Build and validate); closes OI-R2-01 |
| 2028 | Opschalen en standaardiseren |
| 2029 | Optimaliseren en uitbreiden |

| # | Track | 2027 | 2028 | 2029 |
|---|---|---|---|---|
| 01 | Business & toepassingen | **Pilottoepassingen** · voorspellend onderhoud en live OEE in batch 1 vanaf Q3 | **Bewezen toepassingen opschalen** · AI-kwaliteitscontrole | **AI-energieoptimalisatie** · nieuwe toepassingen op basis van waarde |
| 02 | Architectuur & data | **Startplatform en voorbereiding batch 2** · OEE-definitie en Maximo-koppeling | **Standaard platformbouwstenen** · MES- en data-integratie | **Platform optimaliseren** · legacy-integratie |
| 03 | IT/OT & security | **Securitybasis in alle fabrieken** · OT-monitoring, XP-isolatie, IDMZ in alle fabrieken, incidentrespons en hersteltests | **Segmentatie per lijn** · veilige uitrol en NIS2-maatregelen | **Legacy-lijnen migreren** · continue monitoring |
| 04 | Governance & SAFe | **Steering Group en agile teams** · risicobereidheid en verantwoordelijkheid van de Raad onder NIS2 | **Sturen op de uitrol** · poorten: waarde, risico en gereedheid | **Portfoliobesluiten op basis van waarde** · continu verbeteren |
| 05 | Mensen & verandering | **Vaardighedenmeting en champions** · operators ontwerpen mee; tabletop-oefening | **Training en kennisdeling** · adoptie per batch | **Vaardigheden en werkwijzen** · nieuwe manier van werken verankeren |
| – | Uitrol en financiering | 10 fabrieken in het securityprogramma; batch 1: pilot + 2 fabrieken, 30 lijnen; tranche € 21,1 mln | Volgende batches: 7 fabrieken, 72 standaardlijnen; € 24,4 mln | Legacy-batch: 18 lijnen, geïsoleerd sinds 2027, nu migreren; € 9,8 mln |

Rollout plan per quarter (milestones: board decision 16 Dec 2026, poort 1 Dec 2027, poort 2 Dec 2028):

| Phase | 2027 | 2028 | 2029 |
|---|---|---|---|
| Securitybasis | Q1–Q2 start January, IDMZ in 3 plants; Q3–Q4 IDMZ in 7 more plants | – | – |
| Batch 1 | Q3 go-live | – | – |
| Volgende batches | – | Q1 buffer; Q2–Q4 rollout | – |
| Legacy-migratie | – | – | Q1 buffer; Q2–Q4 planned migration |

Check against R2: IDMZ batch 1 in H1 and the other seven in H2 2027 (R2.3), batch 1 live Q3 2027, next batches Q2–Q4 2028 and legacy Q2–Q4 2029 match the go-live effects in the model (25% / 37,5% / 37,5%). No model change.

## R2. Roadmap after change round 2 (superseded in wording by R3)

### R2.1 Phases

| Year | Round 1 | Round 2 (proposal) | Why |
|---|---|---|---|
| 2027 | Bewijzen & leren | **Fundament & bewijzen** | Most of 2027 now goes into the security baseline and the runway for batch 2; batch 1 still proves value, but from Q3. "Bewijzen & leren" no longer describes the year. Alternative wording: "Veilige basis & eerste bewijs". Open item OI-R2-01. |
| 2028 | Opschalen & standaardiseren | Opschalen & standaardiseren | unchanged |
| 2029 | Optimaliseren & uitbreiden | Optimaliseren & uitbreiden | unchanged |

### R2.2 Five tracks

| # | Track | 2027 · Fundament & bewijzen | 2028 · Opschalen & standaardiseren | 2029 · Optimaliseren & uitbreiden |
|---|---|---|---|---|
| 01 | Business & toepassingen | **Pilottoepassingen** · voorspellend onderhoud • live OEE in batch 1 vanaf Q3 | **Bewezen toepassingen opschalen** · AI-kwaliteitscontrole | **AI-energieoptimalisatie** · nieuwe waardegedreven toepassingen |
| 02 | Architectuur & data | **Startplatform en runway batch 2** · OEE-definitie • Maximo-koppeling | **Standaard platformbouwstenen** · MES- & data-integratie | **Platform optimaliseren** · legacy-integratie |
| 03 | IT/OT & beveiliging | **Securitybasis in alle fabrieken** · OT-monitoring • XP-lijnen geïsoleerd • IDMZ overal • getest herstel • NIS2-maatregelen | **Segmentatie per lijn** · veilige uitrol • NIS2-toetsing | **Legacy-lijnen migreren** · continue bewaking |
| 04 | Governance & SAFe | **Stuurgroep & agile teams** · risicobereidheid • NIS2-plichten Raad en registratie | **Sturen op de uitrol** · poorten op waarde, risico en gereedheid | **Waardegedreven portfolio** · continu verbeteren |
| 05 | Mensen & verandering | **Kennisinventarisatie & ambassadeurs** · operators ontwerpen mee • tabletop-oefening | **Training & kennisdeling** · adoptie per batch | **Vaardigheden borgen** · nieuwe werkwijze verankeren |

### R2.3 What 2027 delivers (C1, C7, C15, C16, C17)

In all 10 plants, budgeted in tranche 1:

| Deliverable | When | Note |
|---|---|---|
| OT baseline assessment (nulmeting) and asset inventory | Q1–Q2 | unchanged from round 1; feeds the OEE baseline and the hypotheses in C9 |
| **Passive OT monitoring**: asset discovery and network visibility through SPAN/TAP ports, alerts into the SOC; no active scanning or intervention in OT | Q1–Q3 | C1; also the evidence base for "no programme-caused OT incidents" |
| **Cell isolation of the 18 XP legacy lines**: an industrial cell firewall per line with an allow-list, in planned maintenance windows | Q2–Q3 | C1, C16; isolated now, migrated in the legacy batch (2029) |
| Secure remote access: central redundant jump-host pair in the group DMZ, MFA, personal time-bound accounts, session recording; access firewall per plant (batch 2: firewall pair of the later IDMZ, placed early); tested with every OEM | Q1–Q2 | C17; tunnels close only after this (see R2.6) |
| **IDMZ in all 10 plants** (3 batch-1 plants + 7 batch-2 plants pre-built) | Q2–Q4 | C12, C16; the IDMZs of batch 2 are runway paid from tranche 1 |
| **OT incident response and recovery**: offline PLC/HMI/SCADA configuration backups with tested restore, RTO/RPO per line class, incident process with roles and escalation, tabletop with plant management and the board | Q1–Q3; tabletop in Q3, before poort 1 | C7 |
| NIS2 (present duty: the Cbw applies since 15 Aug 2026): board accepts its duties and Buderus registers as a precaution (January); reporting process 24 h / 72 h / one month live from January; legal check of the category in Q1; Art. 21 measures in the baseline; board training | Q1–Q2 | C15, round 2c |
| Group OEE definition and baseline in all 10 plants | Q1–Q3 | C4 |
| Starter platform, data model v1, MLOps with signing, staging and test rig | Q1–Q3 | C17 control chain for anything that goes from IT into OT |
| Minimal Maximo link (platform → Maximo work request, status back) for the batch-1 plants | Q2–Q3 | C13 |

### R2.4 Roll-out and gates

| Batch | Scope | Go-live | Year effect in the model | Round 1 |
|---|---|---|---|---|
| Batch 1 | Pilot plant + 2 plants, 30 standard lines; voorspellend onderhoud and live OEE | **Q3 2027** (pilot plant first, the other two before the end of Q3) | 25% in 2027 | mid-2027, 50% |
| ◆ Poort 1 | waarde • risico • gereedheid (criteria in `02-governance-risk.md` §2.7) | **December 2027** | releases tranche 2 | end 2027 |
| Volgende batches | 7 plants, 72 standard lines, on IDMZs already in place; AI quality control starts | Q2–Q4 2028 | 37,5% in 2028 | 2028, 50% |
| ◆ Poort 2 | waarde • risico • gereedheid | **December 2028** | releases tranche 3 | end 2028 |
| Legacy-batch | 18 legacy lines, isolated since 2027: migration and read-only coupling via gateways | Q2–Q4 2029 | 37,5% in 2029 | 2029, 50% |

**Batch 1 explicitly.** Scope stays pilot + 2 plants and 30 lines. Go-live moves from mid-2027 to Q3 2027, because Q1–Q2 go into the baseline, the platform choice (Q1) and the starter platform. This also answers the round-1 finding that four months from vendor choice to production was unrealistic. Use-case benefits shift later: with unchanged assumptions 2027 benefits fall from € 3,5 to € 1,8 mln and 2028 from € 18,6 to € 15,4 mln. With the benefit assumptions raised in round 2b (OEE +5 points, 60% sellable) the model gives € 3,0 / 24,9 mln; the full run-rate (€ 57,8 mln per year) is reached in 2030.

**Poort 1 evidence.** With go-live in Q3, poort 1 rests on three to five months of batch-1 data. The gate therefore uses leading indicators (alert precision, work-order uptake, OEE baseline in all plants) plus the security baseline as exit criteria, not realised annual benefits. Alternative: move poort 1 to Q1 2028 (OI-16 stays open with this choice).

### R2.5 Runway one batch ahead (C12)

| Enabler | For batch | Delivered | While |
|---|---|---|---|
| Starter platform, data model, OEE definition, MLOps, IDMZ ×3, Maximo link | Batch 1 (Q3 2027) | H1 2027 | baseline year, before batch 1 |
| IDMZ ×7, MES template design, segmentation design for 72 lines, Maximo link for the 7 plants | Volgende batches (Q2 2028) | H2 2027 – Q1 2028 | batch 1 is rolled out |
| Legacy gateway design, migration plan, legacy zone design | Legacy-batch (Q2 2029) | H2 2028 | batch 2 is rolled out |
| Energy sub-metering | AI energy optimisation (mid-2029) | 2028 | batch 2 is rolled out |

No batch starts on an enabler built in the same period. Per-line segmentation is done line by line just before that line connects; the plant-level enabler (IDMZ, standard, monitoring) is in place a batch earlier.

### R2.6 Sequence for remote access (C17; round 2c: works before the IDMZs of batch 2 exist)

The jump host does not wait for the plant IDMZs. It stands **centrally**: a redundant jump-host pair in the group DMZ of the data centre (budgeted once, € 0,6 mln in segmentation). A plant is reached from there through an **access firewall** at the plant's IT/OT boundary. For the 7 batch-2 plants this is the firewall pair of their later IDMZ, placed early in Q1–Q2 (same budget; the rest of the IDMZ follows in H2). So every plant can use the jump host from Q2 2027.

1. Q1 2027: inventory all OEM tunnels during the OT baseline; review supplier contracts.
2. Q1: central jump-host pair live (MFA, personal time-bound accounts, session recording). Q1–Q2: access firewall in each of the 10 plants (batch 1: part of its IDMZ; batch 2: the early firewall pair).
3. Q2: test with every supplier per plant (at least one real support session per OEM); contracts amended.
4. Then close the tunnels of that supplier in that plant, in Q2–Q3 2027 in all 10 plants. Until a tunnel is closed it is **off by default**: the plant's OT engineer switches it on per session, logged, under a signed risk acceptance (plant manager + CISO, max. 6 months). Remote access to the isolated XP cells stays off.
5. Break-glass for urgent support: a sealed account on the jump host, released by two people (plant OT on-call engineer and the CISO on duty) within 30 minutes; every use is logged, reviewed within 24 h, and the password is changed afterwards. If the jump host is down: a supervised temporary connection set up and removed by the OT engineer, logged, CISO informed the same day.

### R2.7 First hundred days (replaces round 1)

January: Steering Group installed (with Sales); the board sets the OT risk appetite, accepts its NIS2 duties and Buderus registers as a precaution; OT baseline and passive monitoring start in all plants; central jump host live. February: platform choice; OEE definition agreed; pilot baseline made checkable; champions appointed; legal check of the NIS2 category. March: first PI planning; access firewalls in place; supplier tests on the jump host; privacy check; XP isolation plan per plant signed by the plant managers. **No OEM tunnel is closed in the first hundred days unless the jump host is tested for that supplier.**

### R2.8 Round-1 wording fixes still apply

The five cell fixes and the subtitle from round 1 (OI-01, OI-02) remain. New subtitle: **"Van één pilot naar 120 gekoppelde lijnen: eerst een veilige basis in alle fabrieken, dan drie batches achter poorten; OEE van 65% naar 70% en € 57,8 mln baten per jaar vanaf 2030."** (figures after round 2b)

---

## R1. Round-1 transcription of the roadmap slide (source record)

Source: `sync/inputs/roadmap-2027-2029.webp` (the group's roadmap slide). This roadmap is **leading**: every later step, the business case included, is calibrated to it. Labels are kept in Dutch, as on the slide; English in brackets where useful.

## Transcription

**Title:** Buderus ICT-roadmap 2027–2029
**Business outcomes (top right):** BEDRIJFSRESULTATEN: hogere OEE • minder stilstand • betere kwaliteit • lagere kosten

**Phases**

| Year | Phase |
|---|---|
| 2027 | BEWIJZEN & LEREN (prove and learn) |
| 2028 | OPSCHALEN & STANDAARDISEREN (scale and standardise) |
| 2029 | OPTIMALISEREN & UITBREIDEN (optimise and extend) |

**Five tracks**

| # | Track | 2027 | 2028 | 2029 |
|---|---|---|---|---|
| 01 | Business & toepassingen | **Pilottoepassingen** · Voorspellend onderhoud • Live OEE | **Bewezen toepassingen opschalen** · AI-kwaliteitscontrole | **AI-energieoptimalisatie** · Nieuwe waardegedreven toepassingen |
| 02 | Architectuur & data | **Architectuur & ontwerp op hoofdlijnen** · Startplatform • minimale werkende versie | **Standaard platformbouwstenen** · MES- & data-integratie | **Platform optimaliseren** · Legacy-integratie |
| 03 | IT/OT & beveiliging | **OT-nulmeting & segmentatie** · Beveiliging vanaf het ontwerp | **Standaarden voor alle fabrieken** · Veilige uitrol | **Legacy-systemen verbeteren** · Continue bewaking |
| 04 | Governance & SAFe | **Stuurgroep & Agile teams** · Backlog • PI-planning • afhankelijkheden | **Sturing op de uitrol** · Waarde- / risico- / gereedheidsmomenten | **Waardegedreven portfolio** · Continu verbeteren |
| 05 | Mensen & verandering | **Kennisinventarisatie & ambassadeurs** · Operators ontwerpen en testen mee | **Training & kennisdeling** · Adoptie per batch | **Kennis en vaardigheden opbouwen** · Nieuwe werkwijze verankeren |

**Roll-out (UITROL)**

| Batch | Scope | Activities | Year |
|---|---|---|---|
| BATCH 1 | Pilot + 2 fabrieken | Implementeren • testen • livegang | 2027 |
| ◆ poort | WAARDE • RISICO • GEREEDHEID | | end 2027 |
| VOLGENDE BATCHES | Standaard productielijnen | Herhalen • leren • aanpassen | 2028 |
| ◆ poort | WAARDE • RISICO • GEREEDHEID | | end 2028 |
| LEGACY-BATCH | 18 legacy-productielijnen | Aanpassen • migreren • optimaliseren | 2029 |

**SAFe delivery cycle (SAFe-LEVERCYCLUS):** PRIORITEREN → PI-PLAN → BOUWEN → VALIDEREN → METEN → LEREN → AANPASSEN
**Gate outcomes:** Doorgaan • Aanpassen • Opschalen • Stoppen (continue, adjust, scale, stop)

## Check against the baseline in the prompt

| Item | Baseline | Picture | Result |
|---|---|---|---|
| Title and outcomes | as listed | identical | match |
| Three phases | as listed | identical | match |
| Five tracks, 15 cells | as listed | identical (Dutch wording) | match |
| Batches and gates | Batch 1 → gate → following batches → gate → legacy batch (18 lines) | identical; gates drawn as diamonds between batches, no gate before batch 1 | match. Batch 1 is released by the board decision of 16 December 2026, not by a gate. |
| Gate criteria and outcomes | value · risk · readiness; continue, adjust, scale, stop | identical | match |
| SAFe cycle | prioritise → PI plan → build → validate → measure → learn → adjust | identical | match |

No differences between picture and baseline. The only interpretation added: batch 1 needs no gate because the board releases it on 16 December 2026 (logged in the sync review).

## Unresolved reviewer notes on the picture: proposed fixes

| Note | Proposed fix | Status |
|---|---|---|
| "verify wording phrasing" | Make the 15 cells read in one grammatical form (noun phrases) and use the same words as the business case and governance: "Sturing op de uitrol" → **"Sturen op de uitrol"**; "Waarde- / risico- / gereedheidsmomenten" → **"Poorten op waarde, risico en gereedheid"**; "Standaard productielijnen" → **"Standaardlijnen in alle fabrieken"**; "Legacy-systemen verbeteren" → **"Legacy-lijnen isoleren en moderniseren"**; "Kennis en vaardigheden opbouwen" → **"Vaardigheden borgen"** (2027 already starts building). | Open item OI-01 for the slide owner |
| "Add key outcome in subtitle" | Subtitle: **"Van één pilot naar 120 gekoppelde lijnen in drie batches: OEE van 65% naar 68%, € 37,9 mln baten per jaar bij volledige uitrol, elke stap achter een poort."** Figures from `canonical-facts.md`. | Open item OI-02 |

The board deck (slide 9) uses the picture's wording with these fixes applied, and the sync review lists them so the group can accept or reject them.

## What this roadmap fixes for the later steps

1. **Three batches, three years.** Every cost, benefit, tranche and runway element is placed in 2027 (batch 1), 2028 (following batches) or 2029 (legacy batch).
2. **Use-case sequence.** Predictive maintenance and live OEE in 2027; AI quality control scaled in 2028; AI energy optimisation in 2029. Business case V5 assumed all four levers ramp together (20 / 60 / 100%); V6 follows this sequence instead.
3. **Two gates** between the batches, each on value, risk and readiness, each with four outcomes. These are the funding gates of decision 3.
4. **Security before scale.** OT baseline assessment and segmentation start in 2027, before any further plant is connected.
5. **People in every year.** Skills inventory and ambassadors first, then training per batch, then embedding.
