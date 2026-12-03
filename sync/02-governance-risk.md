# 02 · Governance and risk, mapped onto the roadmap (step 2)

Sources: `materials/group-drafts/governance-voorstel-uitrol.md` (governance proposal, 29 Nov), `materials/group-drafts/risicoanalyse-it-ot-governance.md` (risk analysis, 29 Nov), `deliverables/presentation/v2-risico-slide.pptx` (risk slide v2, 1 Dec), `deliverables/presentation/wijzigingen-v3-governance.md` (planned deck changes, 3 Dec), `context/glossary.md` (COBIT 2019 objective names). Calibrated to `sync/01-roadmap.md`; nothing here changes the roadmap.

## 2.1 Governance bodies and mandates (unchanged from the proposal)

| Body / role | Mandate | Cannot |
|---|---|---|
| **Raad van Bestuur** (board) | Sets goals, risk appetite and investment frame; **releases each funding tranche** and decides on group-wide scaling at the batch gates | Delegate or overrule local safety and continuity decisions |
| **Digital Operations Steering Group** (Operations, Finance, CIO/Group IT, OT/Engineering, CISO/privacy, business owners, plant representatives; proposed chair COO, CIO vice-chair (as in board deck v3; final at set-up in January)) | Prioritises use cases within the frame; tracks value, risk, capacity, dependencies; **assesses gate evidence and advises the board**; monthly | Override a plant stop or a security block |
| **Architecture & Security Board** | Owns group standards (platform, integration, OT segmentation, remote access); rules on time-bound exceptions | Approve an exception requested by one of its own members alone; approve residual risk above appetite |
| **Business / use-case owner** (Operations) | Accountable for outcome, process change, adoption, realised benefits | Accept residual risk on behalf of plant or board |
| **CFO / Finance** | Validates business case, measurement method and realised benefits before each gate | – |
| **CIO / Group IT** | Owns group architecture, platform services, integration standards, MES group template | Run local MES instances (plant does) |
| **OT / Engineering** | Machine and sensor integration, OT safety, test and change sign-off, legacy inventory and isolation; can pause a test | – |
| **Plant manager** | Own go/no-go before every test or roll-out with production impact; can pause at once | Be overruled by any central decision on safety or continuity |
| **CISO / security and privacy** | Sets security and privacy requirements; blocks a roll-out above risk appetite; privacy check before cloud exchange | – |
| **SAFe ART "Digital Operations"** (product teams per use case, platform teams; RTE) | Delivers the approved roadmap in PIs; quarterly PI planning with the plants | Take investment or risk decisions; accept residual risk |

## 2.2 Bodies and decisions on the roadmap

| | 2027 · Bewijzen & leren | Poort 1 (Q4 2027) | 2028 · Opschalen & standaardiseren | Poort 2 (Q4 2028) | 2029 · Optimaliseren & uitbreiden |
|---|---|---|---|---|---|
| Board | Releases **tranche 1** on 16 Dec 2026; sets risk appetite (Q1 2027) | **Decides** tranche 2: doorgaan / aanpassen / opschalen / stoppen | Quarterly report | **Decides** tranche 3 | Decides the post-2029 portfolio |
| Steering Group | Installed Jan 2027; first backlog, use-case selection (G0) | **Advises**, with Finance, CISO, OT and plant evidence | Steers the roll-out per batch | **Advises** | Value-driven portfolio |
| Architecture & Security Board | Sets IDMZ, remote-access and edge standards (Q1–Q2 2027) | Confirms standards are met in batch 1 | Rules on exceptions per plant | Confirms legacy isolation design | Continuous monitoring review |
| Plant manager | Go/no-go per test in pilot + 2 plants (G2) | Confirms readiness of next plants | Go/no-go per plant and line | Confirms legacy readiness | Go/no-go **per legacy line** |
| ART | First PI planning Q1 2027; platform team builds the runway | Demo of measured results | PI every quarter; adoption per batch | Demo | Continuous improvement |

### Who decides at each roadmap gate

| Gate criterion | Evidence | Assessed by | Decided by |
|---|---|---|---|
| **Waarde** (value) | OEE measured with one definition; downtime, MTTR, false-positive rate of AI alerts; realised vs planned benefits | Business owner reports; **Finance validates** | Steering Group advises → **board** decides tranche |
| **Risico** (risk) | Zero OT incidents caused by the programme; open security exceptions within appetite; continuity tests passed; privacy check done | **CISO** and **OT/Engineering**; Architecture & Security Board for exceptions | Steering Group advises → **board**; the CISO can block regardless |
| **Gereedheid** (readiness) | OT baseline assessment done; IDMZ in place; maintenance windows planned; operators trained; champion appointed | **Plant manager** with OT/Engineering | **Plant manager** go/no-go per plant; this cannot be overruled |

