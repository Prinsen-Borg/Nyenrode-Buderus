# 00 · Inventory of sub-deliverables

Phase 0 of the case export, 3 December 2026. Requirement IDs follow the export prompt (R1–R15), not `CASE.md` (R1–R10); the mapping is at the bottom.

**Inputs for this run** (copied to `sync/inputs/`): the case description (`case-description.webp`, same text as `materials/case/case-description-group-3.jpg`), the leading roadmap (`roadmap-2027-2029.webp`), the six-section outline (`outline-6-sections.webp`, slide 2 of the working deck) and the cropped "Vijf besluiten" picture (`vijf-besluiten-crop.png`, page 1 of business case v5).

## Sub-deliverables

★ = latest version of that topic. "Author" is the last committer in git.

| # | Path | Topic | Version | Last commit | Author | Covers |
|---|---|---|---|---|---|---|
| 1 | `sync/inputs/roadmap-2027-2029.webp` | **Leading roll-out roadmap** 2027–2029 | ★ (not in repo before this run) | – | group | R4, R6, R7, R11, R13, R14 |
| 2 | `materials/group-drafts/governance-voorstel-uitrol.md` | Governance: bodies, mandates, gates G0–G3, vetoes, escalation | ★ group draft | 2026-11-29 | Denis Koelewijn | R2, R3, R5, R12, R14 |
| 3 | `materials/group-drafts/risicoanalyse-it-ot-governance.md` | Risk analysis, five risks + privacy, COBIT | ★ group draft | 2026-11-29 | Denis Koelewijn | R8, R9 |
| 4 | `deliverables/presentation/v2-risico-slide.pptx` (+ `.png`) | Risk matrix: seven risks by priority, mitigation, anchoring, COBIT | ★ v2 | 2026-12-01 | Eric Prinsen | R8, R9 |
| 5 | `deliverables/presentation/v1-risico-slide.pptx` | Same, older numbering | v1 | 2026-12-01 | Eric Prinsen | R8, R9 |
| 6 | `materials/group-drafts/zones-en-conduits.md` + `image_b94f752e.jpg` | IEC 62443 zones and conduits for a heat-pump plant; Purdue | ★ group draft | 2026-11-29 | Denis Koelewijn | R4, R8 |
| 7 | `deliverables/presentation/v1-architectuur-deck.html` (+ `.pdf`, `.pptx`) | As-is, 12 capabilities, gap, to-be 2029, edge/cloud/hybrid, runway, risks | ★ v1 | 2026-12-01 | Claude | R4, R8, R9, R13 |
| 8 | `deliverables/presentation/v2-buderus-architectuur-oee-predictive-maintenance.pptx` | Architecture OEE/PdM, central services Amsterdam, SAFe Solution Train | ★ v2 (separate topic line) | 2026-12-02 | AlbertGoud | R4, R14 |
| 9 | `materials/group-drafts/architectuur-erp-mes-oee.pptx` | Source of #8 | draft | 2026-11-05 | Eric Prinsen | R4 |
| 10 | `deliverables/business-case/v5-business-case-board.html` (+ `.pdf`) | **Business case V5**: € 37 mln, 3 waves, 2.5 yr payback, five decisions | ★ v5 | 2026-11-12 | Claude | R1, R12, R15 |
| 11 | `deliverables/business-case/v5-vergelijking-met-concept.html` (+ `.pdf`) | V5 vs group concept | v5 annex | 2026-11-12 | Claude | R1 |
| 12 | `deliverables/business-case/v4-…`, `v3-…`, `v2-…`, `v1-concept-groep.docx` | Earlier business cases | v1–v4 | 2026-11-05 … 11-12 | various | R1, R15 |
| 13 | `materials/group-drafts/Buderus_Businesscase_OEE_Predictive_Maintenance_concept (1).docx` | Concept business case (revenue 15–25%, central MES Amsterdam) | draft | – | group | R1 |
| 14 | `materials/group-drafts/Ariston_Ratios_Buderus_Calibration.xlsx` | Peer calibration for v3 | draft | 2026-11-12 | dalhhorn-ship-it | R1 |
| 15 | `deliverables/presentation/v2-board-presentation.pptx` | Board deck, 9 slides (EN), 4-phase roadmap | ★ v2 | 2026-11-05 | Eric Prinsen | R1–R12 partly |
| 16 | `deliverables/presentation/wijzigingen-v3-governance.md` | Planned governance changes for deck v3 | ★ proposal | 2026-12-03 | Denis Koelewijn | R2, R3, R5, R12 |
| 17 | `deliverables/presentation/v1-werkdeck-google-slides-2026-11-05.pptx` | Working deck export; slides 1–12 group content | v1 | 2026-11-05 | Eric Prinsen | R13 (SCR, issue tree) |
| 18 | `tools/pov-workpage/index.html` | Workpage §1–§16: thesis, decisions, BAM, governance, talent, risks, Gartner, impact, roadmap | ★ 3 Nov 2026 | 2026-11-05 | Eric Prinsen | R1–R15 (proposal level) |
| 19 | `materials/group-drafts/aanpak-point-of-view.docx` | Approach document: six steps, architecture, roles, risks | draft | 2026-11-05 | Eric Prinsen | R2–R9 |
| 20 | `context/glossary.md` | Dutch glossary incl. COBIT objective names | ★ | 2026-12-02 | Eric Prinsen | R9 (COBIT names) |
| 21 | `context/frameworks.md` | Frameworks and their use; Gartner top-3 | ★ | 2026-11-05 | Eric Prinsen | R10 |
| 22 | `context/sources.md` | Public sources S, B, V, A, F | ★ | 2026-12-01 | Claude | R1, R10 |
| 23 | `context/open-points.md` | Eleven open points | ★ (status 5 Nov) | 2026-11-05 | Eric Prinsen | – |
| 24 | `deliverables/paper/README.md` | Paper outline; paper **not started** | – | 2026-11-05 | Eric Prinsen | R11 |
| 25 | `literature/` | Module 1 readings incl. BAM white paper, business model canvas | – | 2026-11-05 | Eric Prinsen | R10 |

