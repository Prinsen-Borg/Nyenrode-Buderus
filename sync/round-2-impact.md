# Round 2 · impact map (phase 0)

Change round 2, 4 December 2026. Baseline: git tag `round-1` (commit `dd0acc7`). Copies of the round-1 exports and sync files are kept unchanged in `exports/round-1/` and `sync/round-1/`, and V6 (`model_v6.py`, `v6-business-case-board.*`, `sync/model-v6.json`) is not touched.

Branch: the prompt asks for `case-export/round-2`; this session can only push to `claude/happy-archimedes-w7yidi`, and `AGENTS.md` asks for `main`. All commits go to the session branch; merging is the group's choice (same situation as round 1, OI-21).

## 1. Where each change lands

● = content changes · ○ = a check or a reference only · – = not affected

| ID | Change | 01 Roadmap | 02 Gov. & risk | 03 Architecture | Model / BC V7 | 05 People | Canonical facts / decisions | PoV | Deck | Review files |
|---|---|---|---|---|---|---|---|---|---|---|
| C1 | 2027 runway and security-baseline year | ● phase label, 5 tracks, batch 1, gates | ● risk timing, gate criteria | ● runway 2027 | ● tranches, coverage, payback, NPV | ● training timing | ● decisions 3, 4 | ● §2, §4, §5, §8, roadmap figure | ● slides 1, 3, 9, 10 | ● |
| C2 | PoV proposals from the attachment (ask first) | – | – | – | – | – | ○ conflict check | ● only after approval | ○ | ● change log |
| C3 | RACI out of the paper | – | ○ RACI stays in sync | – | – | – | – | ● App. E removed; §3 prose | ● slide 5 notes | ● |
| C4 | One OEE definition | ○ targets per phase | ● gate criterion "waarde" | ● where OEE is computed | ● definition, no double count | – | ● | ● §2, §6, App. | ● slides 2, 3, 4 | ● |
| C5 | Gate appendix (decision 3) | ○ | ● criteria, who decides, outcomes | – | ● gate table from the model | – | ● | ● new appendix | ○ slide 3/9 | ● |
| C6 | Sales in governance, owner of volume benefits | – | ● SG, benefit owners, risk 10 | – | ● lever owner, 0% / 25% sellable scenarios | ○ | ● decision 2 | ● §2, §3 | ● slides 3, 5 | ● |
| C7 | OT incident response and recovery | ● track 03 line | ● risk row, escalation, COBIT DSS02 + DSS04 | ● backups, restore | ● cost lines | ● tabletop | ● decision 4 | ● §4, §5, App. | ● slides 6, 9 | ● |
| C8 | AI autonomy table | – | ● rule and who moves a use case | ● same table | – | ○ | ○ decision 4 wording | ● one table | ● one table (slide 7) | ● |
| C9 | Case facts vs group input vs assumptions | ○ | ○ | ● as-is labelled as hypothesis | ● register | ○ | ● labels | ● register appendix, marks in body | ● slide 2 | ● source check |
| C10 | Remove draft text | – | – | – | – | – | – | ● search | ● search | ○ |
| C11 | COBIT in plain language | – | ● risk matrix names + meaning | – | – | – | ○ | ● §4, appendix | ● slide 6 | – |
| C12 | Runway one batch ahead | ● | ○ | ● runway redrawn against batches | ● IDMZs of 7 plants in tranche 1 | – | ● | ● §5 | ● slides 7 notes, 9 | ● |
| C13 | Maximo and work-order sequence | ○ runway | – | ● process flow, diagram, runway | ● Maximo link 2027 | ○ | ● | ● §6, App. A | ● slide 4 | ● |
| C14 | Bottom-up segmentation costing | – | – | ○ | ● cost build-up, bridge | – | ● | ● App. | ○ | ● |
| C15 | NIS2 | ● track 03/04 | ● risk row, obligations, board role | ○ | ● cost lines | ● board training | ● decision 4 | ● §4 | ● slide 6 | ● |
| C16 | Exposure windows per plant and year | ● | ● residual risk table | ● | ○ | – | ● | ● §4 | ● slide 6/9 | ● |
| C17 | Tunnel/jump-host order; IT→OT control chain | ● first 100 days | ● risk rows 2, 4, new 15 | ● control chain | ● cost line | – | ○ | ● §4, §5, §8 | ● slides 7, 10 | ● |

