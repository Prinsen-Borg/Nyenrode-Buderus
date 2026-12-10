# 06 · Sync gate

## Round 2 (4 December 2026)

Run `python3 tools/checks/check_round2.py`: **OK, all checks passed** (canonical facts against `model-v7.json`; tranches identical in the bridge, `besluiten.json` and the gate table; no superseded round-1 values in the round-2 sync files; the AI autonomy table identical in 02 and 03). The same script with `--exports` checks the deliverables in phase 3.

| Check | Result |
|---|---|
| Batches, go-live quarters and gates identical in 01 §R2.4, 02 §2.2/§2.7, 03 §3.4, 04b coverage, canonical facts | ✓ batch 1 Q3 2027, poort 1 Dec 2027, next batches Q2–Q4 2028, poort 2 Dec 2028, legacy Q2–Q4 2029 |
| 2027 security baseline appears as roadmap item (01), risk measure (02 rows 1, 2, 4, 12), runway (03 §3.4) and cost line (V7) | ✓ monitoring, XP isolation, IDMZ ×10, jump host, IR, NIS2 |
| Tunnel/jump-host order identical in 01 §R2.6, 02 row 2, 03 §3.4 | ✓ jump host tested → tunnels closed → break-glass |
| Maximo sequence: 03 §3.7, 01 runway (2027 link), V7 cost line, 05 maintenance role | ✓ |
| IT→OT chain: 02 row 14, 03 §3.9, V7 cost line | ✓ |
| IR and recovery: 01 track 03, 02 row 12 + §2.9, 03 §3.10, V7 lines, 05 tabletop | ✓ |
| NIS2: 01 track 03/04, 02 row 13 + §2.10, V7 lines, 05 board training, decision 4 | ✓ |
| Sales: 02 §2.1, §2.3, §2.5, row 10; V7 lever owner and 0% / 25% scenarios; decision 2 | ✓ |
| COBIT names with meaning: 02 §2.6 and §2.11 | ✓ (deliverables checked in phase 3) |
| People costs unchanged (€ 6,0 mln) | ✓ |

### Effect on the five decisions

| Decision | Changed? | What |
|---|---|---|
| 1 Architectuur | no | – |
| 2 Governance | **yes** | Sales added to the Steering Group, "Sales is eigenaar van het extra volume" (C6) |
| 3 Financiering | **yes** | € 55,3 mln in € 21,1 / 24,4 / 9,8 mln; "tranche 1 legt eerst een securitybasis in alle tien fabrieken"; "poortcriteria" (appendix, C5) |
| 4 Risicogrenzen | **yes** (reworded in round 2c: "aanvaardt nu de NIS2-bestuursplichten en laat Buderus uit voorzorg registreren") | Board sets the OT risk appetite and carries the NIS2 duty; "incidenten" added; "automatisch handelen via de besturing alleen na aparte safety-, change- en securitygoedkeuring" (C8, C15) |
| 5 Mensen | no | – |

### New open items from phase 1 (consolidated into `exports/review/01-sync-review.md` in phase 3)

