# Storyboard

Concept: **one line.** The case starts with sensor data from the pilot plant, so the film opens on a single live signal trace. That trace is the spine of the film. It fans out into ten plants, flattens into the programme's zero line, dips red as the three tranches are invested, rises as the batches go live, and crosses zero at payback, which is the climax. The five decisions follow as the ask.

All on-screen text is in `src/content.en.json` and every figure in `src/data/buca.json` (model V7). Source keys used below: D = board deck round 4 (`exports/buderus-board-deck.html`), CASE = `CASE.md`, CF = `sync/canonical-facts.md`.

## Film: 60 seconds, no sound

On 15 December the film was condensed to 60 s: it is still authored on the 102 s clock below, and each shot is replayed faster in its new duration (signal 3 · title 3.5 · market 4 · pitch 5 · tension 3 · stake 4 · complication 3.5 · answer 4.5 · tranches 4.5 · payback 6 · value 3.5 · baseline 4 · governance 3.5 · people 3 · ask 5 seconds). New shot times are in `src/content.en.json`.

On 15 December two shots were added after the title (11–23 s); every later shot moved 12 s later than the times in the table below.

| # | Shot | Time | Text | Picture | Source |
|---|---|---|---|---|---|
| 2a | market | 11–16 | The heat-pump market is turning. / Competitors are not waiting. [scenario · fiction] | Our demand curve dips to “Now”; three red dashed rival curves rise ahead of it | Dramatised scenario; company-reference.md (market dip after 2023) |
| 2b | pitch | 16–23 | Every heat pump must cost less to build and to serve. · *Lower cost to serve → a sharper price → more heat pumps sold* [assumption] | Four cards: the innovations, each with why it matters | D slide 4; model levers |


| # | Shot | Time (s) | On-screen text (≤ 8 words) | Visual | Motion | Source |
|---|---|---|---|---|---|---|
| 1 | signal | 0–5 | It began with one signal. · caption *Pilot plant · sensor data · online* [case] | Black. One sensor trace runs left to right across the stage, with a live head dot | Draw; line reveal | CASE Situation |
| 2 | title | 5–11 | One digital foundation, local control · caption *CIO Point of View · Executive Board, 16 December 2026* | The trace dims and keeps running underneath the title | Line reveal; light sweep across the title | D title |
| 3 | tension | 11–17 | Standardise for the group. Respect every plant. · caption *10 plants · 120 lines* [group] | The trace splits into ten traces, one per plant, each slightly different | Draw (ten paths, staggered) | CASE core tension; CF §1 |
| 4 | stake | 17–23 | The pilot proved what sensor data can do. · *Alert → Planner confirms → Work order* [case] | The pilot trace shows an anomaly; a marker flags it, then three steps follow | Draw; productive state change on the marker | CASE; CF §4 Maximo sequence |
| 5 | complication | 23–28 | But it does not scale by itself. · caption *Flat networks · supplier tunnels · 18 lines on Windows XP* [group] | The ten traces become ten plants, all wired to each other in a flat red mesh | Draw (mesh), red | D slide 1 |
| 6 | answer | 28–36 | Shared foundation. Local control. | The mesh is removed. A three-layer diagram draws itself: platform on top, an OT-DMZ per plant, machine control local | Wipe along grid columns; draw | D slide 7; decision 1 |
| 7 | tranches | 36–45 | €55.3m. Three tranches. Each behind a gate. | The diagram folds into a zero line with years 2027–2031. Three investment bars drop below the line; gate markers open before bars 2 and 3 | Spring (bars), count-up | D slides 3, 10; model `invest_year` |
| 8 | payback | 45–56 | Payback in 2.9 years. · *Deepest point −€30.6m* · *€98.8m by 2031* [assumption] | The cumulative cash-flow line draws from the zero line. Area below zero turns red, above zero green. Batch events light up on the line. The crossing point gets a marker | Draw; spring on the payback marker; count-up; light sweep | D slide 3; model `cum`, `payback` |
| 9 | value | 56–62 | Only if Sales sells the extra volume. · KPIs €57.8m a year, NPV €66.6m [assumption] | Two KPI tiles spring up beside the curve | Spring; count-up | D slide 3 |
| 10 | baseline | 61–67 | 2027: a security baseline in all ten plants. · caption *Cyber risk high/high today · low/medium by end 2029* | Ten plant tiles get an OT-DMZ outline one after another; beside them the risk matrix in miniature, where risk 1 moves from high/high (red) to low/medium (green) once the shields are in | Draw (outlines); dot travels across the matrix | D slides 6, 9, appendix A4 |
| 11 | governance | 68–73 | Value, risk, readiness. The plant keeps a veto. | Three inputs flow into one gate; a plant badge holds a veto | Draw (flow); productive state change | D slide 5 |
| 12 | people | 73–78 | What touches the machines, we build ourselves. · caption *A central team plus a champion in every plant* | A central node plus one champion dot in each of the ten plants, connected | Draw | D slide 8 |
| 13 | ask | 78–90 | Five decisions today. · caption *€21.1m released today* | The five decision titles (word for word from `sync/besluiten.json`) spring up one by one and hold | Spring (only here and in the business case) | besluiten.json; D slide 2 |

