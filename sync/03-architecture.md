# 03 · Architecture: as-is, to-be and runway (step 3)

Sources: `deliverables/presentation/v1-architectuur-deck.html` (as-is, capabilities C1–C12, to-be 2029, runway), board deck v2 slide 6, workpage §7, `materials/group-drafts/zones-en-conduits.md` + `image_b94f752e.jpg`, the AlbertGoud deck (`v2-buderus-architectuur-oee-predictive-maintenance.pptx`). Calibrated to `01-roadmap.md` and `02-governance-risk.md`.

## 3.1 As-is (kept)

The as-is from the architecture deck v1 stays as it is (system names are a group assumption within the fictional case):

| Level | Central Group IT | Pilot plant (1 line) | Standard lines (102) | Legacy lines (18) |
|---|---|---|---|---|
| L4 | SAP ECC 6.0, Teamcenter, SQL Server 2016 DWH, Power BI with manual CSV OEE; no AI/MLOps | – | – | – |
| L3.5 | **missing**: no OT-DMZ; OEM TeamViewer/VPN tunnels; manual CSV/SFTP | | | |
| L3 | – | Hydra MES + InfluxDB (PoC) | Wonderware MES + IBM Maximo | paper logs, Access |
| L2 | – | Node-RED gateway → Azure ML sandbox | WinCC, Ignition HMI | WinCC v6.0 on Windows XP/7 |
| L0–L1 | – | S7-1500 + OPC UA | S7-1500 and ControlLogix | S7-300 on Profibus/RS-485 |

The bottleneck is not the AI model but the IT/OT boundary: segmentation, integration and ownership.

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

**MES.** MES runs locally in every plant, so production execution continues when the network fails. A central MES group template carries the standards (roadmap 2028: "MES- & data-integratie"); which product becomes the template (Wonderware or Hydra) is open. This resolves the group concept's "central MES in Amsterdam".

### Diagram: to-be layers

```mermaid
flowchart TB
  subgraph L5["Level 5 · Extern"]
    OEM["OEM's en servicepartners<br/>alleen via jump-host, tijdelijk"]
    CLOUD["Clouddiensten"]
  end
  subgraph L4["Level 4 · Groep (Group IT)"]
    PLAT["Groepsplatform data en AI<br/>ingest · lakehouse · datamodel · MLOps · cockpit"]
    ERP["ERP SAP · PLM · Maximo · MES-sjabloon · identity en SOC"]
  end
  subgraph L35["Level 3.5 · IDMZ per fabriek (groepsstandaard, IEC 62443)"]
    DMZ["firewallpaar · broker · historian-replica · jump-host + MFA · patchserver"]
  end
  subgraph L3["Level 3 · Fabriek (lokaal beheer)"]
    MES["Lokale MES-instantie"]
    EDGE["Edge-cluster: verzamelen, bufferen, lokale AI"]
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
  ERP <--> DMZ
  DMZ <--> MES
  DMZ <--> EDGE
  EDGE --> ZA & ZB & ZC
  MES --> ZA
```

Data goes up through the IDMZ; models go down to the edge and advice goes to MES and Maximo. No automatic write-back to PLC or SIS (decision 4).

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

## 3.4 Architecture runway, calibrated to the roadmap (SAFe)

In SAFe the architectural runway is the set of enablers that must exist before features are built on them. The platform teams in the ART "Digital Operations" deliver each enabler at least one PI before the product teams need it.

