# 05 · People, talent and change (step 5), round 2

Round 2 (4 December 2026): effects of C1 on the timing of training and capacity, C6 (Sales) and C7 (tabletop). Round-1 version: `sync/round-1/05-people-talent.md`. Section 5.8 lists the changes; the rest is unchanged unless marked.

Covers R6 (IT/OT talent management), R7 (developing data, analytics, AI and OT/IT skills) and the change-management part of R11. Consistent with track 05 "Mensen & verandering" of the roadmap and decision 5. Sources: workpage §10 and §13, deck v2 slide 7, risk slide v2 (P5), glossary, McKinsey "Products and platforms" and "State of Organizations 2026" (in `literature/`).

## 5.1 Vision: what Buderus must be good at itself, and what it buys

Buderus does not need to become a software company. It needs to be able to **judge, run and safely change** data and AI use cases on its own lines.

| Build in-house (core) | Buy | Borrow (temporary, with knowledge transfer) |
|---|---|---|
| OT/IT integration and OT security per plant (knows the machines) | The platform, cloud and edge products | AI/ML specialists for the first models (partner, 2027–2028) |
| Data engineering and the common data model (one OEE definition) | Sensors, cameras, gateways, OT monitoring tooling | Platform implementation partner for the starter platform |
| Product ownership per use case (from Operations) | Standard training content (vendor academies) | OT security assessments (baseline in 10 plants) |
| Reading and judging AI advice on the floor (operators, maintenance) | | Interim release train engineer until an internal one is trained |

Rule of thumb from the Business Activity Model: what is **Specialized** (safe line control, OT security per plant) and **Distinct** (new AI use cases) needs own people; what is **Common** and **Adaptive** (platform, data collection, reporting) can be bought as a service.

## 5.2 Skills gap per role group

Scores are a first group estimate (aanname), to be measured in the skills inventory of 2027.

Label (C9): the skills gap itself is a **case fact** ("een duidelijke achterstand in data-, analytics-, AI- en OT/IT-integratieskills"); the size of the gap per role group is a group estimate.

| Role group | Must be able to | Gap today | Approach |
|---|---|---|---|
| Operators | Understand alerts, know their limits, report false alerts, know when human judgement leads | Large: no digital alerts today | Co-design in batch 1; floor training per batch; feedback button |
| Maintenance | Plan on condition, judge AI advice, work with Maximo work orders from advice | Large | Training at the pilot plant; peer coaching by pilot technicians |
| Engineering / OT | Industrial protocols, segmentation, gateways, safe changes, legacy isolation | Medium: strong on machines, weak on IT security | Mixed OT/IT teams; rotation between plants and Group IT; IEC 62443 certification for key staff |
| Group IT | OT constraints, industrial data, edge, availability-first thinking | Medium | Rotation into plants; platform team pairs with OT |
| Data / AI | Data quality, ISA-95 context, MLOps, drift, fallback procedures | Large: no central AI team | Hire a core team (≈ 15 FTE in the run budget) + partner with transfer |
| Security | OT security, IEC 62443, remote access, supplier access | Medium | OT security lead under the CISO; SOC extended to OT |
| Plant management | Steer on value, own go/no-go, lead adoption, lead local incident response | Small to medium | Leadership programme tied to the gates; tabletop exercise (Q3 2027) |
| Board | Own the OT risk appetite and NIS2 duty; decide on incidents with group impact | Unknown | NIS2 board training (2027, then yearly); tabletop (Q3 2027) |
| Sales | Plan and sell the extra volume; confirm the sellable share at each gate | Not assessed | Volume plan in the Steering Group; no training budget assumed |

## 5.3 Operating model: a central team plus plant capability

- **Central:** data and AI team and platform teams in the ART "Digital Operations" (Group IT); OT security lead (CISO); value office (Finance).
- **Per plant:** one **digital champion** (0,5 FTE), a named OT engineer for integration, and the plant manager as business owner of adoption. Champions meet in a community every PI.
- **Talent management:** OT/IT career path (technician → OT/IT integrator → platform engineer), rotation between plants and Group IT, internal certification tied to the gates, retention through visible roles in the ART. Recruiting focuses on data engineering and OT security, where the labour market is tight.

## 5.4 Learning approach per phase

