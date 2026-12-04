# 01 · Leading roll-out roadmap (step 1)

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