| | Runway enablers (track 02 Architectuur & data) | Runway enablers (track 03 IT/OT & beveiliging) | Features (track 01) | Ready before |
|---|---|---|---|---|
| **2027 · Batch 1** (pilot + 2 plants) | Architecture and design on outline (Q1); platform review and choice (Q1); **starter platform, minimum working version**: ingest, lakehouse, data model v1, MLOps; pilot model rebuilt on it; edge reference stack | **OT baseline assessment (nulmeting) in all 10 plants**; IDMZ standard and first 3 IDMZs; jump-host, OEM tunnels closed in batch-1 plants; privacy check; security by design in the platform | Voorspellend onderhoud, live OEE | Batch 1 go-live (mid-2027) |
| **Poort 1** | Evidence: one OEE definition in use; model accuracy measured | Evidence: zero programme-caused OT incidents; exceptions within appetite | Value measured | Tranche 2 |
| **2028 · Following batches** (7 plants, standard lines) | **Standard platform building blocks**; **MES group template and data integration** (ERP ↔ MES ↔ Maximo: advice becomes a work order); vision edge for cameras; energy sub-metering installed (for 2029) | **IDMZ in all 10 plants**; standards for all plants; safe roll-out (change procedure, maintenance windows); OT SOC monitoring | AI-kwaliteitscontrole; PdM + OEE on all standard lines | Each plant's go-live (G2) |
| **Poort 2** | Legacy isolation design ready | Legacy zone design approved by Arch. & Sec. Board | Value measured | Tranche 3 |
| **2029 · Legacy batch** (18 lines) | **Optimise platform**; **legacy integration**: read-only gateways Profibus → OPC UA | **Isolate legacy in own zones**; continuous monitoring; replace XP/7 at end of life, not earlier | AI-energieoptimalisatie; all four use cases on 120 lines | Plant manager go/no-go per legacy line |

Consistency with step 2: segmentation (risk 1) is runway 2027–2028; remote access (risk 2) closes per batch; patch and change (risk 4) runs through the change procedure in 2028 and legacy isolation in 2029; privacy (risk 8) is a release condition before the starter platform goes live.

## 3.5 Capabilities and where they land

| Code | Capability | First in | Owner |
|---|---|---|---|
| C1 | Machine and sensor coupling (incl. Profibus gateway) | 2027 (standard), 2029 (legacy) | Plant OT |
| C2 | Edge gateway with buffering | 2027 | Group standard, plant runs |
| C3 | Energy sub-metering | 2028 (installed), used 2029 | Plant |
| C4 | Vision stations with edge AI | 2028 | Plant OT |
| C5 | OT segmentation and IDMZ | 2027 (3), 2028 (10) | OT/Engineering, standard by CISO |
| C6 | Managed remote access and OT monitoring | 2027 | CISO |
| C7 | Industrial data platform | 2027 | Group IT |
| C8 | Common data model and data quality | 2027 | Group IT + Operations |
| C9 | MLOps | 2027 | Group IT (data/AI team) |
| C10 | MES group template | 2028 | Group IT template, plant instance |
| C11 | IT/OT integration ERP ↔ MES ↔ Maximo | 2028 | Group IT |
| C12 | Advice and dashboards on the floor | 2027 | Operations |

## 3.6 Conflicts resolved in this step

| Conflict | Rule | Result |
|---|---|---|
| Architecture deck runway: AI quality **and AI energy** in 2028 | Roadmap leads | Energy optimisation in 2029; sub-metering installed in 2028 as runway |
| Architecture deck runway 2028: MES template; roadmap 2028 says "MES- & data-integratie" | Consistent | Kept, 2028 |
| AlbertGoud deck: central MES in Amsterdam, SAFe **Solution Train** with four ARTs | Governance proposal and roadmap ("Stuurgroep & Agile teams") name one ART; continuity requires local MES | **One ART** "Digital Operations"; a Solution Train is an option if the ART grows beyond ~12 teams (open item). MES local |
| Deck v2 slide 6: "local MES instance from a central template" (stated as decided) vs proposal: template is an option | Governance proposal (step 2) | MES runs locally; template is the direction, product open |
| Platform: decision 1 says "one central platform" yet open point 11 keeps the product open | Both hold: the architecture choice is made, the product is not | Decision 1 fixes the pattern; product choice by Arch. & Sec. Board in Q1 2027 |