Outcomes: **doorgaan** (continue the current batch), **aanpassen** (change scope or design, re-assess), **opschalen** (release the next tranche and batch), **stoppen** (stop the use case or the roll-out; spent tranches are sunk, running batches stay live).

### How G0–G3 (per use case) fit the batch gates

The governance proposal has four gates per use case. They run inside every batch and feed the two batch gates:

| Use-case gate | Where it sits | Decision |
|---|---|---|
| G0 Selectie | PI planning / Steering Group backlog | Steering Group, within the tranche |
| G1 Ontwerp en investering | Before build, within the released tranche | Steering Group (within tranche); board only if outside the tranche |
| G2 Plant gereed en test | Before each go-live in a plant | OT/Engineering + CISO sign-off; **plant manager go/no-go** |
| G3 Waardebewijs en opschaling | End of each batch | Evidence for the batch gate (poort 1 or 2) |

Resolution logged in the sync review: the deck v2 four-phase model and the BC v5 three-wave model are replaced by the roadmap's three batches with two gates; G0–G3 remain the use-case level inside the batches.

## 2.3 Escalation lines

| Situation | First action | Escalation |
|---|---|---|
| Local threat to safety, quality or continuity | Plant manager pauses; OT investigates | COO/Operations and CIO; CISO for security |
| Security risk above appetite | CISO blocks and documents residual risk | Steering Group (remedy); board if risk appetite must change |
| Deviation from an architecture standard | No production roll-out until ruled | Architecture & Security Board |
| Deviation in benefits, budget or gate criteria | Business owner and Finance update forecast | Steering Group; outside tranche → board. **Open: tolerance threshold** (proposal: > 10% of the tranche) |
| Incident affecting several plants | Plant managers and OT contain locally | Directly COO, CIO and CISO; Steering Group coordinates recovery |

## 2.4 RACI (R5)

R = responsible, A = accountable, C = consulted, I = informed. One A per row.

| Activity | Board | Steering Group | Arch. & Sec. Board | Group IT (CIO) | Business owner | Plant mgmt | OT/Engineering | Agile teams (ART) | CISO / security | Finance |
|---|---|---|---|---|---|---|---|---|---|---|
| Release tranche at a batch gate | **A** | R | C | C | C | C | C | I | C | C |
| Prioritise use cases (G0) | I | **A** | I | C | C | C | C | R | C | C |
| Business case and measurement method (validate before each gate) | I | C | – | C | C | – | C | C | – | **A/R** |
| Realise benefits, adoption, process change | – | C | – | – | **A** | R | C | R | – | C |
| Group architecture, platform, standards | I | C | R | **A** | – | C | C | R | C | – |
| Exception to a standard | – | I | **A** | C | C | C | C | I | R (residual risk) | – |
| OT segmentation and IDMZ per plant | – | I | C | R | – | C | **A** | R | C | – |
| Remote access (jump-host, OEM access) | – | I | C | R | – | I | R | – | **A** | – |
| Machine and sensor integration, OT change, test (can pause) | – | I | C | C | – | C | **A/R** | R | C | – |
| Go/no-go for test or go-live in a plant | I | I | – | C | C | **A/R** | C | I | C | – |
| Build and run use cases | – | I | – | C | C | C | C | **A/R** | C | – |
| Security and privacy requirements, block | I | I | C | C | – | I | C | I | **A/R** | – |
| Skills programme and champions | I | C | – | R | C | **A (per plant)** | R | C | C | – |

Gap closed: OT security ownership (open point in the architecture deck) — **A for segmentation is OT/Engineering per plant, A for remote access and the standard is the CISO**; Group IT builds. Overlap removed: "Operations / business owner" (deck v2) and "plant manager" are separate roles. Aligned with board deck v3 on 3 December 2026: the business owner is accountable for realised benefits and adoption (was the plant), Finance validates; one central register holds decisions, risk owners and exceptions; the chair is shown as proposed.

## 2.5 Risks and measures, mapped to track, phase and COBIT 2019

Merges the seven prioritised risks of risk slide v2 (P1–P7) with the risk analysis and workpage §11. COBIT objective names from `context/glossary.md` and ISACA (F1). Every R8 topic is listed explicitly.