## Topics in the prompt with no source file yet

| Topic | Status | Handled in |
|---|---|---|
| People and talent vision (R6, R7) as its own piece | Only fragments: workpage §10, deck v2 slide 7, decision 5 | `sync/05-people-talent.md` (new) |
| To-be architecture with runway calibrated to the leading roadmap | Architecture deck v1 has a runway, calibrated to BC v5 waves, not to the roadmap tracks | `sync/03-architecture.md` (new) |
| RACI for the R5 roles | Mandates exist as text, no RACI | `sync/02-governance-risk.md` (new) |
| Business Model Canvas / AI Canvas | One AI-canvas column (PdM) in workpage §6b; no BMC | PoV appendix (new) |
| Business case V6 | Does not exist | `deliverables/business-case/v6-business-case-board.*` (new) |
| Point of View paper | Not started | `exports/` (new) |
| Gartner 2026 full list (to argue "why not the others") | Only the chosen three plus one alternative in the repo; gartner.com is not reachable from this environment | Listed from public search results, flagged as open item |

## Hierarchy found

All three anchors exist, so no stop was needed: the leading roadmap (input picture), the governance proposal + risk analysis + risk slide v2, and business case V5.

## Mapping of prompt IDs to `CASE.md` IDs

| Prompt | CASE.md |
|---|---|
| R1 | R1 |
| R2 | R2 |
| R3 | R3 |
| R4 | R4 |
| R5 | R5 |
| R6, R7 | R6 |
| R8, R9 | R7 |
| R10 | R8 |
| R11 | R9 (plus the PoV itself) |
| R12 | R10 |
| R13, R14, R15 | case text (core tension, SAFe, CFO) |
