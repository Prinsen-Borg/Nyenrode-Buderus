# 04b · Business case V6 → V7 bridge (round 2, step 4)

V7 files: `deliverables/business-case/model_v7.py` → `sync/model-v7.json`; board PDF `v7-business-case-board.pdf` (+ `.html`), built by `build-board-pdf-v7.py`. V6 (`model_v6.py`, `v6-business-case-board.*`, `sync/model-v6.json`) is untouched. Every figure below is printed by `python3 deliverables/business-case/model_v7.py`.

Why a V7: change C1 re-sequences the roadmap (2027 = runway and security-baseline year), C14 replaces the top-down segmentation estimate with a bottom-up one, and C7, C15, C17 add cost lines. C4, C5, C6 and C9 add definitions, gate targets, owners and labels.

## Round 2b: benefit assumptions raised (group decision, 4 December 2026)

After the first V7 draft (payback 3,9 jaar) the group asked to raise the benefit assumptions so that the payback comes to **2,9 jaar**. Two assumptions changed; nothing else did.

| Assumption | First V7 draft ("voorzichtig") | V7 | Basis |
|---|---|---|---|
| OEE target 2030 (group definition) | 68% (+3 points; capacity +4,6%, rounded up to 5%) | **70% (+5 points; capacity +7,7%, exact)** | Own estimate. 70% lies **above** the typical 60–67% benchmark (bron V8) |
| Sellable share of the extra output | 50% | **60%** | Own estimate; owner Sales, confirmed before every gate |
| Maintenance −10%, scrap −20%, energy −8% | unchanged | unchanged | Already at the top of the cited benchmark ranges (bron V4, V6, V7) |

Effect: full benefit run-rate € 37,9 → **€ 57,8 mln per jaar**; payback 3,9 → **2,9 jaar**; NPV5 € 14,7 → **€ 66,6 mln**. This is a target set by the group, not a measured result: the case gives no pilot figures. The first V7 draft stays visible as the sensitivity "voorzichtig" (3,9 jaar), and the board documents say that the assumptions were raised. Open item OI-R2-11 (high): the group must be able to defend +5 OEE points and 60% sellable to the CFO; poort 1 now asks Sales for ≥ 50% sellable (was ≥ 40%). OI-R2-06 (5% rounding) is closed: V7 now uses the exact capacity.

## Headline bridge

| Figure | V6 | V7 | Change | Why (C-ID) |
|---|---|---|---|---|
| Total investment | € 48,0 mln | **€ 55,3 mln** | +7,3 | New security baseline, IR, transfer chain, NIS2 (C1, C7, C15, C17); bottom-up segmentation +1,7 (C14); Maximo link and OEE baseline (C13, C4) |
| Tranches (= investment per year) | € 15 / 23 / 10 mln | **€ 21,1 / 24,4 / 9,8 mln** | +6,1 / +1,4 / −0,2 | Tranche 1 carries the baseline in all 10 plants and the batch-2 IDMZs (C1, C12) |
| Run costs 2027 / 2028 / 2029 / from 2030 | 4,5 / 7,0 / 8,0 / 8,5 | **5,1 / 7,9 / 8,9 / 9,4** | +0,6 to +0,9 | OT-monitoring licences, IR retainer and exercises, NIS2 compliance |
| Benefits 2027 / 2028 / 2029 | 3,5 / 18,6 / 34,0 | **3,0 / 24,9 / 51,3** | −0,5 / +6,3 / +17,3 | Re-sequencing (C1) lowers the year effects (draft: 1,8 / 15,4 / 33,2); raised assumptions (2b) lift them |
| Full benefit run-rate | € 37,9 mln from 2030 | **€ 57,8 mln from 2030** | +19,9 | OEE +5 points instead of +3, 60% sellable instead of 50% (2b) |
| Net cash flow 2027–2031 | −16,0 / −11,4 / +16,0 / +29,4 / +29,4 | **−23,2 / −7,4 / +32,6 / +48,4 / +48,4** | | |
| Deepest cumulative position | € −27,4 mln (2028) | **€ −30,6 mln (2028)** | −3,2 | |
| **Payback** | 3,4 jaar (voorjaar 2030) | **2,9 jaar (eind 2029)** | **−0,5 jaar** | Earlier cost and later benefits (draft: 3,9 jaar), then raised assumptions (2b) |
| **NPV 5 yrs (8%)** | € 29,8 mln | **€ 66,6 mln** | +36,8 | |
| NPV 7 yrs (8%) | – | € 125,4 mln | new | Shows the value once the run-rate year is in |
| EBITDA effect 2027–2031 | −1,0 / 11,6 / 26,0 / 29,4 / 29,4 | **−2,1 / 17,0 / 42,4 / 48,4 / 48,4** | | |
| Exposure if stopped after poort 1 | € 16 mln (downside € 22 mln) | **€ 23,2 mln** (downside € 30,1 mln) | +7,2 | of which **€ 7,6 mln is a security baseline Buderus keeps** (and needs for NIS2) |

