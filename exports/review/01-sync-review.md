# 01 · Sync review

Editor-in-chief log for the Buderus case export, 3 December 2026. It covers the source sync (phase 0–1), the deliverables (phase 2) and the open items that remain for the group.

- Branch: `claude/hopeful-babbage-q1ekur`. The prompt asked for `case-export/<date>`, and `AGENTS.md` says push to `main`. This session can only push to the branch above, so all commits are there. Merging to `main` is the group's choice.
- Language: board-facing deliverables are in Dutch; review files are in English.
- Hierarchy used for conflicts: roadmap > governance/risk > architecture > business case V6 > people.

## 1. What was exported

| Deliverable | File | Check |
|---|---|---|
| D1 Point of View | `exports/buderus-point-of-view.pdf` (source `.html`, generator `exports/src/build_pov.py`) | Body 7 A4 pages (limit 6–8), appendix A–H, 12 pages total |
| D2 Board deck | `exports/buderus-board-deck.pdf`, `.pptx` (image per slide + Dutch speaker notes), `.html` (generator `exports/src/build_deck.py`) | Exactly 10 slides, 1280×720, body text ≥ 21,5 px (≈ 16 pt) |
| Business case V6 | `deliverables/business-case/v6-business-case-board.pdf` / `.html`, model `model_v6.py`, output `sync/model-v6.json` | 6 pages; V5 untouched |
| Sync files | `sync/00-inventory.md` … `sync/06-sync-gate.md`, `sync/canonical-facts.md`, `sync/besluiten.json` | See below |
| Shared visuals | `exports/src/common.py`: architecture (Purdue), roadmap, gate flow, cash-flow chart | One diagram set used by PoV and deck |

## 2. Storyline thread

The same thread runs through every step and both deliverables.

| Thread | Roadmap (01) | Governance & risk (02) | Architecture (03) | BC V6 (04) | People (05) | PoV | Deck |
|---|---|---|---|---|---|---|---|
| One board choice: standardise the foundation, plants apply it locally, scale after proof | Subtitle and three phases | Bodies and mandates | Hybrid, federated | Tranches per batch | Central team + champions | Thesis box, decisions | Slides 1, 2 |
| Three batches, two gates (waarde · risico · gereedheid) | Batch row, poort 1 end 2027, poort 2 end 2028 | Gate table; SG advises, board releases | Runway one batch ahead | € 15 / 23 / 10 mln | Learning per batch | §2, §3, §8 | Slides 3, 5, 9 |
| Local control stays local | Track 03 | Plant go/no-go, CISO block | PLC/SCADA/MES local, IDMZ | Cost of local MES template | OT-engineer per plant | §4, §5, §6 | Slides 5, 6, 7 |
| Use-case sequence 2027 PdM + OEE → 2028 quality → 2029 energy | Track 01 | G0–G3 inside batches | Runway features | Coverage per lever | Training per batch | §2, §8 | Slides 4, 9 |
| CFO lens: payback, NPV, downside, stop cost | Gates | Escalation on budget deviation | — | Sensitivities, downside, stop after poort 1 | € 6 mln people costs | §2, App. G | Slide 3 |
| Risk with COBIT 2019 | Track 03 | 7 R8 topics + privacy, mapped | Zones and conduits | Security and continuity test costs | Skills as a risk | §4, App. D, F | Slide 6 |

## 3. Canonical facts check

Checked with a script against `sync/canonical-facts.md` and `sync/model-v6.json` (all deliverable figures are generated from the same model file, so they cannot drift).

