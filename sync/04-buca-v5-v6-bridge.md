# 04 · Business case V5 → V6 bridge (step 4)

V6 files: `deliverables/business-case/v6-business-case-board.pdf` (+ `.html`), built by `build-board-pdf-v6.py` from `model_v6.py`; figures exported to `sync/model-v6.json`. V5 is untouched.

Why a V6: V5 (12 Nov) predates the leading roadmap, the governance proposal and the risk analysis. It ramps all four benefit levers together (20 / 60 / 100%), front-loads the investment (€ 20 / 12 / 5 mln) and has no cost lines for governance, OT baseline, MES template, legacy engineering or security testing.

## Headline bridge

| Figure | V5 | V6 | Change | Why |
|---|---|---|---|---|
| Total investment | € 37,0 mln | **€ 48,0 mln** | +11,0 | New cost lines from steps 2, 3 and 5 (below) |
| Tranches | € 20 / 12 / 5 mln | **€ 15 / 23 / 10 mln** | re-phased | One tranche per roadmap batch; batch 2 (7 plants, 72 lines) is the largest |
| Run costs | 4 / 6 / 7 (from 2029: 7) | **4,5 / 7,0 / 8,0**, from 2030 **8,5** | +0,5 to +1,5 per year | Governance, champions, ongoing learning |
| Full benefit run-rate | € 37,9 mln (2029) | **€ 37,9 mln (2030)** | same value, one year later | Roadmap sequence and half-year go-lives |
| Benefits 2027 / 2028 / 2029 | 7,6 / 22,7 / 37,9 | **3,5 / 18,6 / 34,0** | −4,1 / −4,1 / −3,9 | See coverage below |
| Payback | 2,5 jaar | **3,4 jaar** | +0,9 | Later benefits, more cost |
| NPV (8%) | € 9,4 mln over 3 years | **€ −11,9 mln over 3 years; € 29,8 mln over 5 years** | horizon extended | 3 years no longer covers the run-rate year; the CFO needs 5 |
| EBITDA effect 2029 | € 30,9 mln | **€ 26,0 mln** | −4,9 | |
| Max. exposure if stopped after gate 1 | not shown | **€ 16 mln** (downside € 22 mln) | new | CFO risk view |

## Benefits: coverage per lever

| Lever (full run-rate) | V5 2027 / 28 / 29 | V6 2027 / 28 / 29 / 30 | Rule |
|---|---|---|---|
| Output, PdM + live OEE (23,5) | 4,7 / 14,1 / 23,5 | 3,0 / 13,0 / 21,7 / 23,5 | Batch 1 = 3 plants × 85% standard lines × half year = 13%; 2028: 55%; 2029: 93% (legacy half year) |
| Maintenance, PdM (4,0) | 0,8 / 2,4 / 4,0 | 0,5 / 2,2 / 3,7 / 4,0 | same as output |
| Quality, AI quality control (8,0) | 1,6 / 4,8 / 8,0 | 0 / 3,4 / 7,4 / 8,0 | Roadmap: scaled in 2028, not in 2027 |
| Energy, AI energy optimisation (2,4) | 0,5 / 1,4 / 2,4 | 0 / 0 / 1,2 / 2,4 | Roadmap: 2029 |

The benefit assumptions themselves (OEE 65 → 68%, 50% sellable, 47% margin, −10% / −20% / −8%) are **unchanged**. They are still assumptions and benchmarks, not pilot results.

## Investment: line by line

