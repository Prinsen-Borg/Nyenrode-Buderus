# 02 · Governance and risk, mapped onto the roadmap (step 2), round 2

Sources: as in round 1 (`materials/group-drafts/governance-voorstel-uitrol.md`, `risicoanalyse-it-ot-governance.md`, risk slide v2, `wijzigingen-v3-governance.md`, `context/glossary.md`), plus the round-2 changes C5, C6, C7, C8, C11, C15, C16, C17. Calibrated to `01-roadmap.md` §R2. COBIT 2019 objective names checked against reproductions of the ISACA core model (`sync/round-2-source-check.md`). The round-1 version is in `sync/round-1/02-governance-risk.md`.

## 2.1 Governance bodies and mandates

| Body / role | Mandate | Cannot |
|---|---|---|
| **Raad van Bestuur** (board) | Sets goals, the OT risk appetite and the investment frame; **releases each funding tranche**; decides on group-wide scaling at the batch gates; **as management body accountable for the NIS2 risk-management measures** (approves, oversees, follows training) | Delegate or overrule local safety and continuity decisions; delegate its NIS2 accountability |
| **Digital Operations Steering Group** (Operations, **Sales**, Finance, CIO/Group IT, OT/Engineering, CISO/privacy, business owners, plant representatives; proposed chair COO, CIO vice-chair; final at set-up in January) | Prioritises use cases within the frame; tracks value, risk, capacity, dependencies; **assesses gate evidence and advises the board**; monthly | Override a plant stop or a security block |
| **Sales** (new, C6) | **Owner of the volume and revenue side of the business case**: confirms before each gate how much extra output can be sold (the sellable share), and owns the volume plan behind the output lever | Accept residual OT risk; release a tranche |
| **Architecture & Security Board** | Owns group standards (platform, integration, OT segmentation, remote access, IT→OT transfer chain); rules on time-bound exceptions after the CISO confirms residual risk is within appetite | Approve an exception requested by one of its own members alone; approve residual risk above appetite |
| **Business / use-case owner** (Operations) | Accountable for outcome, process change, adoption and realised cost benefits (maintenance, scrap, energy) | Accept residual risk on behalf of plant or board |
| **CFO / Finance** | Validates business case, measurement method and realised benefits before each gate | – |
| **CIO / Group IT** | Owns group architecture, platform services, integration standards, MES group template, Maximo integration | Run local MES instances (plant does) |
| **OT / Engineering** | Machine and sensor integration, OT safety, test and change sign-off, legacy inventory and isolation, OT change control for anything entering OT; can pause a test | – |
| **Plant manager** | Own go/no-go before every test or roll-out with production impact; can pause at once; leads local incident response with OT | Be overruled by any central decision on safety or continuity |
| **CISO / security and privacy** | Sets security and privacy requirements; blocks a roll-out above risk appetite; owns the incident process and NIS2 reporting; privacy check before cloud exchange | – |
| **SAFe ART "Digital Operations"** | Delivers the approved roadmap in PIs; quarterly PI planning with the plants | Take investment or risk decisions; accept residual risk |

In prose (the paper has no RACI after C3): the board funds and owns the risk appetite; the Steering Group advises; Sales owns the volume; the business owner owns cost benefits and adoption; Finance validates; Group IT builds the platform; OT/Engineering connects and changes OT; the plant manager decides locally; the CISO can block and owns incidents and NIS2 reporting.

## 2.2 Bodies and decisions on the roadmap

| | 2027 · Fundament & bewijzen | Poort 1 (Dec 2027) | 2028 · Opschalen & standaardiseren | Poort 2 (Dec 2028) | 2029 · Optimaliseren & uitbreiden |
|---|---|---|---|---|---|
| Board | Releases **tranche 1** (incl. the security baseline) on 16 Dec 2026; sets OT risk appetite and confirms its NIS2 role (Jan 2027); joins the tabletop (Q3) | **Decides** tranche 2 | Quarterly report | **Decides** tranche 3 | Decides the post-2029 portfolio |
| Steering Group | Installed Jan 2027 with Sales; backlog, G0 | **Advises** on the evidence in §2.7 | Steers per batch | **Advises** | Value-driven portfolio |
| Architecture & Security Board | Sets IDMZ, remote-access, edge and IT→OT transfer standards (Q1); accepts 10 IDMZs | Confirms the baseline exit criteria | Rules on exceptions per plant | Approves legacy migration design | Continuous monitoring review |
| Plant manager | Signs the XP isolation plan; go/no-go per test in batch 1 (G2) | Confirms readiness of next plants | Go/no-go per plant and line | Confirms legacy readiness | Go/no-go **per legacy line** |
| Sales | Volume plan 2028 | **Confirms sellable share** for 2028 | Tracks sold extra volume | Confirms volume plan 2029 | – |
| ART | First PI planning Q1 2027; platform team builds the runway | Demo of measured results | PI every quarter | Demo | Continuous improvement |