| | 2027 · Fundament & bewijzen | 2028 · Opschalen & standaardiseren | 2029 · Optimaliseren & uitbreiden |
|---|---|---|---|
| Roadmap cell | Kennisinventarisatie & ambassadeurs · operators ontwerpen mee • tabletop-oefening | Training & kennisdeling · adoptie per batch | Kennis en vaardigheden opbouwen · nieuwe werkwijze verankeren |
| What happens | Skills inventory in all 10 plants; 10 champions appointed; **OT engineers of all plants trained on the baseline (monitoring, XP isolation, restore) in H1**; operators and technicians of batch 1 co-design alerts and dashboards **and are trained before go-live in Q3**; tabletop with plant management and the board (Q3); first OT/IT rotations | Training per batch before go-live (floor, maintenance, OT); pilot plant trains the next plants (peer-to-peer); data academy starts | Legacy-line crews trained; learning moves into normal HR cycles; certification; measure whether teams run use cases themselves |
| Gate evidence | Batch-1 crews trained; adoption measured | Adoption per plant ≥ target before go/no-go | – |

Success is not training hours but whether teams can **assess, run and safely change** use cases themselves.

## 5.5 Change management (R11)

The case names the main resistance: reluctance towards changes that could affect production continuity. The advice answers it directly:

1. **Continuity is designed in, not promised.** Control stays local, the edge buffers, MES runs locally, and the plant manager has a go/no-go no central decision overrides. This is the strongest change argument for the floor.
2. **Operators and technicians co-design before the build**, not at roll-out (roadmap 2027).
3. **Make visible which decisions AI supports and which stay with people.** AI advises; the technician decides; false alerts are reported and fed back.
4. **Peer-to-peer:** the pilot plant tells its story to the next plants; champions carry it.
5. **Show results on the floor:** one OEE cockpit per line.
6. **Adoption per batch is a gate criterion**, not an afterthought.

What changes in the process (impact analysis in the PoV): from fixed-interval and breakdown maintenance to condition-based; from paper logs, Access and CSV to automatic data via edge; from OEM tunnels to one managed access point; from each plant its own way to one group maintenance process, executed locally.

## 5.6 Capacity and cost (feeds V6)

Target group (aanname): ≈ 3.000 staff in production, maintenance and engineering across 10 plants (scale check: Bosch Home Comfort ≈ 13.800 staff on ≈ € 4,4 mld sales, bron S1, so ≈ 6.000 staff at € 2 mld, about half on the floor).

| Item | Amount | In V6 |
|---|---|---|
| Training per batch (≈ 3.000 staff, ≈ € 1.000 per person incl. time) | € 3,0 mln | investment "Mensen en verandering" |
| Ambassadors, co-design, skills inventory, data academy set-up | € 1,5 mln | same |
| Leadership programme and programme management for change | € 1,5 mln | same |
| **Total people investment** | **€ 6,0 mln** (2,0 / 2,5 / 1,5) | V5 had € 3,0 mln |
| Digital champions, 10 × 0,5 FTE | € 0,5 mln per year | run |
| Ongoing learning after 2029 | € 0,5 mln per year | run, from 2030 |
| Central data and AI team (≈ 15 FTE) | inside "Data- en AI-team" € 2,5 mln per year | run (V5) |

Result: matches the V6 lines entered in step 4. **No change to V6 needed.**

## 5.7 Open items

- Champion at 0,5 FTE may be too little in the go-live year of each plant (proposal: 1,0 FTE for six months, within the people budget).
- Works council (OR) consultation is likely needed for monitoring data that relates to individual operators (link to the privacy check). Not in the case; flag for the group.

## 5.8 Round-2 changes (C1, C6, C7)

| Change | Effect on people and capacity | Cost |
|---|---|---|
| C1: 2027 baseline year | OT engineers of all 10 plants are busy with the baseline in H1 2027 (monitoring, XP isolation, IDMZ, backups), not only the batch-1 plants. Batch-1 floor training moves from Q2 to Q3, just before go-live. Training for the next batches stays "per batch before go-live", now Q2–Q4 2028. **Capacity risk:** 2027 asks OT engineering in every plant at once (risk 15 in 02). Mitigation: partner capacity for OT security contracted in Q1 (borrow column of 5.1), work in maintenance windows, time-limited risk acceptance where a plant cannot make it | Within the € 6,0 mln people budget (phasing 2,0 / 2,5 / 1,5 unchanged); partner capacity is in the baseline cost lines of V7 |
| C6: Sales | Sales joins the Steering Group and owns the volume plan; no training need assumed | none |
| C7: tabletop and incident roles | Plant managers, OT on-call engineers, the CISO's team and the board rehearse the OT incident process in Q3 2027, then yearly | In the IR lines of V7 (€ 0,8 mln investment 2027; € 0,2–0,3 mln run) |
| C15: NIS2 board training | Board training on NIS2 duties in 2027, then yearly | In the NIS2 line of V7 |

Result: the people investment stays € 6,0 mln (2,0 / 2,5 / 1,5); champions € 0,5 mln/yr; no change to V7 from this step. Open (unchanged): champion at 0,5 FTE in the go-live year; works council consultation (OI-14).
