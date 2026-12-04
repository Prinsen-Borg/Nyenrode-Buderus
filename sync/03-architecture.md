# 03 · Architecture: as-is, to-be and runway (step 3), round 2

Round 2 (4 December 2026) changes: C7 (backup and restore in the architecture), C8 (AI autonomy table), C9 (as-is labelled), C12 (runway redrawn), C13 (Maximo sequence), C17 (IT→OT control chain), C4 (where OEE is computed). Round-1 version: `sync/round-1/03-architecture.md`.

Sources: `deliverables/presentation/v1-architectuur-deck.html` (as-is, capabilities C1–C12, to-be 2029, runway), board deck v2 slide 6, workpage §7, `materials/group-drafts/zones-en-conduits.md` + `image_b94f752e.jpg`, the AlbertGoud deck (`v2-buderus-architectuur-oee-predictive-maintenance.pptx`). Calibrated to `01-roadmap.md` and `02-governance-risk.md`.

## 3.1 As-is (kept)

The as-is from the architecture deck v1 stays as it is. **Label (C9): group input, not case fact.** The case only says the landscape is a mix of legacy applications, industrial systems, sensors and local OT solutions. Every system name below, the 18 XP/Profibus lines, the flat networks and the OEM tunnels are working hypotheses of the group, to be confirmed by the OT baseline in Q1–Q2 2027.

| Level | Central Group IT | Pilot plant (1 line) | Standard lines (102) | Legacy lines (18) |
|---|---|---|---|---|
| L4 | SAP ECC 6.0, Teamcenter, SQL Server 2016 DWH, Power BI with manual CSV OEE; no AI/MLOps | – | – | – |
| L3.5 | **missing**: no OT-DMZ; OEM TeamViewer/VPN tunnels; manual CSV/SFTP | | | |
| L3 | – | Hydra MES + InfluxDB (PoC) | Wonderware MES + IBM Maximo | paper logs, Access |
| L2 | – | Node-RED gateway → Azure ML sandbox | WinCC, Ignition HMI | WinCC v6.0 on Windows XP/7 |
| L0–L1 | – | S7-1500 + OPC UA | S7-1500 and ControlLogix | S7-300 on Profibus/RS-485 |

The bottleneck is not the AI model but the IT/OT boundary: segmentation, integration and ownership.

**Finding for C13.** In the as-is, Maximo runs per plant at L3 on the standard lines; the **pilot plant has no Maximo** (Hydra MES + InfluxDB), and the legacy lines use paper logs and Access. Round 1 nevertheless wrote that advice "becomes a Maximo work order" from 2027 while the Maximo integration was planned for 2028. See §3.7.

## 3.2 To-be: the explicit choice (R4)

**Choice: hybrid, federated.** One group-wide IoT/data/AI platform (cloud-hosted, vendor chosen after a requirements and supplier review in Q1 2027); an edge cluster and a local MES instance in every plant; one Industrial DMZ (IDMZ) per plant as the only bridge between IT and OT; control (PLC/SCADA/SIS) stays local and autonomous.

| Criterion | Cloud-central | Edge-local per plant | **Hybrid federated** |
|---|---|---|---|
| Plant runs on when the link fails | no | yes | **yes** |
| Fast AI at the line (cameras) | no | yes | **yes** (edge inference) |
| One model reusable over 120 lines | yes | no | **yes** (central training, MLOps) |
| One OEE definition, group reporting | yes | no | **yes** |
| Small OT attack surface | no | partly | **yes** (IDMZ, conduits) |
| Effort and cost | medium | high (10× build) | medium |
| Limited supplier dependency | no | partly | **yes** (open protocols, own data model) |

Scores in the architecture deck: 10 / 10 / 19 of 21 (group assessment, aanname).

**Platform (the IoT/data/AI part of R4).** One group industrial data platform with five building blocks: ingest and streaming (MQTT/Kafka from every edge), lakehouse and time series (replaces the 2016 DWH for operations data), ISA-95 data model and catalogue (one OEE definition), MLOps (train, registry, monitor, deploy to edge), OEE cockpit and advice. Protocols: OPC UA and MQTT. **The product is not chosen yet**: the review in Q1 2027 weighs security, support, lifecycle, data export, interoperability and exit (decision of the Architecture & Security Board; open point 11). The pilot stack (Azure ML sandbox, Hydra, Node-RED) is a learning source, not the standard.