The full decision text is on the end card. The film shows only the titles, because a shot holds eight words at most.

## Keynote: 10 slides, mirroring the board deck

Each headline is the deck title, word for word. Numbers are tokens filled in from the model. Builds advance with → / PageDown.

| Slide | Headline (= deck title) | Builds |
|---|---|---|
| 1 | Competitors are not waiting: four innovations cut our cost to serve … | 1 headline + signal · 2 Why now [scenario] · 3 What · 4 Why it matters [assumption] · 5 How |
| 2 | We ask five decisions that release €55.3m … | 1 headline · 2 four KPI tiles spring (count-up) · 3 five short decisions |
| 3 | €55.3m pays back in 2.9 years, but only if Sales … | 1 headline + tranche bars · 2 cumulative curve draws · 3 payback marker · 4 sellable-share bars (60 / 25 / 0%) |
| 4 | Predictive maintenance (€27.8m) and live OEE (€19.6m) … | 1 headline · 2 waterfall of four use cases to €57.8m, each with why it matters · 3 Gartner top 3 |
| 5 | Each tranche is released only after a gate … | 1 headline · 2 value / risk / readiness → gate · 3 Steering Group → Board → four outcomes · 4 vetoes |
| 6 | The security baseline takes every plant out of high/high … | 1 headline + risk matrix with all ten risks and a legend with their names · 2 risk 1 in focus: three batch markers at high/high, Dec 2026 column · 3 markers move to end 2027 · 4 markers reach low/medium by end 2029 · 5 bridge to section 05: what architecture (slide 7) and org design (slide 8) must solve for, with risk numbers |
| 7 | An OT-DMZ in every plant closes the gap … | 1 headline · 2 as-is: five limitations, each with what resolves it · 3 line and plant levels (local) · 4 OT-DMZ · 5 group platform |
| 8 | A central team plus a champion in every plant … | 1 headline · 2 build / buy / borrow · 3 champions in ten plants · 4 org chart: central (CIO, release train, data and AI team, platform teams, A&SB; CISO independent) and local (plant manager, champion, maintenance and operators, OT engineer) |
| 9 | First the security baseline in ten plants; … | 1 headline + quarter grid · 2 baseline · 3 batch 1 · 4 next batches and legacy behind gates · 5 programme governance: Board, Steering Group, who can stop, release train, plants, escalation · 6 the same governance in SAFe terms: portfolio (LPM), release train, teams, cadence |
| 10 | With five decisions today, the security baseline starts … | 1 headline · 2 five decisions · 3 January / February / March |

Pacing for 12 minutes: about 70 seconds per slide, 3–4 builds each, so about one build every 20 seconds. The film takes 1.5 minutes before slide 1, which brings the total to 13.5 of the 15 minutes.

Notes (`N`): the deck has no speaker notes in round 4, because they were removed at the group's request. The notes overlay shows short English notes written from the same deck slide; each names its slide in `content.en.json`.

## End card

"Five decisions we ask today", with the five decisions in full, word for word, held during Q&A.

## Backup scenes (from the overview grid `G`)

| # | Scene | Content | Source |
|---|---|---|---|
| B1 | Gates and targets | Gate 1 and gate 2, three criteria each, tranche amounts | D A3 |
| B2 | Sensitivity | Tornado of payback per scenario, NPV on the right | D slide 3, model sensitivity |
| B3 | Downside | Downside cumulative line (8 years) as a ghost behind the base case; stop-at-gate-1 exposure | model `downside`, `stop_gate1` |
| B4 | Risk limits | AI category A / B / never | D A5, decision 4 |
| B5 | Roadmap | Ten plants light up by quarter, gates as markers | D slide 9 |
| B6 | Risk matrix | 3×3 likelihood × impact grid; ten numbered risks drop into their cells, then the list | D appendix A4 (exports/src/common.py RISKS) |
| B7 | Risks and COBIT 2019 | Each risk with its two COBIT 2019 objectives by name | D appendix A4 |

## The risk matrix as a thread

The risk matrix (deck appendix A4, ten risks) runs through the story: the film shows it in miniature in the baseline shot, slide 6 opens with the full matrix and then follows risk 1 per batch, and backups B6 and B7 give the list with measures and COBIT 2019 objectives. Colours by level: red = high/high, yellow = one high plus one medium, blue = score 2, green = low.
