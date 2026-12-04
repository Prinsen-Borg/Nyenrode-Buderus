# 06 · Sync gate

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