**Where OEE is computed (C4).** OEE is calculated at the edge and in the local MES per line, with the group definition from the data model, so live OEE keeps working when the link to the cloud fails. The platform only aggregates and compares lines and plants.

**MES.** MES runs locally in every plant, so production execution continues when the network fails. A central MES group template carries the standards (roadmap 2028: "MES- & data-integratie"); which product becomes the template (Wonderware or Hydra) is open. This resolves the group concept's "central MES in Amsterdam".

### Diagram: to-be layers

```mermaid
flowchart TB
  subgraph L5["Level 5 · Extern"]
    OEM["OEM's en servicepartners<br/>alleen via de centrale jump-host, tijdelijk"]
    CLOUD["Clouddiensten"]
  end
  subgraph L4["Level 4 · Groep (Group IT)"]
    PLAT["Groepsplatform data en AI<br/>ingest · lakehouse · datamodel · MLOps · cockpit"]
    ERP["ERP SAP · PLM · Maximo (werkorders) · MES-sjabloon · identity en SOC"]
    BKP["Offline back-up-kluis (groep)"]
    JH["Centrale jump-host (redundant, groeps-DMZ) · MFA · sessie-opname"]
  end
  subgraph L35["Level 3.5 · IDMZ per fabriek (groepsstandaard, IEC 62443)"]
    DMZ["firewallpaar (toegangsfirewall, al in Q1–Q2) · broker · historian-replica · staging en integriteitscheck · patch- en modelrepository"]
  end
  subgraph L3["Level 3 · Fabriek (lokaal beheer)"]
    MES["Lokale MES-instantie"]
    EDGE["Edge-cluster: verzamelen, bufferen, lokale AI, OEE-berekening"]
    MON["Passieve OT-monitoring (SPAN/TAP)"]
    OBK["Offline back-ups PLC/HMI"]
  end
  subgraph L02["Level 0–2 · Lijn (lokaal en autonoom)"]
    ZA["Zone A assemblage"]
    ZB["Zone B lektest en vullen"]
    ZC["Zone C end-of-line test"]
    ZD["Zone D firmware-provisioning"]
    SIS["Safety (SIS), volledig gescheiden"]
  end
  OEM --> DMZ
  PLAT <--> DMZ
  PLAT -- "advies na bevestiging" --> ERP
  ERP <--> DMZ
  DMZ <--> MES
  DMZ <--> EDGE
  EDGE --> ZA & ZB & ZC
  MES --> ZA
```

Data goes up through the IDMZ. Models and patches go down only through the control chain in §3.9: the edge pulls a signed, tested version from the repository in the IDMZ; nothing is pushed from the cloud. Advice goes to people in the cockpit; a confirmed alert becomes a Maximo work order at L4 (an IT-side link, no OT path needed). Automatic action only for category B use cases (§3.8): a fixed PLC function with hard limits; the AI sends one release signal over one dedicated write conduit per line (edge → cell firewall → PLC, allow-list of a few tags, rate limit, double-signed models); the PLC falls back to its local setting on a lost or out-of-bounds signal. This is the only write path from the edge into control. Remote access goes through the central jump host in the group DMZ and the access firewall of the plant (R2.6 of 01). Offline backups are kept per plant and in a group vault (§3.10).

## 3.3 Group standard versus plant-specific (R13)

| Group standard (mandatory) | Plant decides (within the standard) |
|---|---|
| One data and AI platform and data model (one OEE definition) | PLC and SCADA make |
| IDMZ pattern and conduits (IEC 62443) | Which sensors per line |
| Edge reference stack | Maintenance windows for roll-out |
| OPC UA and MQTT | Local MES configuration |
| MES group template | Go/no-go when safety or continuity is at risk |
| Remote access via jump-host only | Order of lines within the batch |
| MLOps and model registry | Local zone layout (A–D, SIS) within the pattern |

Exceptions go to the Architecture & Security Board, with owner, end date and compensating measure; the requester does not decide.