## 2.3 Benefit ownership (C6)

| Lever (full run-rate, € mln/yr) | Owner | Validates | Critical dependency |
|---|---|---|---|
| Extra sellable output, 43,4 | **Sales** (volume and revenue), with Operations (capacity) | Finance | **Sales must be able to sell the extra volume.** Extra capacity and availability only pay back if the volume is sold. At 25% instead of 60% sellable the payback goes from 2,9 to 4,5 years; at 0% the investment does not pay back (model V7) |
| Maintenance cost, 4,0 | Business owner maintenance (Operations) | Finance | Maximo link and work-order uptake |
| Scrap cost, 8,0 | Quality manager (Operations) | Finance | AI precision, operator acceptance |
| Energy cost, 2,4 | Operations with facility management | Finance | Sub-metering (2028) |

*Reading taken (C6):* "owner" means owner of the growth-related benefits (the output lever), not of the whole business case. Nothing in the repo suggests another meaning; logged as OI-R2-05 for confirmation.

## 2.4 Escalation lines

| Situation | First action | Escalation |
|---|---|---|
| Local threat to safety, quality or continuity | Plant manager pauses; OT investigates | COO/Operations and CIO; CISO for security |
| Security risk above appetite | CISO blocks and documents residual risk | Steering Group (remedy); board if risk appetite must change |
| Deviation from an architecture standard | No production roll-out until ruled | Architecture & Security Board |
| Deviation in benefits, budget or gate criteria | Business owner, Sales and Finance update forecast | Steering Group; outside tranche → board. Open: tolerance threshold (proposal > 10% of the tranche) |
| **OT security incident** (C7) | Plant manager and OT contain locally (isolate the cell or plant, switch to manual or safe state); CISO opens the incident | CISO informs COO and CIO at once; **NIS2: early warning to the CSIRT within 24 h, notification within 72 h, final report within one month**; the board is informed of every significant incident; Steering Group coordinates recovery |

A plant that cannot meet a baseline step in time (for example XP isolation in 2027) may defer only with a **signed, time-limited risk acceptance** (maximum six months) with compensating controls, approved by the CISO; security disputes go through the Steering Group to the board, continuity disputes through the COO (joint statement round 1; C16).

## 2.5 RACI (working document, not in the paper)

Kept here as a working document (C3). One column added for Sales.

| Activity | Board | SG | A&SB | Group IT | Business owner | **Sales** | Plant mgmt | OT/Eng. | ART | CISO | Finance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Release tranche at a batch gate | **A** | R | C | C | C | C | C | C | I | C | C |
| Prioritise use cases (G0) | I | **A** | I | C | C | C | C | C | R | C | C |
| Business case and measurement method | I | C | – | C | C | C | – | C | C | – | **A/R** |
| Volume plan and sellable share | I | C | – | – | C | **A/R** | C | – | – | – | C |
| Realise cost benefits, adoption, process change | – | C | – | – | **A** | – | R | C | R | – | C |
| Group architecture, platform, standards | I | C | R | **A** | – | – | C | C | R | C | – |
| Exception to a standard | – | I | **A** | C | C | – | C | C | I | R | – |
| OT segmentation, IDMZ, XP isolation per plant | – | I | C | R | – | – | C | **A** | R | C | – |
| Remote access (jump host, OEM access) | – | I | C | R | – | – | I | R | – | **A** | – |
| IT→OT transfer (models, patches) under OT change control | – | – | C | R | – | – | C | **A** | R | C | – |
| OT incident response and recovery | I | I | – | C | – | – | R | R | – | **A** | – |
| NIS2 measures and reporting | **A** (approves) | I | C | R | – | – | C | C | – | R | – |
| Go/no-go for test or go-live in a plant | I | I | – | C | C | – | **A/R** | C | I | C | – |
| Build and run use cases | – | I | – | C | C | – | C | C | **A/R** | C | – |
| Skills programme and champions | I | C | – | R | C | – | **A (per plant)** | R | C | C | – |

