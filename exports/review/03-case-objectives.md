# 03 · Case objectives scorecard

Each requirement from the export prompt (R1–R15) and the central question, checked against the Point of View (`exports/buderus-point-of-view.pdf`) and the board deck (`exports/buderus-board-deck.pdf`).

**Reviewers**
- **A**: IT strategy professor
- **B**: IT/OT enterprise architect
- **C**: OT cyber lead

Their full texts are in `02-agent-review.md`.

**Status**
- **met**: covered, and no reviewer disputes it
- **partly**: covered, but a reviewer found a substantive gap
- **missing**: not covered

The status column is the editor's judgement after both review rounds. The deliverables were **not** changed in response to the reviews.

| ID | Requirement | PoV | Deck | Status | Evidence | Reviewer views | Gap |
|---|---|---|---|---|---|---|---|
| CQ | Central question: optimise IT/OT governance so that data, AI and IoT become structural in production and maintenance, with grip on safety, continuity and scalability | Thesis box, §1–§8 | 1, 2 | met | One board choice, five decisions, governance + architecture + roadmap answer the question | A: clear position, one cut answers the tension. B, C: architecture sound | Grip on continuity is weakened by the missing incident-response/recovery block (C) |
| R1 | Updated business case based on the pilot results | §2, App. G | 3 | partly | V6: € 48 mln, payback 3,4 jaar, NPV5 € 29,8 mln, sensitivities, downside, stop cost; V5→V6 bridge | A: honest, reconciles. B: runway/tranche contradiction makes 2028 benefits (€ 18,6 mln) unsafe; segmentation and MES template under-costed. C: OT monitoring/SOC not budgeted | Case has no pilot figures, so benefits are assumptions. Re-sequencing (B, C) would change tranche 1 and payback |
| R2 | Governance between Operations, Business, Finance, IT and OT | §3, App. E | 5 | partly | Steering Group with all functions; Architecture & Security Board; ART | A: good separation of roles. A, B: Sales (owner of 61% of value) missing from SG and RACI | Sales not in the governance |
| R3 | Decision-making, mandates and escalation lines | §3, Fig. 2 | 5 | partly | SG advises, board releases tranche, plant go/no-go, CISO block, five escalation lines | All three: gates have no thresholds; plant veto unbounded. C: security disputes must reach the board, not stop at Operations | Quantitative gate criteria; bounded veto with time-limited risk acceptance |
| R4 | Edge/cloud/hybrid choice and IoT/data/AI platform | §5, Fig. 3 | 7 | met | Hybrid, federated; IDMZ; control and MES local; OPC UA/MQTT; platform review Q1 2027 | B: explicit and sound; slide 7 is the best slide. B: lock-in only at protocol level; OEE location (edge vs cloud) unstated; data volume ignored | Lock-in exit criteria for edge/MLOps/lakehouse; OEE computed at edge/MES |
| R5 | Roles of Group IT, plant management, engineering/OT, agile teams, security | §3, §7, App. E | 7, 8 | met | RACI with one A per row; owners on the architecture diagram | No reviewer disputes | — |
| R6 | IT/OT talent management | §7 | 8 | met | Build/buy/borrow, career path technician → OT/IT integrator, rotation | No reviewer disputes | — |
| R7 | Skills development (data, analytics, AI, OT/IT) | §7 | 8 | partly | Measure first, champions, learning per batch, € 6 mln | A, B, C: "the case mentions a skills gap" is not in the case | Label the skills gap as a hypothesis |
| R8 | Cyber, privacy, OT and third-party risks (7 topics) | §4, App. F | 6 | partly | All 7 topics + privacy with measure, track and phase | C: no incident response/recovery, no NIS2; risk #1 (high/high) left open in 7 plants until 2028, XP isolation 2029; OEM tunnels closed before the jump-host exists; downward flows (models, patches) unsecured. A, C: works council and worker monitoring by cameras | IR/recovery block; re-sequence security; NIS2 applicability; OR consent |
| R9 | Measures linked to COBIT 2019 | §4, App. D | 6 | partly | 19 objectives mapped to risks | C: codes without owner, practice or metric ("decorative"); DSS02, APO09, BAI07 missing. A: EDM01 missing, no capability levels | Owner + key practice + KPI per objective |
| R10 | Business Model & AI Canvas, BAM, Gartner top 3 | App. A–C | 4 | partly | BMC grid, AI Canvas, BAM used for the cut, Gartner top 3 with reasons | A: Gartner weak (condition monitoring is not Physical AI; wavering on #3). A, B: Gartner and use-case value do not belong on one slide. Gartner list not verified at the source (OI-11) | Verify the list; re-motivate or swap #3; tie each trend to a decision |
| R11 | PoV paper with business case, process/OT impact and change management | Whole paper; §6, §7 | 8, 10 | partly | 7-page body, process/OT impact table, failure modes, change approach | A: no process/OT impact slide; draft text left in ("open voor de groep", build-environment note, V5 history). pov-check: thematic body, no separate conclusion | Remove draft residue; process slide; position-paper shape |
| R12 | Max. five board decisions | Decisions box | 1, 10 | met | Five decisions, identical in PoV, slide 1 and slide 10 (string check) | B first: slide 10 repetition wastes a slide; final (all three): keep as bookend, condense to one line each, add a dependency view. All: decision 4 should include NIS2 applicability and the OT risk appetite | Decision 3 amount (€ 48 mln vs € 37 mln in the image) still needs group sign-off (OI-03) |
| R13 | Core tension: group standards vs plant-specific OT limits | Thesis, §5, App. B | 2, 7 | met | One cut: central what can be shared, local what must keep running; BAM; group vs plant table | A, B: strong and well grounded | — |
| R14 | SAFe and chain integration | §8 | 8, 9 | partly | One ART, PI-planning per quarter, SAFe cycle on the roadmap | A: stops at the ART; no LPM, epics, lean budgets. B: one sentence on tranches as guardrail suffices. B: Maximo integration (chain) arrives a year after the use case that needs it | Portfolio-level sentence; move minimal Maximo link into 2027 |
| R15 | CFO lens: investment, payback, risk | §2, App. G | 3 | met | Payback, NPV, four sensitivities, downside 6,8 jaar, stop cost € 16–22 mln | A: mature, checks out. A: downside only in speaker notes; Sales should own the sellable-output assumption | Show the downside on slide 3 |

## Summary

| Status | Count | IDs |
|---|---|---|
| met | 7 | CQ, R4, R5, R6, R12, R13, R15 |
| partly | 9 | R1, R2, R3, R7, R8, R9, R10, R11, R14 |
| missing | 0 | — |

Cross-cutting gap found by all three reviewers: facts that are not in the case are stated as case facts. This covers 10 plants, 120 lines, 18 XP/Profibus lines, flat networks, OEM tunnels and the skills gap (PoV p.1–2, p.6; slide 2).