Business Activity Model (multimodality) underpins this split: **Common** (finance/ERP, one maintenance process) and **Adaptive** (collecting machine data, OEE reporting) are group standards run by Group IT; **Specialized** (safe line control, OT security per plant) stays local; **Distinct** (AI prediction, new use cases) is run as product teams until proven, then moves to Adaptive.

## 3.4 Architecture runway, one batch ahead (C12), against the round-2 roadmap

In SAFe the architectural runway is the set of enablers that must exist before features are built on them. Rule from C12: **the runway and security enablers for batch N+1 are delivered while batch N is rolled out; no batch starts on enablers built in the same period.**

| Period | Runway, track 02 (architecture & data) | Runway, track 03 (IT/OT & security) | Features live (track 01) | Enablers are for |
|---|---|---|---|---|
| **H1 2027** · baseline | Platform choice (Q1); starter platform (ingest, lakehouse, data model v1 with the OEE definition, MLOps with signing); minimal Maximo link for batch-1 plants | **Security baseline in all 10 plants**: OT baseline, passive monitoring, XP cell isolation, central redundant jump host (Q1) and an access firewall in all 10 plants (Q1–Q2; for batch 2 the firewall pair of the later IDMZ), tested with suppliers, tunnels closed Q2–Q3; offline backups; IDMZ in the 3 batch-1 plants | (pilot line keeps running as is) | Batch 1 |
| **H2 2027** · batch 1 live (Q3) | MES template design; Maximo link design for the 7 plants; segmentation design for 72 lines | **Rest of the IDMZ in the 7 batch-2 plants** (broker, historian replica, staging; paid from tranche 1); tabletop | Voorspellend onderhoud, live OEE on 30 lines | Volgende batches |
| ◆ Poort 1 · Dec 2027 | Evidence: OEE baseline in 10 plants; model precision | Evidence: baseline exit criteria (§2.7 of 02) | | Tranche 2 |
| **2028** · volgende batches live (Q2–Q4) | Standard building blocks; MES template and ERP ↔ MES ↔ Maximo integration per plant before its go-live; vision edge; sub-metering; legacy gateway design | Per-line segmentation just before each line connects; OT change procedure; NIS2 measures; legacy zone design | AI quality control; PdM + OEE on 102 lines | Legacy batch, energy |
| ◆ Poort 2 · Dec 2028 | Legacy migration design ready | Approved by the A&SB; SL-T met in live zones | | Tranche 3 |
| **2029** · legacy batch live (Q2–Q4) | Optimise platform; read-only gateways Profibus → OPC UA | Legacy lines (isolated since 2027) migrated; continuous monitoring; replace XP at end of life | AI energy optimisation; all four use cases on 120 lines | Post-2029 portfolio |

Check against C1: every 2027 item above is in tranche 1 of model V7. Check against round 1: the IDMZ for batch 2 moves from 2028 to H2 2027, the Maximo link from 2028 to 2027, XP isolation from 2029 to 2027.

## 3.5 Capabilities and where they land

| Code | Capability | First in | Owner |
|---|---|---|---|
| C1 | Machine and sensor coupling (incl. Profibus gateway) | 2027 (standard), 2029 (legacy) | Plant OT |
| C2 | Edge gateway with buffering | 2027 | Group standard, plant runs |
| C3 | Energy sub-metering | 2028 (installed), used 2029 | Plant |
| C4 | Vision stations with edge AI | 2028 | Plant OT |
| C5 | OT segmentation and IDMZ | IDMZ 2027 (all 10); per-line segmentation 2027 (batch 1), 2028 | OT/Engineering, standard by CISO |
| C6 | Managed remote access and passive OT monitoring | 2027 (all 10) | CISO |
| C7 | Industrial data platform | 2027 | Group IT |
| C8 | Common data model and data quality | 2027 | Group IT + Operations |
| C9 | MLOps | 2027 | Group IT (data/AI team) |
| C10 | MES group template | 2028 | Group IT template, plant instance |
| C11 | IT/OT integration ERP ↔ MES ↔ Maximo | Maximo link 2027 (batch 1); full integration 2028 | Group IT |
| C12 | Advice and dashboards on the floor | 2027 | Operations |

## 3.6 Conflicts resolved in this step