## 2.6 Risks and measures, mapped to track, phase and COBIT 2019 (C7, C11, C15, C16, C17)

COBIT 2019 objectives are named, with what they mean for Buderus in one line in §2.10. Codes stay in brackets.

| # | Topic | Risk | Measure | Track · phase | COBIT 2019 | Owner |
|---|---|---|---|---|---|---|
| 1 | **Network segmentation** | Flat plant networks; attack spreads from office to line (P1) | Passive OT monitoring in all plants (2027); IDMZ in all 10 plants (2027); zones and conduits per line just before connection (IEC 62443); only necessary flows | 03 · 2027 baseline, 2028 per line | Managed Security (APO13), Managed Security Services (DSS05), Managed Configuration (BAI10) | OT/Engineering (A), CISO |
| 2 | **Remote access** | OEM tunnels without oversight (P1) | Central redundant jump host (group DMZ), access firewall per plant from Q2 2027, MFA, personal time-bound accounts, session recording; tested with each supplier **before** tunnels close; tunnels off by default until then; break-glass with two people (R2.6 of 01) | 03 · 2027 (all plants) | Managed Vendors (APO10), Managed Security (APO13), Managed Security Services (DSS05) | CISO |
| 3 | **Machine/sensor integration** | A coupling disturbs control; legacy hard to connect (P4) | Inventory and OT assessment before connecting; read-only via edge; test per zone; legacy last via read-only gateway | 02/03 · every batch | Managed Requirements Definition (BAI02), Managed Solutions Identification and Build (BAI03), Managed Configuration (BAI10) | OT/Engineering |
| 4 | **Patch and change management; XP** | XP/7 and old PLCs unpatched; a patch stops a line (P4) | **Cell isolation of the 18 XP lines in 2027**; OT change procedure, maintenance windows, tested fallback; migration in 2029 | 03 · 2027 isolation, 2029 migration | Managed IT Changes (BAI06), Managed Configuration (BAI10), Managed Operations (DSS01) | OT/Engineering |
| 5 | **Supplier dependency** | Lock-in to one platform or OEM (P7) | Exit, data-export, support and lifecycle criteria in the platform review; OPC UA, MQTT; own data model | 02 · Q1 2027 | Managed Vendors (APO10), Managed Risk (APO12) | CIO |
| 6 | **Data integrity** | Wrong or manipulated data → wrong advice (P6) | Provenance, time stamps, quality rules, lineage; model monitoring; alert precision as gate criterion | 02 · from 2027 | Managed Data (APO14), Managed Business Process Controls (DSS06), Managed System of Internal Control (MEA02) | CIO (data), business owner |
| 7 | **Production continuity** | Coupling, platform or network failure stops production (P2) | Control and MES local; edge buffers; continuity tests; go/no-go; stop criteria | 02/03/04 · every batch | Ensured Risk Optimization (EDM03), Managed Operations (DSS01), Managed Continuity (DSS04) | Plant manager |
| 8 | **Privacy** | Personal data in telemetry, logs or camera images | Privacy check before any cloud exchange (release condition); minimisation, role-based access, retention | 03 · before platform go-live | Managed Data (APO14), Managed Compliance With External Requirements (MEA03) | CISO / privacy |
| 9 | AI action | Wrong advice, over-reliance, or an automatic action that disturbs the line | Autonomy table §2.8: advise by default; category B only as a fixed PLC function with hard limits and fail-safe, one write conduit per line, three binding approvals (safety, OT change, CISO) | 01/04 · all phases | Ensured Risk Optimization (EDM03), Managed IT Changes (BAI06), Managed Business Process Controls (DSS06) | Business owner; OT for category B |
| 10 | Value and volume | Benefits not provable, or **extra output not sold** (P3) | Next tranche only after value proof; **Sales owns and confirms the sellable share**; Finance validates; 0% and 25% sellable scenarios in the model | 04 · gates | Ensured Benefits Delivery (EDM02), Managed Portfolio (APO05) | **Sales** (volume), CFO |
| 11 | Skills and adoption | Too few OT/IT and data skills (case fact) | Champions per plant, learning paths, operators in product teams | 05 · all phases | Managed Human Resources (APO07), Managed Organizational Change (BAI05) | Plant manager, CIO |
| 12 | **OT incident and recovery** (C7) | Ransomware or a faulty change stops lines; no tested way back | Offline PLC/HMI/SCADA configuration backups with tested restore; RTO/RPO per line class (§2.9); incident process with roles and escalation; tabletop with plant management and the board before poort 1 | 03/04 · 2027, then yearly | **Managed Service Requests and Incidents (DSS02)** for incident handling; **Managed Continuity (DSS04)** for recovery | CISO (incident), plant manager (recovery) |
| 13 | **NIS2 compliance** (C15) | The Cbw applies since 15 Aug 2026 without transition; Buderus is likely an "important entity"; missing measures or late reporting; personal accountability of the board | Board accepts the duties now; precautionary registration (Jan 2027); legal check of the category (Q1); Art. 21 measures mapped to rows 1, 2, 4, 5, 12, 14; 24 h / 72 h / one-month reporting; board approval and training | 04 · from Jan 2027, then yearly | Ensured Governance Framework Setting and Maintenance (EDM01), Managed Compliance With External Requirements (MEA03) | Board (accountable), CISO |
| 14 | **IT→OT flows** (C17) | A model or patch pushed into OT is tampered with, untested or cannot be undone | Control chain: signing and integrity check → off-line staging and test on a rig per line class → approval under OT change control → transfer only through the IDMZ (edge pulls, no push from cloud) → rollback to the previous version | 02/03 · from the first model in 2027 | Managed IT Changes (BAI06), Managed IT Change Acceptance and Transitioning (BAI07), Managed Security Services (DSS05) | OT/Engineering (A), CISO |
| 15 | **Delivery capacity 2027** (new, from C1) | The baseline year asks IDMZs in 10 plants, 18 XP cells and monitoring at once; OT engineers and suppliers are the bottleneck | Plan per plant in maintenance windows; partner capacity contracted in Q1; time-limited risk acceptance where a plant cannot make it; batch 1 go-live only after its own baseline | 03/04 · 2027 | Managed Portfolio (APO05), Managed Projects (BAI11) | CIO, OT/Engineering |

