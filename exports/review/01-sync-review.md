# 01 · Sync review, round 2

Editor-in-chief log for change round 2 of the Buderus case export, 4 December 2026. Round 1 (3 December) is kept unchanged in `exports/round-1/review/01-sync-review.md`; the baseline commit is `dd0acc7`. V6 (`model_v6.py`, `v6-business-case-board.*`, `sync/model-v6.json`) and the round-1 copies in `exports/round-1/` and `sync/round-1/` are untouched (checked with `git diff dd0acc7 HEAD`: only additions there).

- Branch: commits on `claude/happy-archimedes-w7yidi`, pushed to `main` as well (user instruction: "push to main").
- Language: board-facing deliverables in Dutch, review files in English.
- Hierarchy for conflicts: roadmap > governance/risk > architecture > business case > people.
- Note: pushing the git tag `round-1` failed in this session; the tag exists only locally. The baseline commit `dd0acc7` and the copy folders preserve round 1 instead.

## 1. What was exported

| Deliverable | File | Check |
|---|---|---|
| D1 Point of View | `exports/buderus-point-of-view.pdf` / `.html` (generator `exports/src/build_pov.py`) | Body 8 A4 pages (limit 6–8), appendix A–I, 15 pages in total |
| D1 Google Doc | [Buderus Point of View – ronde 2 (V7)](https://docs.google.com/document/d/10PIyCDszRKCgQ63gku3zE4HdShX8eRx1G-PUJWRbEgU/edit), from `exports/buderus-point-of-view-google.docx` (`build_google_docx.py`) | PDF export from Drive: 17 pages, appendix starts on page 9, so the body is 8 pages |
| D2 Board deck | `exports/buderus-board-deck.pdf`, `.pptx` (image per slide with Dutch speaker notes), `.html` (`build_deck.py`) | Exactly 10 slides |
| D2 Google Slides | [Buderus board deck – ronde 2 (V7)](https://docs.google.com/presentation/d/1ELkJnfYGDn6qLnNpVu7T9BAixzTg7MA18fGX6_AVaf8/edit), from `exports/buderus-board-deck-google.pptx` (`build_google_pptx.py`, native shapes and tables, notes included) | PDF export from Drive: 10 slides, checked visually |
| Business case V7 | `deliverables/business-case/v7-business-case-board.pdf` / `.html`, model `model_v7.py`, output `sync/model-v7.json` | 7 pages; V6 untouched |
| Sync files | `sync/01…06`, `sync/04b-buca-v6-v7-bridge.md`, `sync/canonical-facts.md`, `sync/besluiten.json`, `sync/round-2-impact.md`, `sync/round-2-source-check.md` | `tools/checks/check_round2.py --exports`: OK, all checks passed |

## 2. Headline numbers, round 1 → round 2

All figures come from `sync/model-v7.json`; deliverables are generated from it.

| Figure | Round 1 (V6) | Round 2 (V7) | Driver |
|---|---|---|---|
| Investment | € 48 mln (15 / 23 / 10) | € 55,3 mln (21,1 / 24,4 / 9,8) | C1 security-baseline year, C7, C12, C14, C15, C17 cost lines |
| Benefits at full roll-out | € 37,9 mln/yr from 2030 | € 57,8 mln/yr from 2030 | Round 2b: OEE target 70%, 60% sellable, exact capacity (+7,7%) |
| Payback | 3,4 jaar | 2,9 jaar | Round 2b (group request) |
| NPV 5 yr at 8% | € 29,8 mln | € 66,6 mln | Round 2b |
| Cautious case (earlier V7 assumptions) | – | 3,9 jaar, NPV5 € 14,7 mln | Kept as sensitivity "voorzichtig" |
| Downside | 6,8 jaar, NPV5 −30,7 | 6,4 jaar, NPV5 −33,8 | |
| Stop after poort 1 | € 16–22 mln | € 23,2 mln (downside 30,1) | Baseline year moves spending forward |
| OEE | 65% → 68% | 65% → 70% (≥ 68% at poort 2029) | Round 2b; above the 60–67% benchmark |

## 3. Storyline thread

| Thread | Roadmap (01) | Governance & risk (02) | Architecture (03) | BC V7 (04b) | People (05) | PoV | Deck |
|---|---|---|---|---|---|---|---|
| One board choice: standardise the foundation, plants apply it locally, scale after proof | Subtitle, phase "Fundament & bewijzen" | Bodies, mandates, Sales added | Hybrid, federated | Tranches | Central team + champions | Thesis, §1, decisions | Slides 1, 2, 10 |
| First a security baseline in all ten plants, then connect | 2027 track 03, first 100 days | Risk rows 1, 2, 4, 12–15 | Runway 2027, IDMZ ×10 | Tranche 1 € 21,1 mln, baseline € 7,6 mln | Tabletop, board NIS2 training | §2, §4, §5, §8 | Slides 1, 6, 9, 10 |
| Two batches behind gates with thresholds | Batch 1 Q3 2027, poort 1 Dec 2027, poort 2 Dec 2028 | Gate table with criteria and owners | Runway one batch ahead | Gate table from the model | Learning per batch | §2, §8, App. E | Slides 3, 5, 9 |
| Local control stays local | Track 03 | Plant go/no-go, CISO block | PLC/SCADA/MES local, IDMZ, AI autonomy table | – | OT engineer per plant | §3, §5 | Slides 5, 7 |
| CFO lens | Gates | Sales owns volume benefits; escalation | – | Sensitivities incl. 0% / 25% sellable, voorzichtig, downside, stop cost | € 6,0 mln people costs | §2, App. G | Slide 3 |
| Risk with COBIT in plain language | Track 03 | Names + meaning per objective | Zones, control chain | Cost lines | Skills as a risk | §4, App. D, F | Slide 6 |

## 4. Change log per C-ID

| ID | Change | Files touched | Status |
|---|---|---|---|
| C1 | 2027 is a foundation and security-baseline year; batch 1 in Q3 2027 | `sync/01`, `02`, `03`, `05`, `model_v7.py`, `04b`, `canonical-facts.md`, `besluiten.json` (decision 3), `common.py` (roadmap), PoV §2/§4/§5/§8, deck slides 1, 3, 9, 10, BC V7 PDF | done |
| C2 | PoV proposals from the attachment | `sync/pov-change-proposal.md` | **not applied**: no attachment received; user decision "laat maar" (4 Dec 2026) |
| C3 | RACI out of the paper | PoV (old App. E removed; §3 in prose); RACI stays in `sync/02` | done |
| C4 | One OEE definition (availability × performance × quality, group definition), no double count | `sync/02`, `03`, `model_v7.py`, PoV §2/§6/App. G, deck slides 2–4 | done |
| C5 | Gate appendix for decision 3 | `sync/02` §2.2, `model_v7.py` gate table, PoV App. E, `common.py` gate diagram | done |
| C6 | Sales in governance; owner of volume benefits; 0% / 25% sellable scenarios | `sync/02` §2.1/§2.3/§2.5, risk 10, `model_v7.py`, decision 2, PoV §2/§3, deck slides 3, 5 | done |
| C7 | OT incident response and recovery | `sync/01` track 03, `02` row 12 + §2.9, `03` §3.10, `05` tabletop, V7 cost lines, decision 4, PoV §4/§5, deck slides 6, 9 | done |
| C8 | One AI autonomy table | `sync/02` §2.8 = `03` §3.8 (checked by script), `common.py` `AI_ROWS`, PoV §5, deck slide 7 | done |
| C9 | Case facts vs group input vs assumptions | `sync/round-2-source-check.md`, tags *casus / groep / aanname* in PoV and deck, PoV App. H register; skills gap labelled case fact | done |
| C10 | Remove draft text ("open voor de groep", build notes, V5 history) | PoV, deck (search: 0 hits) | done |
| C11 | COBIT in plain language | `sync/02` §2.6/§2.11, PoV §4 + App. D, deck slide 6 | done (owner/practice/metric per objective not added) |
| C12 | Runway one batch ahead | `sync/01`, `03` §3.4, V7 (IDMZs of all plants in tranche 1), PoV §5, deck slides 7, 9 | done |
| C13 | Maximo and work-order sequence | `sync/03` §3.7, runway 2027, V7 cost line, `05`, PoV §6, deck slide 4 | done |
| C14 | Bottom-up segmentation costing | `model_v7.py`, `04b`, PoV App. G/H | done |
| C15 | NIS2 (Art. 20, 21, 23; Cbw) | `sync/01` tracks 03/04, `02` row 13 + §2.10, `05` board training, V7 lines, decision 4, PoV §4, deck slide 6, `context/sources.md` | done |
| C16 | Exposure windows per plant and year | `sync/02` residual-risk table, `common.py` `exposure_table()`, PoV §4/App. F, deck slide 6 | done |
| C17 | Jump host tested before tunnels close; IT→OT control chain | `sync/01` §R2.6, `02` rows 2, 4, 14, `03` §3.9, V7 cost line, architecture diagram, PoV §4/§5/§8, deck slides 7, 10 | done |
| 2b | Benefit assumptions raised to reach 2,9 jaar (user request, 4 Dec 2026) | `model_v7.py`, `model-v7.json`, `04b` (section "Round 2b"), `canonical-facts.md`, `01`, `02`, `06`, `context/sources.md`, BC V7 PDF, PoV, deck | done; earlier assumptions kept as "voorzichtig"; OI-R2-11 open |
| 2c | Four fixes after the agent review (user request, 4 Dec 2026): (1) "op verzoek van de groep" removed; the 70% OEE target is now argued from rising demand (case) and called ambitious, the cautious case stays as sensitivity; (2) NIS2 as a present duty: the board accepts its duties now, precautionary registration and reporting process from January, legal check of the category in Q1 (decision 4 reworded); (3) jump host: central and redundant in the group DMZ from February, an access firewall per plant from Q2 (batch 2: the firewall pair of the later IDMZ placed early, same budget), tunnels closed in all plants by end Q3, off by default until then, break-glass with two people; (4) AI category B: the AI never writes into the PLC; a fixed PLC function with hard limits, one guarded write conduit per line, fail-safe to the local setting, three binding approvals (safety, OT change, CISO), G2 defined, compressed air stays category A | `sync/01`, `02`, `03`, `canonical-facts.md`, `besluiten.json`, `model_v7.py` (register text only; figures unchanged), `build-board-pdf-v7.py`, `common.py`, `build_pov.py`, `build_deck.py`, `build_google_pptx.py`; PoV, deck, BC V7 PDF and Google files rebuilt | done; closes review findings A-N1 (wording part), A-N7, C-N2, C-N4, B-N2, B-N3, B-N5, B-N6 (decision column still short on the slide) |

**Decisions.** The five decisions come from `sync/besluiten.json` and are word-for-word identical in the PoV, slide 1 and slide 10 (string comparison in `check_round2.py --exports`). Decisions 2, 3 and 4 changed (see `sync/06-sync-gate.md`); 1 and 5 did not. In round 2c decision 4 was reworded on NIS2: "De Raad stelt de OT-risicobereidheid vast, aanvaardt nu de NIS2-bestuursplichten en laat Buderus uit voorzorg registreren."

**Sources.** The IEA figure was corrected from "3–10%" to the figure in the cited report (≈ 8% energy saving in light industry by 2035). The WEF figures were removed because the WEF source does not support them (`sync/round-2-source-check.md`).

## 5. Round-1 open items

| # | Item | Status after round 2 |
|---|---|---|
| OI-01 | Roadmap wording and subtitle sign-off | open (group); subtitle updated to V7 |
| OI-02 | Roadmap image re-export | open (cosmetic) |
| OI-03 | Decision 3 € 48 mln | replaced by OI-R2-09 (€ 55,3 mln) |
| OI-04 | RvC budget amount not in the case | open |
| OI-05 | Steering Group chair | open (shown as proposal) |
| OI-06 | Board composition | closed: "Raad van Bestuur" used throughout |
| OI-07 | Budget tolerance for escalation | open |
| OI-08 | Platform product | open ("pattern now, product later") |
| OI-09 | MES template product | open |
| OI-10 | 120 lines / 10 plants | closed for labelling (C9: *groep*, working hypothesis); confirmation still open |
| OI-11 | Gartner list verification | partly: all ten names confirmed through snippets of the press release (`sync/round-2-source-check.md`); the page itself could not be opened |
| OI-12 | Gartner top-3 choice | open (group decision; Preemptive Cybersecurity shown as alternative) |
| OI-13 | Champion capacity 0,5 fte | open |
| OI-14 | Works council (OR) | open |
| OI-15 | BAM classification of "onderhoud plannen" | open |
| OI-16 | Poort 1 on few months of data | open, sharper: now 3–5 months (OI-R2-02) |
| OI-17 | Benefits are assumptions | closed for labelling (App. H register); pilot baseline still to collect |
| OI-18 | APA details | partly: new sources complete; older A/F entries unchanged |
| OI-19 | Older files with superseded values | open (not edited under the version rule) |
| OI-20 | Export style vs DESIGN.md | open (cosmetic) |
| OI-21 | Branch | closed: pushed to `main` |
| OI-22 | Thematic body instead of three arguments | open (accepted form; §1 now gives the alternatives) |
| OI-23 | Two board decks (v3 and export) | open (blocks) |

## 6. New open items (round 2)

Severity: **blocks** = settle before 16 December; **high** = a jury question the group must be able to answer; **should fix**; **cosmetic**.

| # | Item | Severity |
|---|---|---|
| OI-R2-01 | Phase label 2027: "Fundament & bewijzen" or "Veilige basis & eerste bewijs" | should fix |
| OI-R2-02 | Poort 1 in December 2027 rests on 3–5 months of batch-1 data; alternative Q1 2028 | should fix |
| OI-R2-03 | Delivery capacity in 2027 (IDMZ ×10, 18 XP cells, monitoring) | should fix |
| OI-R2-04 | NIS2 scope is an assumption ("important entity"); legal scope check needed | should fix |
| OI-R2-05 | Sales owns the output lever, not the whole case. Confirm | cosmetic |
| OI-R2-07 | Pilot plant has no Maximo in the as-is | cosmetic |
| OI-R2-08 | COBIT names: check the remaining titles against the course material | cosmetic |
| OI-R2-09 | Decision 3 is € 55,3 mln | **blocks** |
| OI-R2-10 | Segmentation and baseline costs are own estimates | should fix |
| OI-R2-11 | Raised benefit assumptions (OEE 70% above the 60–67% benchmark, 60% sellable): the group must defend 2,9 jaar and the voorzichtig 3,9 jaar to the CFO | **high** |
| OI-R2-12 | C2 not applied: if the group still has the PoV proposals, they come in a round 3 | cosmetic |

Reviewer findings from phase 4 are in `02-agent-review.md` and `03-case-objectives.md`.