| # | Item | Severity |
|---|---|---|
| OI-R2-01 | Phase label 2027: "Fundament & bewijzen" (proposal) or "Veilige basis & eerste bewijs" | closed in round 3: the group chose "Build and validate" (NL: "Bouwen en valideren"), see `01-roadmap.md` R3 |
| OI-R2-02 | Poort 1 in December 2027 rests on 3–5 months of batch-1 data; alternative: poort 1 in Q1 2028 (links to OI-16) | should fix |
| OI-R2-03 | Delivery capacity in 2027 (IDMZ ×10, 18 XP cells, monitoring at once) is the main execution risk of C1 | should fix |
| OI-R2-04 | NIS2 scope is an assumption ("important entity"); boilers alone (NACE C25.21) fall outside Annex II; legal scope check needed | should fix |
| OI-R2-05 | C6 reading: Sales owns the growth-related benefits (output lever), not the whole business case. Confirm | cosmetic |
| OI-R2-06 | +3 OEE points = +4,6% capacity, rounded to 5% since V5. **Closed in round 2b:** V7 computes the capacity exactly (70/65 = +7,7%) | closed |
| OI-R2-07 | Pilot plant has no Maximo in the as-is; onboard it in 2027 or keep a manual work request | cosmetic |
| OI-R2-08 | COBIT names: 15 confirmed verbatim in reproductions, the rest are the standard titles; check against the course material | cosmetic |
| OI-R2-09 | Decision 3 is now € 55,3 mln (replaces OI-03's € 48 mln question) | **blocks** |
| OI-R2-10 | Segmentation and baseline costs are own estimates; no public benchmark found | should fix |
| OI-R2-11 | Round 2b (group decision, 4 Dec 2026): benefit assumptions raised to reach a 2,9-year payback. OEE target 70% (+5 points) lies above the typical 60–67% benchmark; 60% sellable is an own estimate. Payback 3,9 → 2,9 jaar, NPV5 € 14,7 → 66,6 mln. The group must be able to defend both numbers to the CFO; the earlier assumptions stay visible as sensitivity "voorzichtig" | **high** |

---

## Round 1

Consistency check across steps 1–5 against `canonical-facts.md`, before any deliverable is generated. 3 December 2026.

## Checks on the sync files

| Check | Result |
|---|---|
| Batches, years and gates identical in 01, 02, 03, 04, 05 | ✓ three batches 2027 / 2028 / 2029, poort 1 end 2027, poort 2 end 2028 |
| Use-case sequence identical (PdM + OEE 2027, quality 2028, energy 2029) | ✓ 01, 03 (runway features), 04 (coverage) |
| Tranches € 15 / 23 / 10 mln in 02 (board releases), 04 and `besluiten.json` | ✓ |
| Cost lines for every new measure in 02 and 03 present in V6 | ✓ OT baseline, benefit measurement, MES template, legacy integration, security and continuity tests, RTE/value office |
| People costs in 05 equal V6 lines | ✓ € 6,0 mln investment; € 0,5 mln champions; € 0,5 mln ongoing learning |
| Seven R8 topics + privacy each have a measure, track, phase and COBIT objective | ✓ 02 §2.5 |
| R5 roles all in the RACI, one A per row | ✓ 02 §2.4 |
| Steering Group advises, board decides — same wording in 02, 04 and decision 2 | ✓ |
| MES local in 03, decision 1 and governance | ✓ |
| Numbers in V6 PDF equal `model-v6.json` | ✓ generated from the same model |

## Inconsistencies the hierarchy lets me fix

All fixes are in new files (V6, sync, exports); no older version was edited.

| Item | Fixed in |
|---|---|
| Energy use case in 2027 (V5) and 2028 (architecture deck runway) → 2029 | V6, 03 |
| Four phases (deck v2, workpage §14) and three waves (V5) → three batches, two gates | 02, deliverables |
| Steering Group "decides" (deck v2) → advises | 02, deliverables |
| Decision 3 amount € 37 mln → € 48 mln | `besluiten.json`, V6 |

## Inconsistencies left in older files (not edited, per the version rule)

| File | Still says | Should say | Owner suggestion |
|---|---|---|---|
| `deliverables/business-case/v5-business-case-board.pdf` | € 37 mln, 20/12/5, 2,5 jaar | V6 figures | none: V5 stays as history |
| `deliverables/presentation/v2-board-presentation.pptx` | € 24 mln, 4,5 jr payback (BC v2), four phases | superseded by `exports/` deck | Eric |
| `deliverables/presentation/v1-architectuur-deck.*` | runway € 20/12/5; AI-energie in 2028 | tranches 15/23/10; energie 2029 | Claude / group (v2 of the deck) |
| `deliverables/presentation/v2-risico-slide.pptx` | "golven", "poort G1, G3" | batches, poort 1/2 (G0–G3 inside) | Eric (v3 of the slide) |
| `tools/pov-workpage/index.html` | four phases, BC v2 logic | roadmap and V6 | group |
| `context/glossary.md` | "Golf / golven"; payback 2,5 jaar | batch, 3,4 jaar | Eric |
| `deliverables/presentation/v3-board-presentation.pptx` (added after the export) | € 24 mln, ≈ 4,5 jr (BC v2); four phases; English | V6 figures and three batches; governance already aligned (see 01-sync-review §7) | v3 deck owner (OI-23) |
| `deliverables/presentation/v2-buderus-architectuur-oee-predictive-maintenance.pptx` | central MES in Amsterdam; Solution Train with 4 ARTs | local MES; one ART | Albert |

These are listed as open items in `exports/review/01-sync-review.md`.