Coverage check: segmentation (1), remote access (2), machine/sensor integration (3), patch and change (4), supplier dependency (5), data integrity (6), production continuity (7, 12), privacy (8). Incident response and recovery (12) and NIS2 (13) are new.

### Priority

P1 cyber attack via the OT/IT boundary (rows 1, 2, 12) · P2 production stop by a coupling or change (7, 14) · P3 benefits not provable or volume not sold (10) · P4 legacy not safely connectable (3, 4) · P5 skills and adoption (11) · P6 unreliable data or AI action (6, 9) · P7 supplier dependency (5). NIS2 (13) and delivery capacity (15) are programme risks next to the priority list.

## 2.7 Gates: criteria, targets, who decides, outcomes (C5, decision 3)

Generated from `model_v7.py` (`GATES`, `OUTCOMES`); the targets are group proposals (*aanname*) for the board to adopt.

| | Poort 1 · December 2027 · releases tranche 2 (€ 24,4 mln) | Poort 2 · December 2028 · releases tranche 3 (€ 9,8 mln) |
|---|---|---|
| **Waarde** (Finance validates, Sales confirms volume) | OEE baseline with the group definition in all 10 plants · alert precision ≥ 70% over ≥ 3 months (batch 1) · ≥ 60% of confirmed alerts become a Maximo work order · OEE batch-1 lines ≥ +1 point · Sales confirms the 2028 volume plan with ≥ 50% sellable | OEE batch-1 lines ≥ +2 points, batch-2 lines ≥ +1 · realised 2028 benefits ≥ 80% of plan · AI quality alerts ≥ 90% correct · Sales confirms the 2029 volume plan |
| **Risico** (CISO and OT assess) | No OT incident caused by the programme, shown by OT monitoring in all 10 plants · 18 XP lines isolated or a signed time-limited risk acceptance · IDMZ live in all 10 plants; OEM tunnels closed where the jump host is tested · PLC restore tested on ≥ 95% of batch-1 lines within RTO; tabletop held · open exceptions within appetite with end dates; NIS2 improvement plan adopted | No programme-caused OT incident · IEC 62443 target security level (SL-T) met in the zones of all live plants; pen test per plant · OEM tunnels closed in all plants · restore tested on all live lines · legacy migration design approved |
| **Gereedheid** (plant manager) | Per next plant: OT baseline, IDMZ accepted by the A&SB, champion appointed · maintenance windows planned; Maximo link available · ≥ 80% of batch-1 crews trained · go/no-go of each plant manager | Gateway design per legacy line tested · legacy crews trained · go/no-go per legacy line |
| **Who decides** | Steering Group advises; **board decides the tranche**; plant manager go/no-go per plant; CISO can block | same |