| Fact | Canonical | PoV | Deck | V6 PDF |
|---|---|---|---|---|
| Investment, tranches | € 48 mln; 15 / 23 / 10 | ✓ | ✓ slides 1, 3, 10 | ✓ |
| Benefits at full roll-out | € 37,9 mln/yr from 2030 | ✓ | ✓ slides 2, 3, 4 | ✓ |
| Benefits 2027–2029 | 3,5 / 18,6 / 34,0 | ✓ | not shown (chart shows net) | ✓ |
| Net cash flow | −16,0 / −11,4 / 16,0 / 29,4 / 29,4 | ✓ | ✓ slide 3 | ✓ |
| Payback | 3,4 jaar (voorjaar 2030) | ✓ | ✓ slide 3 | ✓ |
| NPV 5 yr at 8% | € 29,8 mln | ✓ | ✓ slide 3 | ✓ |
| Sensitivities | 4,7 / 4,1 / 4,5 / 4,0 jaar | ✓ | ✓ first three (cost +25% only in PoV) | ✓ |
| Downside | 6,8 jaar, NPV5 −30,7 | ✓ | speaker notes slide 3 | ✓ |
| Stop after poort 1 | € 16–22 mln | ✓ | ✓ slide 3 | ✓ |
| Per use case | 16,9 / 10,6 / 8,0 / 2,4 | ✓ | ✓ slide 4 | ✓ |
| OEE | 65% → 68% | ✓ | ✓ slide 2 | ✓ |
| Lines | 120, of which 18 legacy | ✓ | ✓ | ✓ |
| Superseded values (€ 37 mln, € 24 mln, 2,5 jaar, "golf", "fase 1", central MES, Solution Train, "SG beslist") | must not appear | 0 hits | 0 hits | — |

**Five decisions.** The text comes from one file, `sync/besluiten.json`. A string comparison confirms that all five are word-for-word identical in the PoV, slide 1 and slide 10.

**Decision 3 amount.** The decisions image (`sync/inputs/vijf-besluiten-crop.png`) and V5 say € 37 mln. V6 says € 48 mln. The higher amount comes from the roadmap ordering and from costs V5 did not include (bridge in `sync/04-buca-v5-v6-bridge.md`). The deliverables use € 48 mln. The image is unchanged.

## 4. Changes made

| Step | Change | Why |
|---|---|---|
| 1 Roadmap | Fixed wording on five cells ("Sturen op de uitrol", "Poorten op waarde, risico en gereedheid", "Standaardlijnen in alle fabrieken", "Legacy-lijnen isoleren en moderniseren", "Vaardigheden borgen") | Reviewer note "verify wording phrasing" |
| 1 Roadmap | Added key-outcome subtitle: "Van één pilot naar 120 gekoppelde lijnen in drie batches: OEE van 65% naar 68%, € 37,9 mln baten per jaar bij volledige uitrol, elke stap achter een poort." | Reviewer note "Add key outcome in subtitle" |
| 2 Governance | SG advises at a gate; the board releases each tranche; plant go/no-go cannot be overruled; CISO can block | The roadmap gates the money, so the board must hold the tranche decision |
| 2 Governance | G0–G3 placed inside each batch | Resolves the clash between use-case gates and batch gates |
| 3 Architecture | MES local from a group template; one ART "Digital Operations" | Continuity (case) and programme size |
| 4 BC | V5 → V6: € 48 mln, payback 3,4 jaar, NPV5 € 29,8 mln; sensitivities, downside, stop cost | Follows the roadmap sequence and adds € 11 mln of missing costs |
| 5 People | No change to V6; people costs € 6,0 mln confirmed | Costs already in V6 |
| Deliverables | Carbon style, IBM Plex Sans (woff2, OFL) in `exports/assets/fonts` | Prompt; DESIGN.md (sober palette, no web fonts) still applies to repository pages |

Process note: `model_v6.py` (the calculator) was committed with phase 0, before step 4. The V6 document and its figures were produced after steps 1–3 were done, so the order of decisions was kept.

## 5. Conflicts resolved