**Re-sequencing alone made payback worse, and that stays shown.** In the first V7 draft, with unchanged benefit assumptions, the trade for the CFO was: half a year of payback (3,4 → 3,9 jaar) and € 15 mln of five-year NPV buy a security baseline in all ten plants before any further plant is connected. Without it, risk #1 (high/high) stays open in seven plants until 2028 and on the XP lines until 2029 (round 1). An illustration, not a source: one plant standing still for ten production days costs ≈ € 3,8 mln in contribution (€ 2,0 mld / 10 plants / 250 days × 47%). The baseline also covers obligations Buderus most likely has anyway under NIS2 (the Dutch Cbw is in force since 15 August 2026), and € 7,6 mln of tranche 1 keeps its value even if the board stops at poort 1.

## Benefits: coverage per lever (C1)

| Lever (full run-rate) | V6 2027 / 28 / 29 | V7 2027 / 28 / 29 / 30 | Rule in V7 |
|---|---|---|---|
| Output, PdM + live OEE (V6 23,5; V7 43,4) | 3,0 / 13,0 / 21,7 | 2,8 / 20,8 / 39,4 / 43,4 | Batch 1 (30 lines) live Q3 2027: 25% year effect; 7 plants Q2–Q4 2028: 37,5%; legacy Q2–Q4 2029: 37,5% |
| Maintenance, PdM (4,0) | 0,5 / 2,2 / 3,7 | 0,3 / 1,9 / 3,6 / 4,0 | same |
| Quality, AI quality control (8,0) | 0 / 3,4 / 7,4 | 0 / 2,2 / 7,3 / 8,0 | Batch-1 plants from Q3 2028 (half year), batch-2 plants with go-live (quarter) |
| Energy (2,4) | 0 / 0 / 1,2 | 0 / 0 / 1,0 / 2,4 | Standard lines from mid-2029 |

## Investment: line by line

| Line | V6 | V7 | V7 2027 / 28 / 29 | C-ID |
|---|---|---|---|---|
| Central data and AI platform | 8,0 | 8,0 | 5,0 / 2,0 / 1,0 | – |
| IDMZ, segmentation, edge, remote access | 7,0 | **8,7** | 4,8 / 3,9 / 0 | C14, C12, C17 |
| Passive OT monitoring, 10 plants | – | **1,5** | 1,5 / 0 / 0 | C1 |
| Cell isolation of the 18 XP lines | – | **0,9** | 0,9 / 0 / 0 | C1, C16 |
| OT incident response and recovery | – | **1,5** | 0,8 / 0,4 / 0,3 | C7 |
| IT → OT control chain (signing, staging, test rigs) | – | **0,7** | 0,4 / 0,3 / 0 | C17 |
| NIS2 (scope, reporting, board training) | – | **0,4** | 0,3 / 0,1 / 0 | C15 |
| Sensors and line coupling | 12,0 | 12,0 | 3,0 / 7,2 / 1,8 | – |
| AI cameras | 5,0 | 5,0 | 0 / 4,0 / 1,0 | – |
| Energy metering | 2,0 | 2,0 | 0 / 1,0 / 1,0 | – |
| People and change | 6,0 | 6,0 | 2,0 / 2,5 / 1,5 | – (timing checked in step 5) |
| OT baseline assessment | 1,0 | 1,0 | 1,0 / 0 / 0 | – |
| OEE definition, baseline in 10 plants, benefit measurement | 0,5 | **0,7** | 0,5 / 0,2 / 0 | C4 |
| Maximo link (2027) and MES template (2028) | 2,0 | **2,4** | 0,4 / 2,0 / 0 | C13 |
| Legacy migration (read-only gateways) | 2,7 | 2,7 | 0 / 0 / 2,7 | C16 (isolation moved to 2027) |
| Security and continuity tests, pen test, privacy | 1,8 | 1,8 | 0,5 / 0,8 / 0,5 | – |
| **Total** | **48,0** | **55,3** | **21,1 / 24,4 / 9,8** | |