| Outcome | When | What happens |
|---|---|---|
| **Opschalen** | All three criteria met | The board releases the next tranche; the next batch starts |
| **Doorgaan** | Current batch on track, evidence incomplete | Current batch continues; no new tranche; re-assessment within three months |
| **Aanpassen** | One criterion missed, cause known | Scope or design adjusted; new proposal to the board; tranche stays closed |
| **Stoppen** | Value or risk structurally missed | No new tranche; running batches stay live; spent tranches are sunk; the security baseline stays |

G0–G3 per use case run inside each batch, as in round 1 (G0 selection, G1 design and investment, G2 plant ready and test, G3 value proof).

## 2.8 How far the AI goes (C8): one table, used identically in paper, deck and architecture

**Principle.** AI advises and a person decides and acts (category A), unless an action is moved to category B on purpose. In category B the AI never writes into the PLC itself. OT/Engineering builds the action into the PLC as a fixed function with hard limits; the AI only sends one release signal (for example "reject" or "switch off") over one dedicated write conduit per line: from the edge through the cell firewall to that PLC, with an allow-list of at most a few tags, a rate limit, and models signed twice (platform and OT). The PLC checks every signal against its limits. On a lost signal, a value outside the limits or an alarm it ignores the signal and runs on its local setting (fail-safe). Category B is allowed only when the action is reversible, never touches safety systems (SIS), and has proven itself in category A for at least three months with the agreed precision. It always falls under OT change control with the chain in row 14 / §3.9.

**Who moves a use case, and where.** The business owner requests. Three binding approvals are needed, each of which can refuse: the safety officer (safety), the OT change board (change) and the CISO (security), as in decision 4. Then the **plant manager decides per line at G2** of that use case (G2 = the line is ready and the use case goes into production there; G0 selection, G1 design and investment, G3 value proof). Recorded in the central register. The plant manager or the CISO can move a use case back to category A at any time; the PLC function is then switched off.

| AI action | Category now | Who decides and acts | Can move to B? |
|---|---|---|---|
| Voorspellend onderhoud: failure risk per machine | **A · advises** | Maintenance planner confirms or rejects; a confirmed alert becomes a Maximo work order; the technician executes in a planned window | No: maintenance work is always done by people |
| Live OEE per line | **A · informs** | Shift lead and plant management act on it | No: no action of its own |
| AI-kwaliteitscontrole: reject a product | **A · advises** (2028) | Operator rejects, repairs or releases | **Yes**, from 2029 at the earliest: automatic reject gate via the PLC, per line at G2 |
| AI-energieoptimalisatie: switch standby and peaks | **A · advises** (2029) | Shift lead decides switching moments | **Yes**, only for climate, lighting and standby of non-production equipment; compressed air is a production utility and stays A; per line at G2 |
| Maintenance assistant (language model on manuals and history) | **A · informs** | Technician | No: never for control |
| New use cases (roadmap 2029) | **A · advises** by default | per use case | only through the route above |

## 2.9 OT incident response and recovery (C7)