| Conflict | Rule | Result |
|---|---|---|
| Architecture deck runway: AI quality **and AI energy** in 2028 | Roadmap leads | Energy optimisation in 2029; sub-metering installed in 2028 as runway |
| Architecture deck runway 2028: MES template; roadmap 2028 says "MES- & data-integratie" | Consistent | Kept, 2028 |
| AlbertGoud deck: central MES in Amsterdam, SAFe **Solution Train** with four ARTs | Governance proposal and roadmap ("Stuurgroep & Agile teams") name one ART; continuity requires local MES | **One ART** "Digital Operations"; a Solution Train is an option if the ART grows beyond ~12 teams (open item). MES local |
| Deck v2 slide 6: "local MES instance from a central template" (stated as decided) vs proposal: template is an option | Governance proposal (step 2) | MES runs locally; template is the direction, product open |
| Platform: decision 1 says "one central platform" yet open point 11 keeps the product open | Both hold: the architecture choice is made, the product is not | Decision 1 fixes the pattern; product choice by Arch. & Sec. Board in Q1 2027 |

## 3.7 From detection to work order (C13)

*Reading taken:* the error is in the process and integration sequence. Verified against the as-is (§3.1): Maximo is a per-plant L3 system today, the pilot plant has none, and round 1 skipped the human step and placed the integration a year after the use case.

| Step | What happens | Where (level) | Who |
|---|---|---|---|
| 1 Detect | Sensor and PLC data are read (read-only) and checked for anomalies | Edge, L3 | automatic |
| 2 Predict | The model (trained centrally, deployed through the control chain) estimates the failure risk; the result goes up through the IDMZ | Edge → platform, L3 → L4 | automatic |
| 3 Advise | The alert appears in the maintenance cockpit with the evidence | Platform, L4 | automatic |
| 4 Decide | The maintenance planner confirms or rejects (a rejection is a labelled false positive) | Cockpit, L4 | **person** |
| 5 Work order | A confirmed alert creates a work request in Maximo; the planner turns it into a work order | Maximo, L4 | person approves |
| 6 Plan and execute | Planned in a maintenance window with the production plan from MES; the technician executes | MES / plant | person |
| 7 Learn | Completion and findings flow back from Maximo to the platform as training labels | Maximo → platform, L4 | automatic |

Round 1 text "het advies komt binnen als werkorder in Maximo" skipped step 4 and suggested an automatic work order; the diagram drew Maximo only at L4 while the integration came in 2028. Correction: the Maximo link is an L4-to-L4 integration (no OT path), so it can be built early; a minimal link (work request from the platform, status back) is on the 2027 runway for batch 1. **Open item OI-R2-07:** the pilot plant has no Maximo in the as-is; until it is onboarded, step 5 is a work request entered by the planner in the pilot plant's own maintenance system.

## 3.8 How far the AI goes (C8)

Identical to `02-governance-risk.md` §2.8 (one table, used in paper, deck and architecture).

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

## 3.9 Control chain for anything that goes from IT into OT (C17)

| Step | Control | Where | Owner |
|---|---|---|---|
| 1 | Sign at the source: models signed in the MLOps registry; vendor patches checked against the vendor hash | Platform, L4 | Group IT |
| 2 | Integrity check on arrival | IDMZ staging, L3.5 | CISO standard |
| 3 | Staging and off-line test on a test rig per line class (standard, legacy) | Plant test rig | OT/Engineering |
| 4 | Approval under OT change control (OT/Engineering; plant manager go/no-go; CISO for security patches) | Register | OT/Engineering |
| 5 | Controlled transfer: the edge or patch target **pulls** the approved version from the repository in the IDMZ; no push from the cloud | IDMZ → L3 | OT/Engineering |
| 6 | Rollback: previous version kept; rollback tested as part of step 3 | Edge / PLC | OT/Engineering |

## 3.10 Backup and restore in the architecture (C7)

Offline backups of PLC programs, HMI/SCADA projects and network configurations are taken per plant (L3, an offline store not reachable from the network) and copied to a group vault. Restore is tested per line class; RTO/RPO per line class in `02-governance-risk.md` §2.9. Passive OT monitoring (SPAN/TAP at L2/L3) feeds the SOC and is the detection step of the incident process.