| # | R8 topic | Risk | Measure | Track · phase | COBIT 2019 | Owner |
|---|---|---|---|---|---|---|
| 1 | **Network segmentation** | Flat plant networks; attack spreads from office to line (P1) | IDMZ per plant with zones and conduits (IEC 62443); only necessary flows; monitoring | 03 · 2027 (3 plants), 2028 (all 10) | APO13, DSS05, BAI10 | OT/Engineering (A), CISO |
| 2 | **Remote access** | OEM TeamViewer/VPN tunnels without oversight (P1) | One managed access point: jump-host in IDMZ, MFA, personal time-bound accounts, session logging; tunnels closed per batch | 03 · 2027 batch 1, 2028 all | APO10, APO13, DSS05 | CISO |
| 3 | **Machine/sensor integration** | A coupling disturbs control; legacy hard to connect (P4) | Inventory and OT assessment before connecting; read-only via edge; test per zone; legacy last, via read-only gateway | 02/03 · every batch; legacy 2029 | BAI02, BAI03, BAI10 | OT/Engineering |
| 4 | **Patch and change management** | XP/7 and old PLCs unpatched; a patch stops a line (P4) | OT change procedure, maintenance windows, tested fallback; patch server in IDMZ; isolate unpatchable systems | 03 · 2027 standard, 2029 legacy | BAI06, BAI10, DSS01 | OT/Engineering |
| 5 | **Supplier dependency** | Lock-in to one platform or OEM (P7) | Exit, data-export, support and lifecycle criteria in the platform review (Q1 2027); OPC UA, MQTT; own data model | 02 · 2027 | APO10, APO12, APO05 | CIO |
| 6 | **Data integrity** | Wrong or manipulated data → wrong advice; false positives; operators drop out (P6) | Provenance, time stamps, quality rules, lineage; model monitoring; measure alert accuracy in batch 1 | 02 · 2027 onwards; gate criterion | APO14, BAI10, MEA02 (+ DSS06) | CIO (data), business owner |
| 7 | **Production continuity** | Coupling, platform or network failure stops production (P2) | Control and MES stay local; edge buffers; continuity tests; plant manager go/no-go; stop criteria | 02/03/04 · every batch; G2 | EDM03, DSS01, DSS04 | Plant manager |
| 8 | **Privacy** | Personal data in telemetry or logs (who operated a machine) | Privacy check before any cloud exchange (release condition); minimisation, role-based access, retention | 03 · 2027 before platform go-live | APO14, APO13, MEA03 | CISO / privacy |
| 9 | AI advice | Wrong advice or over-reliance | Human review; clear limits; manual fallback; no write-back without safety, change and security approval | 01/04 · all phases | EDM03, APO12, BAI03, DSS06 | Business owner |
| 10 | Value | Benefits not provable or extra output not sellable (P3) | Next tranche only after value proof; Finance validates; Sales validates sellable share | 04 · gates | EDM02, APO05 | CFO |
| 11 | Skills and adoption | Too few OT/IT and data skills; no adoption on the floor (P5) | Champions per plant, learning paths, operators in product teams and PI planning | 05 · all phases | APO07, BAI05 | Plant manager, CIO |

Coverage check: segmentation ✓ (1), remote access ✓ (2), machine/sensor integration ✓ (3), patch and change ✓ (4), supplier dependency ✓ (5), data integrity ✓ (6), production continuity ✓ (7), privacy ✓ (8). All seven R8 topics plus privacy are covered.

### Priority (from risk slide v2, unchanged)

P1 cyber attack via the OT/IT boundary (rows 1, 2) · P2 production stop by a coupling or change (7) · P3 benefits not provable (10) · P4 legacy not safely connectable (3, 4) · P5 skills and adoption (11) · P6 unreliable data or AI advice (6, 9) · P7 supplier dependency (5).

### Residual risk the board should know

- Legacy lines on Windows XP/7 stay unpatchable until replaced; isolation reduces but does not remove the risk.
- Batch 1 gives at most six months of measured data before poort 1; the value evidence at that gate is thin by design.
- Supplier lock-in is reduced by open standards, not eliminated, once a platform is chosen.

## 2.6 Conflicts found in this step

| Conflict | Rule | Result |
|---|---|---|
| Deck v2 slide 5: "A Steering Group decides" vs proposal: Steering Group advises, board decides | Governance proposal is the latest source (step 2 source) | Steering Group **advises**; board releases tranches |
| Deck v2 roadmap: four phases, "gate = board-level checkpoint"; BC v5: three waves; proposal: G0–G3 per use case | Roadmap (step 1) leads | Three batches, two gates; G0–G3 inside batches |
| Board composition: proposal says CEO, CFO, COO, CIO; case names only CEO and CFO; CIO would decide on his own proposal | Case text wins on facts; open for the group | Deliverables say "Raad van Bestuur" without composition; open item |
| Proposal names a COO; the case has none | Case text | "COO / Operations-directeur (voorstel)"; open item |
| Risk slide v2 names gates G0–G3 and "golven" | Roadmap terms | "batches" and "poorten"; G0–G3 kept at use-case level |
| Architecture deck v1 risk table maps segmentation to DSS05 only | Risk analysis has fuller mapping | APO13, DSS05, BAI10 |