| Element | Content |
|---|---|
| Backups | Offline (air-gapped) backups of PLC programs, HMI/SCADA projects and network configurations for every line; versioned; first all XP and batch-1 lines (2027), then each line before its go-live |
| Restore | Restore tested per line class at least yearly and before each go-live; restore test is a gate criterion |
| RTO / RPO per line class (proposal, *aanname*) | Bottleneck lines (critical): RTO 8 h, RPO 24 h · standard lines: RTO 24 h, RPO 7 days · legacy (XP) lines: RTO 48 h, RPO last approved configuration (spare hardware image kept) |
| Incident process | Detect (OT monitoring, SOC) → contain locally (plant manager and OT, isolate cell or plant) → CISO leads the incident → recover per RTO → lessons learned; escalation as in §2.4, NIS2 reporting by the CISO |
| Tabletop | Q3 2027, before poort 1, with plant management, OT, CISO and the board; scenario: ransomware via the office network in a plant without line segmentation; then yearly |
| Cost | Investment € 0,8 / 0,4 / 0,3 mln (2027–2029); run € 0,2–0,3 mln per year (model V7) |

## 2.10 NIS2 (C15)

| Item | Content | Label |
|---|---|---|
| In scope? | **Assumption: yes, as an "important entity".** NIS2 Annex II "Manufacturing" covers NACE C26–C30, including electrical equipment (C27) and machinery n.e.c. (C28, under which heat pumps are usually classed). Buderus is a large enterprise (well above 250 staff / € 50 mln turnover). Large Annex II entities are important entities (Art. 3(2)), with ex-post supervision. Caveat: boiler production alone (NACE C25.21) is not in Annex II, so the group needs a legal scope check. Being "in the energy sector" (case) does not make Buderus an Annex I energy entity: Annex I covers electricity, gas, oil, district heating and hydrogen operators, not equipment makers | aanname, with reasoning; bron N1–N3 |
| National implementation (NL) | The **Cyberbeveiligingswet (Cbw)** is in force since **15 August 2026** (Stb. 2026, 187 and 189); covered entities register with the NCSC | bron N4 |
| Obligations that matter here | **Art. 21** risk-management measures, including incident handling, business continuity (backup, disaster recovery, crisis management), supply-chain security, MFA → rows 1, 2, 4, 5, 12, 14 · **Art. 23** reporting: early warning within 24 h, notification within 72 h, final report within one month → §2.4 · **Art. 20** the management body approves the measures, oversees them, can be held liable, and follows training → board role in §2.1 and decision 4 | bron N1–N3 |
| Present duty (round 2c) | The Cbw has no transition period. If Buderus is in scope, the duties apply now. We therefore act as if they apply: the board accepts its duties in January 2027, Buderus registers as a precaution, the reporting process (24 h / 72 h / one month, to the CSIRT) runs from January, and the legal check in Q1 confirms the category (important or essential). Measures that are already in the 2027 baseline count as Art. 21 measures | own reading; bron N4 |
| Board's own role | Accepts its duties and approves the measures (January 2027 with the risk appetite), receives the yearly status, follows training (budgeted), and is informed of every significant incident | own reading of Art. 20 |

Sources N1–N4 are added to `context/sources.md`.

## 2.11 COBIT 2019 in plain language (C11)

Names checked in `sync/round-2-source-check.md`. Incident handling (DSS02) and continuity/recovery (DSS04) are separate objectives and are mapped separately.