| # | Conflict | Sources | Resolution (by hierarchy) |
|---|---|---|---|
| C1 | Steering Group "decides" vs board releases money | Deck v2 vs roadmap/governance proposal | SG advises; board decides |
| C2 | Four phases / three waves / G0–G3 | Deck v2, V5, governance | Three batches, two gates; G0–G3 inside batches |
| C3 | Energy use case in 2027 or 2028 | V5, architecture deck v1 | 2029 (roadmap) |
| C4 | Central MES (Amsterdam) | Architecture/OEE deck | MES local from a group template |
| C5 | Solution Train with 4 ARTs | Architecture/OEE deck | One ART at this scale |
| C6 | Board composition, COO | Governance proposal; not in case | "Raad van Bestuur"; COO kept as proposal only (open) |
| C7 | Decision 3: € 37 mln | Decisions image, V5 | € 48 mln (V6) |
| C8 | Design: DESIGN.md palette vs Carbon/Plex | Repo vs prompt | Prompt wins for exports |
| C9 | Branch `case-export/<date>` / `main` vs session branch | Prompt, AGENTS.md, harness | `claude/hopeful-babbage-q1ekur` |
| C10 | Segmentation mapped only to DSS05 | Risk analysis | APO13, DSS05, BAI10 |
| C11 | "Golven" on the risk slide | Risk slide v2 | Batches |

## 6. Open items

Severity: **blocks** = must be settled before 16 December; **should fix** = weakens the PoV if left; **cosmetic** = tidy-up.

