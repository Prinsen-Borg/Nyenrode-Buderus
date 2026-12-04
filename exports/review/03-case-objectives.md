# 03 · Case objectives scorecard, round 2

Each requirement from the export prompt (R1–R15) and the central question, checked against the round-2 Point of View (`exports/buderus-point-of-view.pdf`, body 8 pages, appendix A–I) and board deck (`exports/buderus-board-deck.pdf`, 10 slides). Round 1 is in `exports/round-1/review/03-case-objectives.md`.

**Reviewers:** **A** IT strategy professor · **B** IT/OT enterprise architect · **C** OT cyber lead. Full texts and the joint statement: `02-agent-review.md`.

**Status:** **met** = covered, no reviewer disputes it · **partly** = covered, but a reviewer found a substantive gap · **missing** = not covered. The status is the editor's judgement after the discussion round. **Movement:** ↑ better status, ↓ worse status, = same status (the text says whether the gap got smaller or larger). The deliverables were **not** changed in response to the reviews.

| ID | Requirement | PoV | Deck | Round 1 | Round 2 | Movement | Evidence now | Remaining gap (reviewer) |
|---|---|---|---|---|---|---|---|---|
| CQ | Central question: IT/OT governance so that data, AI and IoT become structural, with grip on safety, continuity and scalability | Thesis, §1–§8 | 1, 2, 10 | met | met | = | One board choice, five decisions; continuity now backed by the security-baseline year and an incident-response block | Isolation authority and RPO missing (C) |
| R1 | Updated business case based on the pilot results | §2, App. G, H | 3 | partly | partly | = (gap moved) | V7: € 55,3 mln, 2,9 jaar, NPV5 € 66,6 mln; voorzichtig 3,9 jaar; 0% / 25% sellable; downside; stop cost; assumption register | Headline rests on raised assumptions (A-N1, all three); OEE excludes planned downtime (B-N4); 47% margin not derivable (A-N3); € 7,6 mln baseline not traceable (A, C-N13) |
| R2 | Governance between Operations, Business, Finance, IT and OT | §3, Fig. 2 | 5 | partly | met | ↑ | Sales in the Steering Group and owner of the volume benefit; SG advises, board funds, A&SB, CISO block | Sales "confirms" but has no budget commitment (A-N8) |
| R3 | Decision-making, mandates and escalation lines | §3, App. E | 5 | partly | partly | = (gap smaller) | Numeric gate criteria and four gate outcomes (closed); six-month risk acceptances | Plant veto unbounded in the decision text; no named authority to isolate a plant (C-N3); acceptance signatory and renewal rule (C-N10) |
| R4 | Edge/cloud/hybrid choice and IoT/data/AI platform | §5, Fig. 3 | 7 | met | partly | ↓ | Hybrid, federated, IDMZ in all plants by end 2027, one AI autonomy table, signed IT→OT chain | Category B writes to the PLC without a designed conduit (B-N2, high); data volume and lock-in below the protocol layer (B) |
| R5 | Roles of Group IT, plant management, engineering/OT, agile teams, security | §3, §7 | 5, 8 | met | met | = | Roles in prose (RACI removed from the paper, kept in the sync files) | Incident command: plant manager and CISO both "lead" (C) |
| R6 | IT/OT talent management | §7 | 8 | met | met | = | Build/buy/borrow, career path, rotation | — |
| R7 | Skills development (data, analytics, AI, OT/IT) | §7 | 8 | partly | met | ↑ | The skills gap is now labelled a case fact; the reviewers got the full case text and agree | — |
| R8 | Cyber, privacy, OT and third-party risks | §4, App. F | 6 | partly | partly | = (gap smaller) | Security baseline in all ten plants in 2027; IR/recovery; NIS2 row; exposure table per plant group; jump-host order; IT→OT chain | XP drops to "laag" on a read-only gateway (B-N7, C-N1); NIS2 framed as future project (C-N2); jump host in February before seven IDMZs (C-N4); supplier compromise (C-N8); works council (A, C) |
| R9 | Measures linked to COBIT 2019 | §4, App. D | 6 | partly | partly | = (gap smaller) | Names in plain language with meaning; DSS02, DSS04, EDM01 added | No owner, practice or metric per objective, although the §4 title promises an owner (A-N10, C) |
| R10 | Business Model & AI Canvas, BAM, Gartner top 3 | App. A–C | 4 | partly | partly | = | Top 3 decided (Physical AI, AI Security Platforms, DSLM); Gartner names confirmed through the press release | Physical AI a stretch; trends drive no decision; Gartner still shares slide 4 with use-case value (A) |
| R11 | PoV with business case, process/OT impact and change management | Whole paper; §6, §7 | 4, 10 | partly | partly | = (gap moved) | 8-page body with alternatives in §1; process/OT impact in §6; draft text "open voor de groep" removed | No process/OT impact slide in the deck (A); residue: "versie 6/7", "C1", repository path, "bron V-n" codes (A-N6, B-N11) |
| R12 | Max. five board decisions | Decisions box | 1, 10 | met | met | = | Five decisions, word-for-word identical (string check; A checked by hand) | Decision 4 NIS2 wording vs *aanname* tag (A-N7; joint wording proposed); slide 10 repetition (B) |
| R13 | Core tension: group standards vs plant-specific OT limits | Thesis, §5, App. B | 2, 7 | met | met | = | One cut: shared = standard, must-keep-running = local | — |
| R14 | SAFe and chain integration | §8, §6 | 4, 9 | partly | partly | = (gap moved) | Maximo link in H1 2027; runway one batch ahead for IDMZs | Pilot plant has no Maximo, so a gate-1 criterion cannot be measured there (B-N1, high); MES template just in time (B-N8); no portfolio level (A) |
| R15 | CFO lens: investment, payback, risk | §2, App. G | 3 | met | partly | ↓ | Full sensitivity table incl. voorzichtig, 0% sellable and downside; stop cost € 23,2 mln | Headline 2,9 jaar not defensible as base (A-N1); gates not tied to the plan (A-N2); stop cost net and downside only in notes (A-N5) |

## Summary

| Status | Round 1 | Round 2 | IDs round 2 |
|---|---|---|---|
| met | 7 | 7 | CQ, R2, R5, R6, R7, R12, R13 |
| partly | 9 | 9 | R1, R3, R4, R8, R9, R10, R11, R14, R15 |
| missing | 0 | 0 | — |

**Movement.** Two objectives moved up (R2 Sales in governance, R7 skills gap as case fact) and two moved down (R4 because of the undesigned category-B write path, R15 because the headline payback now rests on raised assumptions). Inside the "partly" group the gaps got smaller for R3, R8 and R9: the round-1 findings on gate thresholds, risk sequencing, incident response and invented facts are closed. The reviewer scores rose from 6,0–6,5 to 7,0–7,5.

**Cross-cutting gap round 2.** The documents claim slightly more than the plan delivers: a payback on raised assumptions, an XP risk that drops without replacement, recovery "in all ten plants" tested only in batch 1, and a jump host before its IDMZ. All three reviewers say these are fixable in text and tables before 16 December, with no new strategy.