| Objective (code) | What it means for Buderus |
|---|---|
| Ensured Governance Framework Setting and Maintenance (EDM01) | The board sets up and owns this governance, including its NIS2 duty |
| Ensured Benefits Delivery (EDM02) | Money is released only when the previous batch proves its value |
| Ensured Risk Optimization (EDM03) | The board sets the OT risk appetite; safety and continuity come first |
| Managed Portfolio (APO05) | The Steering Group chooses and orders the use cases and watches capacity |
| Managed Human Resources (APO07) | The right OT/IT, data and AI skills, champions and career paths |
| Managed Vendors (APO10) | Suppliers and OEMs work under contracts, access rules and exit terms |
| Managed Risk (APO12) | One register of risks with owners, reviewed monthly |
| Managed Security (APO13) | One security standard for all plants, set by the CISO |
| Managed Data (APO14) | One data model and OEE definition, data quality, privacy |
| Managed Requirements Definition (BAI02) | No line is connected before its OT requirements are known |
| Managed Solutions Identification and Build (BAI03) | Use cases are built and tested in product teams |
| Managed Organizational Change (BAI05) | Adoption on the floor is planned and measured per batch |
| Managed IT Changes (BAI06) | Every change in OT goes through OT change control with a way back |
| Managed IT Change Acceptance and Transitioning (BAI07) | Models and patches are staged and tested off-line before they enter OT |
| Managed Configuration (BAI10) | We know every asset, connection and configuration (asset inventory) |
| Managed Projects (BAI11) | The 2027 baseline is planned per plant against real capacity |
| Managed Operations (DSS01) | Daily operations stay stable during roll-out |
| Managed Service Requests and Incidents (DSS02) | An OT incident is detected, contained and escalated by a fixed process |
| Managed Continuity (DSS04) | Lines can be restored within the agreed RTO from tested offline backups |
| Managed Security Services (DSS05) | IDMZ, jump host, monitoring and SOC work every day |
| Managed Business Process Controls (DSS06) | A person checks AI advice before it becomes an action |
| Managed System of Internal Control (MEA02) | Data quality and model accuracy are checked |
| Managed Compliance With External Requirements (MEA03) | NIS2 (Cbw) and privacy (AVG) obligations are met and shown |

## 2.12 Exposure windows per plant and year (C16)

Risk #1 (cyber attack via the OT/IT boundary), rated likelihood × impact at the end of each period. Plant groups follow the batches; which plants hold the 18 XP lines is not known yet (group input, to be confirmed by the OT baseline).

| Plant group | Dec 2026 | End Q3 2027 | End 2027 | End 2028 | End 2029 |
|---|---|---|---|---|---|
| Batch 1 (pilot + 2) | high / high | medium / high: monitoring live, XP cells isolated, IDMZ live, tunnels closed after jump-host test, batch-1 lines segmented | **low / high** | low / high | **low / medium** |
| Volgende batches (7) | high / high | **high / high → medium**: monitoring live and XP cells isolated, but IDMZ and tunnel closure still in progress | **medium / high**: IDMZ live, tunnels closed, monitoring; lines still flat inside the plant until their segmentation in 2028 | low / high | **low / medium** |
| 18 XP lines (wherever they are) | high / high | **medium / high**: isolated in a cell, no remote access | medium / high | medium / high | **low / medium** after migration; XP stays unpatchable until replaced |

**No plant carries the high/high rating after 2027**, on two conditions: the IDMZs of the seven batch-2 plants are live by Q4 2027 (paid from tranche 1), and every XP cell is isolated in 2027. Where a plant cannot isolate an XP line in time (maintenance window, supplier), it signs a time-limited risk acceptance (maximum six months, end date before poort 1 + 6 months) with compensating controls: monitoring alerts on that cell, remote access to the cell off, USB ports blocked, offline backup and spare image ready. Segmentation first lowers mainly the likelihood. Round 3 (group comment on the PoV, 8 December 2026): the impact drops to "medium" by end 2029, once the mitigating measures are realised: zones per line (2028), recovery tested within the recovery time, and the XP lines migrated (2029). Until then impact stays "high"; that is why incident response and recovery (§2.9) is part of the baseline. Isolated (2027) and migrated (2029) are kept apart.

## 2.13 Conflicts found in this step

Round-1 conflicts are in `sync/round-1/02-governance-risk.md` §2.6 and stay resolved. New in round 2:

| Conflict | Rule | Result |
|---|---|---|
| Round 1 put incident handling and continuity both under DSS04 | C7: separate objectives | DSS02 for incident handling, DSS04 for recovery |
| Risk slide v2 maps supplier dependency to APO05 | Weak pick (reviewer C) | Supplier dependency: APO10, APO12; APO05 kept for the portfolio and capacity |
| Round 1 "AI adviseert, mensen beslissen" vs energy switching and automatic reject (reviewer B) | C8 | Two categories with a route between them (§2.8) |
| Round-1 decision 4 text has no board role on NIS2 or risk appetite | C15 | Decision 4 extended (see `besluiten.json`) |