| Line | V5 | V6 | 2027 / 28 / 29 | Source of change |
|---|---|---|---|---|
| Central data and AI platform | 8,0 | 8,0 | 5,0 / 2,0 / 1,0 | Roadmap: starter platform 2027, building blocks 2028, optimise 2029 |
| OT-DMZ, segmentation, remote access, edge | 7,0 | 7,0 | 3,0 / 3,5 / 0,5 | Runway: 3 IDMZs 2027, 7 in 2028, legacy zones 2029 |
| Sensors and line coupling | 12,0 | 12,0 | 3,0 / 7,2 / 1,8 | 30 / 72 / 18 lines × ≈ € 0,1 mln |
| AI cameras quality | 5,0 | 5,0 | 0 / 4,0 / 1,0 | Roadmap: 2028 |
| Energy metering | 2,0 | 2,0 | 0 / 1,0 / 1,0 | Runway: install 2028, use 2029 |
| People and change (training, ambassadors, programme) | 3,0 | **6,0** | 2,0 / 2,5 / 1,5 | Step 5: training per batch for ≈ 3.000 staff, ambassadors, leadership |
| OT baseline assessment and asset inventory | – | **1,0** | 1,0 / 0 / 0 | Step 2/3: roadmap "OT-nulmeting" in all 10 plants |
| OEE baseline and benefit measurement | – | **0,5** | 0,5 / 0 / 0 | Step 2: Finance validates value at gate 1 |
| MES group template and data integration | – | **2,0** | 0 / 2,0 / 0 | Step 3: roadmap "MES- & data-integratie" |
| Legacy integration (isolate, read-only gateways) | – | **2,7** | 0 / 0 / 2,7 | Step 3: 18 lines × € 0,15 mln extra engineering |
| Security and continuity tests, privacy check | – | **1,8** | 0,5 / 0,8 / 0,5 | Step 2: gate criterion "risk" needs evidence |
| **Total** | **37,0** | **48,0** | **15,0 / 23,0 / 10,0** | |

## Run costs: line by line

| Line | V5 (2029) | V6 2027 / 28 / 29 / 30+ | Source |
|---|---|---|---|
| Platform, cloud, licences | 3,0 | 2,0 / 3,0 / 3,0 / 3,0 | V5, phased |
| Data and AI team, OT security monitoring | 2,5 | 1,5 / 2,0 / 2,5 / 2,5 | V5, phased |
| Hardware and model management | 1,5 | 0,5 / 1,0 / 1,5 / 1,5 | V5, phased |
| Governance: RTE, value office, register | – | 0,3 / 0,5 / 0,5 / 0,5 | Step 2 |
| Digital champions (0,5 FTE per plant) | – | 0,2 / 0,5 / 0,5 / 0,5 | Step 5 |
| Ongoing learning after the programme | – | 0 / 0 / 0 / 0,5 | Step 5 |
| **Total** | **7,0** | **4,5 / 7,0 / 8,0 / 8,5** | |

## CFO view (R15)

| Scenario | Payback | NPV 5 yrs |
|---|---|---|
| Base | 3,4 jaar | € 29,8 mln |
| Demand: 25% instead of 50% sellable | 4,7 jaar | € −2,5 mln |
| OEE +2 instead of +3 points | 4,1 jaar | € 8,3 mln |
| Roll-out one year later | 4,5 jaar | € 1,8 mln |
| Costs +25% (extra check) | 4,0 jaar | € 12,2 mln |
| **Downside** (25% sellable, one year late, costs +15%, no intervention) | 6,8 jaar | € −30,7 mln (7 yrs: € −10,8 mln) |
| **Stop after gate 1** | – | € 16 mln spent (downside € 22 mln); batch 1 keeps ≈ € 7,0 mln/yr benefits |

The three assumptions that matter most: sellable share of extra output, OEE gain, roll-out pace.

## Effect on the five decisions

Decision 3 changes from "€ 37 mln in drie golven (€ 20 / 12 / 5 mln)" (V5 and the `DECISIONS_IMAGE` crop) to **"€ 48 mln in drie tranches (€ 15 / 23 / 10 mln), één per uitrolbatch"**. Logged as a conflict in the sync review; the amount the supervisory board approved is not in the case (open item).

## Feedback from step 5

Step 5 confirmed the people cost lines (€ 6,0 mln investment; champions € 0,5 mln/yr; ongoing learning € 0,5 mln/yr from 2030). No further change to V6.