## C14: segmentation cost, old and new

**Old (V6):** € 7,0 mln top-down for "OT-DMZ, segmentatie, remote access en edge per fabriek" (≈ € 0,7 mln per plant), no split. Reviewer B called it not credible.

**New (V7), bottom-up:**

| Unit | Hardware | Engineering | Supplier | Downtime outside planned stops | Per unit | Units | Total |
|---|---|---|---|---|---|---|---|
| IDMZ per plant (firewall pair, broker, historian replica, jump-host node, staging, repository, switches) | 0,150 | 60 days × € 1.200 = 0,072 | 0,030 | – | **€ 0,25 mln** | 10 | 2,52 |
| Segmentation per standard line (managed switches, cell firewall or VLAN, re-IP, test) | 0,025 | 8 days = 0,0096 | 0,005 | 8 h for half the lines = 4 h × € 1.310 = 0,005 | **€ 0,045 mln** | 102 | 4,57 |
| Edge cluster per plant | 0,080 | 15 days = 0,018 | – | – | **€ 0,10 mln** | 10 | 0,98 |
| Redundant central jump-host pair, MFA, session logging | | | | | € 0,6 mln | 1 | 0,60 |
| **Segmentation line in V7** | | | | | | | **8,7** |
| Cell isolation per XP line (separate line, 2027) | 0,015 | 12 days = 0,0144 | 0,010 | 8 h × € 1.310 = 0,010 | **€ 0,05 mln** | 18 | 0,90 |

Assumptions (all *aanname, own estimate*; no public benchmark was found, see `round-2-source-check.md`): blended engineering rate € 1.200 per day; lost contribution per line-hour € 1.310 (revenue per line € 16,7 mln over 6.000 production hours × 47% margin); half of the standard lines need one 8-hour window outside planned stops, all XP lines do; 2027 scope = 10 IDMZs, 30 batch-1 lines, 3 edge clusters, the jump host and the 18 XP cells; 2028 = 72 lines and 7 edge clusters. Not in the line: XP replacement (end of life, outside the programme), MES roll-out beyond the template, data egress (open, see 01-sync-review).

## Run costs

| Line | V6 2027 / 28 / 29 / 30+ | V7 2027 / 28 / 29 / 30+ |
|---|---|---|
| Platform, cloud, licences | 2,0 / 3,0 / 3,0 / 3,0 | same |
| Data and AI team, OT SOC | 1,5 / 2,0 / 2,5 / 2,5 | same |
| Hardware and model management | 0,5 / 1,0 / 1,5 / 1,5 | same |
| Governance | 0,3 / 0,5 / 0,5 / 0,5 | same |
| Champions | 0,2 / 0,5 / 0,5 / 0,5 | same |
| Ongoing learning | 0 / 0 / 0 / 0,5 | same |
| **OT-monitoring licences** (C1) | – | 0,3 / 0,5 / 0,5 / 0,5 |
| **IR retainer, yearly tabletop, restore tests** (C7) | – | 0,2 / 0,3 / 0,3 / 0,3 |
| **NIS2 compliance** (C15) | – | 0,1 / 0,1 / 0,1 / 0,1 |
| **Total** | 4,5 / 7,0 / 8,0 / 8,5 | **5,1 / 7,9 / 8,9 / 9,4** |