## 2. Round-1 findings and open items each change is meant to close

| ID | Round-1 finding / open item | Expected after round 2 |
|---|---|---|
| C1 | Joint statement fix 1; B1, C2, C8; A round 2 #2 | closed if the model, roadmap and deck all show the baseline year |
| C2 | — (new input from the group) | depends on the group's answer |
| C3 | — (group request) | — |
| C4 | B2 (OEE undefined, where computed); joint fix 2 | closed |
| C5 | A1, B4, C6 (gates without thresholds); joint fix 2 | closed for thresholds; the bounded veto stays partly open |
| C6 | A4, R2 gap "Sales missing" | closed |
| C7 | C1 (no IR/recovery), DSS02 missing | closed |
| C8 | B7 (energy switching, quality reject); joint statement last sentence | closed |
| C9 | All three: non-case facts stated as facts; OI-10, OI-17, OI-18; Gartner check OI-11 | closed for labels; see the note on the skills gap below |
| C10 | A: "open voor de groep", build-environment note, V5 history | closed |
| C11 | C5 (COBIT decorative) | partly: names and meaning per objective; owner, practice and metric per objective are a further step |
| C12 | B1 (runway not one batch ahead), A round 2 | closed |
| C13 | B (Maximo link a year after the use case), R14 gap | closed |
| C14 | B5 (segmentation under-costed) | closed for segmentation; MES template and egress stay open |
| C15 | C3 (NIS2 missing); joint statement | closed |
| C16 | C (risk #1 open in 7 plants until 2028, XP until 2029) | closed, with a residual-risk statement |
| C17 | C8 (tunnels closed before the jump-host), C7 (downward flows) | closed |

**Stay open after round 2 (no C-ID covers them):** bounded plant veto with expiry dates and escalation routes (A5, C6, joint fix 2, partly touched by C16); SAFe portfolio sentence (A8, B round 2); lock-in exit criteria for edge, MLOps and lakehouse (B6); data volume and egress cost (B); works council (OR) and worker monitoring (A, C; OI-14); Gartner pairing on slide 4 and the #3 choice (OI-12); process/OT impact slide (A6); decision 3 amount sign-off (OI-03, now € 55,3 mln); two board decks (OI-23).

**Correction to a round-1 finding.** All three reviewers said the skills gap is not in the case. The case text says it is: "Daarnaast is er een duidelijke achterstand in data-, analytics-, AI- en OT/IT-integratieskills" (`materials/case/case-description-group-3.jpg`). The reviewers got a summary that left this sentence out. Under C9 the skills gap is labelled **case fact**. In round 2 the reviewers get the full case text.

## 3. Documents touched (new files next to the old)

| Layer | Round 1 (kept) | Round 2 |
|---|---|---|
| Roadmap, governance, architecture, people | `sync/round-1/01…05` | `sync/01-roadmap.md` … `sync/05-people-talent.md` updated in place |
| Business case | `model_v6.py`, `v6-business-case-board.*`, `sync/model-v6.json`, `sync/04-buca-v5-v6-bridge.md` | `model_v7.py`, `v7-business-case-board.*`, `sync/model-v7.json`, `sync/04b-buca-v6-v7-bridge.md` |
| Facts and decisions | `sync/round-1/canonical-facts.md`, `besluiten.json` | `sync/canonical-facts.md`, `sync/besluiten.json` |
| Deliverables | `exports/round-1/` | `exports/buderus-*` |
| Reviews | `exports/round-1/review/`, `02-agent-review-round-1.md` | `exports/review/01…04` |