| # | Item | Owner (suggested) | Decision needed | Severity |
|---|---|---|---|---|
| OI-01 | Group sign-off on the roadmap wording fixes and subtitle | Group | Accept or change the five cells and the subtitle | should fix |
| OI-02 | Is the roadmap image itself updated to match? | Roadmap author | Re-export the roadmap from the Google Slides deck | cosmetic |
| OI-03 | Decision 3 is now € 48 mln, not € 37 mln | Group + "CFO" role | Accept V6, or cut scope back to € 37 mln | **blocks** |
| OI-04 | RvC-approved budget amount is not in the case | Group | State an assumption; if under € 48 mln, tranche 3 becomes a separate decision | should fix |
| OI-05 | Steering Group chair (proposal: COO/Operations director, CIO vice-chair) | Group | Choose chair | should fix |
| OI-06 | Board composition / does Buderus have a COO? | Group | Use "Raad van Bestuur" or name roles | cosmetic |
| OI-07 | Budget tolerance for escalation (proposal > 10% of a tranche) | Group | Set the threshold | should fix |
| OI-08 | Platform product open until Q1 2027 review | Group | Accept "pattern now, product later" or name a shortlist | should fix |
| OI-09 | MES template product (Wonderware / Hydra / other) | Albert / group | Name or leave open | cosmetic |
| OI-10 | 120 lines / 102 standard / 18 legacy and 10 plants are group assumptions | Group | Confirm or replace | should fix |
| OI-11 | Gartner 2026 list taken from search results; gartner.com was unreachable from this session | Anyone with browser access | Verify the ten trends and the citation against [the Gartner article](https://www.gartner.com/en/articles/top-technology-trends-2026) and [the press release](https://www.gartner.com/en/newsroom/press-releases/2025-10-20-gartner-identifies-the-top-strategic-technology-trends-for-2026) | **blocks** |
| OI-12 | Top 3 choice: Physical AI, AI Security Platforms, DSLM (alternative: Preemptive Cybersecurity) | Group | Confirm the three | should fix |
| OI-13 | Champion capacity 0,5 fte per plant | Group | Confirm | cosmetic |
| OI-14 | Works council (OR) consultation on training, roles and camera use | Group | Add to the 100-day plan or not | should fix |
| OI-15 | BAM: is "onderhoud plannen" Common or Specialized? | Group | Decide the classification | cosmetic |
| OI-16 | Poort 1 rests on at most six months of data from batch 1 | Group | Accept, or move poort 1 to Q1 2028 | should fix |
| OI-17 | Benefits are assumptions and benchmarks; the case gives no pilot figures | Group | Keep the label; collect pilot baseline in February | should fix |
| OI-18 | APA details missing for some sources (A1–A3, F1–F3 in `context/sources.md`) | Eric / group | Complete the references | should fix |
| OI-19 | Older files still show superseded values: V5 (history), deck v2 (€ 24 mln, four phases), architecture deck v1 (energie 2028, 20/12/5), risk slide v2 ("golven"), workpage (four phases), glossary ("golf", 2,5 jaar), architecture/OEE deck (central MES, Solution Train) | Eric, Albert, group | New versions where these are still used | should fix |
| OI-20 | Export style (Carbon, Plex) differs from DESIGN.md | Group | Keep for the jury, or switch to a Nyenrode template | cosmetic |
| OI-21 | Session branch instead of `main` / `case-export/<date>` | Repo owner | **Done 3 Dec 2026**: merged to `main` | – |
| OI-22 | PoV body is thematic (§2–§8), not three named arguments, and has no separate conclusion (pov-check, `01b-pov-check.md`) | Group | Restructure into three arguments + conclusion, or accept the thematic form | should fix |

Reviewer findings from phase 3 are in `02-agent-review.md` and `03-case-objectives.md`; they are not folded into this list.

## 7. Consistency with board deck v3 (added 3 December 2026)

`deliverables/presentation/v3-board-presentation.pptx` reached `main` after the export was built. It applies the group's governance proposal to deck v2. The exports and sync files now match v3 on governance.

| v3 governance point | Before | Now (PoV §3, App. E, deck slide 5, sync 02, canonical facts) |
|---|---|---|
| Steering Group chair shown as *proposed* (COO) | PoV: "Open voor de groep: … COO of Operations-directeur" | "Voorgesteld: COO voorzitter, CIO vicevoorzitter" (CIO vice-chair from the governance proposal) |
| Architecture & Security Board rules on time-bound exceptions, after the CISO confirms residual risk is within appetite | Exceptions, without the CISO step | Added |
| Business owner accountable for outcome, adoption and realised benefits; Finance validates before each gate | RACI: Finance A for benefits, plant A for adoption | RACI gains a business-owner column; business owner A for benefits and adoption, Finance A for validating the case and measurement method |
| OT/Engineering can pause a test | Not stated | Added |
| One central register for decisions, risk owners and exceptions | Not stated | Added |
| Five escalation lines in v3 wording | Slide 5 had four lines; PoV routed plant risk to Operations and the CIO | Five lines, identical in the PoV and slide 5 |
| PI planning takes no investment or risk decisions | Not stated | Added |
| A use case that misses its criteria is adjusted, limited, postponed or stopped | Not stated | Added |
| Decision 4: "safety and continuity lead" | Missing | Decision 4 now opens with "Veiligheid en continuïteit gaan voor." (`sync/besluiten.json`; identical in the PoV, slides 1 and 10, and V6, checked by script) |

**Kept different from v3, by the hierarchy** (roadmap > governance > architecture > business case):

| Point | v3 | Exports | Why |
|---|---|---|---|
| Business case | € 24 m, ≈ 4,5 years (BC v2) | € 48 m, 3,4 years (BC v6) | V6 follows the leading roadmap |
| Roadmap | Four phases, gate per phase | Three batches, two gates; G0–G3 inside each batch | The roadmap is the leading source |
| Decision 3 gate criteria | Financial, technical and safety criteria | Waarde, risico en gereedheid | Roadmap wording; same intent |
| Language | English | Dutch | Prompt: board-facing output in Dutch |

New open item:

| # | Item | Owner (suggested) | Decision needed | Severity |
|---|---|---|---|---|
| OI-23 | Two board decks exist: v3 (English, BC v2, four phases) and the export (Dutch, V6, three batches). Their governance is now the same | Group / v3 deck owner | Choose one line as presentation v4 | **blocks** |

The agent review (`02`, `03`) was done on the version before this alignment. The governance changes above partly address reviewer remarks (the chair shown as a proposal, security disputes routed through the Steering Group to the board). Gate thresholds and the bounded veto are still open.