## CFO view

| Scenario | V6 payback / NPV5 | V7 payback | V7 NPV5 | V7 NPV7 |
|---|---|---|---|---|
| Base | 3,4 jaar / 29,8 | **2,9 jaar** | **66,6** | 125,4 |
| **Voorzichtig: first V7 draft (OEE +3 points, 50% sellable)** (2b) | – | 3,9 jaar | 14,7 | 49,3 |
| Sales sells 25% instead of 60% of the extra output (C6) | 4,7 / −2,5 | 4,5 jaar | 0,6 | 28,6 |
| **Sales sells no extra output (0%)** (C6, new) | – | > 8 jaar | −46,5 | −40,4 |
| OEE +3 instead of +5 points (V6: +2 instead of +3) | 4,1 / 8,3 | 3,7 jaar | 21,3 | 58,9 |
| Roll-out one year later | 4,5 / 1,8 | 4,1 jaar | 22,8 | 81,6 |
| Costs +25% | 4,0 / 12,2 | 3,4 jaar | 46,6 | 102,5 |
| Downside (25% sellable, one year late, costs +15%) | 6,8 / −30,7 | 6,4 jaar | −33,8 | −7,4 |
| Stop after poort 1 | € 16 mln (22) | € 23,2 mln exposure (downside € 30,1 mln); batch 1 keeps ≈ € 12,1 mln/yr; € 7,6 mln security baseline stays | | |

With the raised assumptions every single sensitivity except "0% sold" keeps a positive five-year NPV; the downside still pays back only after 6,4 jaar with a negative NPV over five and seven years. **The sellable share is the assumption that decides the case**, which is why Sales becomes its owner (C6) and confirms it at every gate (C5).

## C4: OEE definition and its effect

One definition, recorded in `canonical-facts.md`: OEE = availability × performance × quality over planned production time; planned downtime (planned maintenance, no orders) is excluded from the denominator. Baseline 65%, target 70% in 2030 (raised from 68% in round 2b); per-phase targets in the gate table.

| Where round 1 differed | Effect |
|---|---|
| V5/V6 count +3 OEE points as +5% capacity (68/65 = +4,6%, rounded to 5%) | V7 drops the rounding: capacity is computed exactly from the target (70/65 = +7,7%). OI-R2-06 closed |
| The quality component of OEE and the scrap lever could be counted twice | V7 rule: the +5 points come from availability (PdM) and performance (live OEE) only; AI quality control is valued only as avoided scrap cost. No change to the figures, the double count is ruled out |
| "Beschikbaarheid" in the case and paper used both for machine availability (OEE factor) and for "hogere beschikbaarheid" in general | Paper uses "beschikbaarheid" only as the OEE factor |
| The 65% baseline was one number for plants that measure differently (reviewer B) | Re-baselined with the group definition in all 10 plants in 2027 (cost line +0,2); if the harmonised baseline differs, the target moves with it, not the +5 points |

## C9: labels in the model

Every input in `model_v7.py` carries a label (case / groep / aanname) and a basis in the `BASIS` register, printed in the V7 board PDF and the PoV appendix. The source check led to two changes: the WEF figures (−41% defects, −28% energy) are no longer cited, and the Deloitte citation is limited to maintenance cost −5–10%.

## Effect on the five decisions

| Decision | Round 1 | Round 2 |
|---|---|---|
| 2 Governance | SG without Sales | Sales added to the Steering Group (C6) |
| 3 Financing | € 48 mln, € 15 / 23 / 10 mln | **€ 55,3 mln, € 21,1 / 24,4 / 9,8 mln**; tranche 1 includes the security baseline in all plants; gate criteria in an appendix (C1, C5, C14) |
| 4 Risk limits | Rules per COBIT; AI advises | Board sets the OT risk appetite and carries the NIS2 duty; security baseline first; automatic action through the PLC only under OT change control (C1, C8, C15) |
| 1, 5 | | unchanged |

Exact wording in `sync/besluiten.json`.
