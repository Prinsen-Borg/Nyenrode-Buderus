# 02 · Agent review

Three independent reviewers each received only the case text (prompt section 2), the Point of View and the board deck. They had no access to the repository, the sync files or the web. The process ran in three steps:
1. Round 1: each reviewer reviewed alone.
2. Round 2: each reviewer read the other two reviews and responded.
3. Second exchange: each reviewer gave a final position on six open disagreements, then signed a joint statement drafted by the editor and proposed edits to it.

The reviewers' findings are reproduced in full below and are not softened. The deliverables were **not** changed in response to the reviews.

## Outcome at a glance

| Reviewer | Round 1 | Round 2 | Final verdict |
|---|---|---|---|
| A · IT strategy professor | ready after fixes, 7,0 | 6,5 (B's runway finding) | ready after fixes, 6,5 |
| B · IT/OT enterprise architect | ready after fixes, 6,5 | 6,0 (C's sequencing and tunnel findings) | ready after fixes, 6,0 |
| C · OT cyber lead | ready after fixes, 6,5 | 6,5 (would drop to 6 if only labels are fixed) | ready after fixes, 6,5 |

## Joint statement (signed by A, B and C)

The text below is the editor's draft with all six signed edits merged in (A: 2, B: 2, C: 2). None of the edits conflicts with another.

> The three of us judge the Point of View and the board deck **ready for the board after fixes** (scores 6,0–6,5 of 10). The position is clear and the architecture choice is sound: hybrid and federated, an IDMZ as the only IT/OT bridge, control and MES local, AI advising only. The CFO case is honest and checks out arithmetically.
>
> Three fixes are needed before 16 December, in this order.
>
> **First, re-sequence 2027 as a runway and security-baseline year.** This means:
> - passive OT monitoring in all plants and cell isolation of the 18 XP lines, budgeted in tranche 1;
> - the batch-2 runway and a minimal Maximo link, funded from tranche 1;
> - OEM tunnels closed only after a redundant jump-host and new contracts are in place.
>
> Update the tranche split, benefit timing and payback accordingly (no bottom-up re-costing needed).
>
> **Second, make decision 3 decidable.** This requires:
> - a harmonised OEE definition;
> - three to five gate thresholds, including security exit criteria;
> - Sales named as owner of the sellable-output assumption (€ 23,5 mln of € 37,9 mln);
> - a bounded plant veto.
>
> Time-limited risk acceptances and exceptions carry expiry dates. Security disputes escalate via the Steering Group to the board; continuity disputes go via the COO.
>
> **Third, label every fact the case does not give as a working hypothesis** to be confirmed by the January OT baseline, and remove all draft text.
>
> We also ask for an OT incident-response and recovery block (offline PLC backups, RTO/RPO per line class, a tabletop exercise). Under decision 4, we ask the board to confirm NIS2 applicability, adopt the OT risk appetite and own time-limited risk acceptances. Finally, we ask the team to state which AI actions (energy switching, quality rejects) are human and which are PLC-integrated under OT change control.

## Where the reviewers agree and disagree

| Topic | A | B | C | Resolved? |
|---|---|---|---|---|
| Non-case facts stated as case facts | ✓ found | ✓ found | ✓ found | Agreed: label as working hypotheses |
| Runway not one batch ahead; Maximo link after the use case needing it | missed, then agreed | ✓ found | agreed, strengthened | Agreed: re-sequence 2027 |
| Risk #1 left open in 7 plants; XP isolation in 2029 | agreed | agreed, corrected cost | ✓ found | Agreed: monitoring + XP cell isolation in 2027, budgeted |
| Gate thresholds | ✓ found | ✓ found (with OEE definition) | ✓ security exit criteria | Agreed |
| Plant veto unbounded | ✓ found | agreed (expiry dates) | ✓ "stop without push" | Agreed: security → SG → board; continuity → COO |
| Incident response / recovery, NIS2 | missed | missed | ✓ found | Agreed: IR block; NIS2 as one row + clause in decision 4 |
| COBIT depth | capability levels, EDM01 | owner/practice/metric for 5–6 objectives | owner/practice/metric first, DSS02 | Agreed: owner, practice, metric; levels optional |
| SAFe portfolio level | LPM, epics | one sentence: tranche = guardrail | sided with B | Agreed: one sentence |
| Slide 10 repeats the decisions | keep bookend | drop | keep bookend | B conceded: keep, condense to one line each, add dependency view |
| Business case after re-sequencing | one sensitivity | recalculate | recalculate | A conceded: update tranches, timing, payback |
| Gartner on slide 4 | wrong pairing, weak #3 | wrong pairing, but keep (R10) | swap #3 only if tied to a measure | Open: group decides |
| Write-back inconsistency (energy switching, quality reject) | added to statement | ✓ found | agreed | Agreed |
| Works council / worker monitoring | ✓ found | — | ✓ found | Agreed, low effort |

---

# Reviewer A · IT strategy professor (Nyenrode)

## Round 1


### 1. Verdict: ready after fixes, 7/10

The position is clear, it answers the core tension with one cut ("centraal wat gedeeld kan worden, lokaal wat moet blijven draaien"), and the business case is honest and arithmetically correct. But invented plant facts are presented as case facts, the gates have no thresholds, draft artefacts remain, and the frameworks are listed more than used.

### 2. Feedback per deliverable

#### PoV paper (7 pages of body text plus appendices A–H)

**Strengths**
- It is a real position paper. The standpoint and the five decisions are on p.1, the rejected alternatives are in §1 (p.2), and it ends with a call to action (p.7).
- The CFO lens is mature (p.2–3). It shows the V5→V6 cost increase, a payback of 3.4 years that I checked (the cash flows and NPV €29.8 mln reconcile), sensitivities, a downside of 6.8 years and a capped loss after batch 1.
- Governance (§3, Fig. 2, app. E) separates advising, funding, standards, the local stop and the CISO block, and names five escalation lines (p.3–4).
- The risk table (p.4) covers every risk topic in the case, each with a measure, timing and COBIT objective, and the residual risks are stated honestly.
- The Business Activity Model (app. B) is actually used to justify the cut.

**Weaknesses**
- **Facts and assumptions are mixed.** Ten plants, 120 lines, 18 XP/Profibus lines, flat networks, OEM tunnels, two PLC families, Maximo and "de case noemt een duidelijke achterstand in vaardigheden" (p.1, 2, 5) are not in the case. Only plants and lines are labelled *aanname*, and only in app. G.
- **The gates have no criteria.** "Waarde, risico en gereedheid" (p.1, Fig. 2) never gets a number beyond "geen OT-incidenten". Decision 3 is therefore a release on judgement.
- **61% of the value (€23.5 of €37.9 mln) is a sales assumption.** At 25% sellable output the NPV turns negative (p.3), yet Sales is in neither the Steering Group nor the RACI.
- **Draft artefacts remain:** "Open voor de groep" (p.4, app. B), "de groep overweegt" and "de pagina ... was vanuit de bouwomgeving niet bereikbaar. Controleer de lijst" (app. C), and the V5/V6 history (p.2), which the board never saw.
- **COBIT is a list of codes.** There are no target capability levels and no design factors, and EDM01 (the governance system itself, the case's actual subject) is missing.
- **SAFe stops at the ART.** There is no Lean Portfolio Management, no epics and no lean budgets, and the paper does not reconcile gated tranches with lean budgeting.
- **The Gartner top 3 (app. C) is weak.** Condition monitoring is not Physical AI, the group wavers on #3, and the trends play no role in the argument.
- **Privacy is thin.** It does not mention the works council or employee monitoring by station cameras. In APA terms, Siemens, Tractian, McKinsey, Bosch and Scaled Agile are listed but not cited.

#### Board deck (10 slides)

**Strengths**
- The answer comes first (slide 1), slide 2 is a clean SCQ (situation, complication, question), and the deck closes with the decisions plus a 100-day plan (slide 10).
- Slide 3 is CFO-ready, including the maximum loss on stopping. Slides 5–7 carry governance, COBIT and the architecture cut, and the titles are action titles.

**Weaknesses**
- There is no slide on the process/OT impact. The shift from calendar to condition-based maintenance (PoV §6) is invisible, and change management is one strip on slide 10.
- The rejected alternatives, the downside (6.8 years, NPV −€30.7 mln) and the Business Activity Model exist only in the speaker notes (slides 2, 3, 7).
- Slide 4 pairs Gartner with value per use case, which do not belong together, and the Business Model Canvas is not shown.
- Slides 7 and 9 are too dense for 90 seconds each. The English section labels on Dutch slides look like template residue. The speaker notes for slide 5 say "nog open in de groep".

### 3. Five hardest questions for the CIO

1. "Which number must batch 1 hit at gate 1 for you to recommend stopping? If you cannot name it today, what is the board releasing €23 mln against?"
2. "Two-thirds of your value is extra output we can sell. Who in Sales committed to that, and why is Sales not at your table?"
3. "Nobody can override the plant manager's go/no-go. What stops one reluctant plant from blocking group scale for two years, and where does that dispute escalate?"
4. "Are the ten plants, the XP lines and the OEM tunnels our situation or your assumption? What changes if the January baseline shows otherwise?"
5. "SAFe gives lean budgets per value stream, and you propose fixed tranches with gates. Which one governs the money, and who owns the epics?"

### 4. Ranked improvements

| # | Improvement | Effect | Effort |
|---|---|---|---|
| 1 | Set 3–5 measurable gate criteria (for example the OEE delta on batch-1 lines, AI-alert precision, share of OEM tunnels closed, adoption) with thresholds and owners. Put them in decision 3 and on slide 3/9. | high | low |
| 2 | Label every non-case context fact as *aanname* in the body and on slide 2. | high | low |
| 3 | Remove all group-internal text and V5 history. Decide the Steering Group chair and the Gartner #3. | high | low |
| 4 | Put Sales in the Steering Group and RACI as owner of the sellable-output assumption, and show the downside NPV on slide 3. | high | low |
| 5 | Bound the plant veto: grounds limited to safety and continuity, given in writing, with time-boxed escalation to the COO. | high | low |
| 6 | Add a process/OT impact and change slide, and drop Gartner from slide 4 to stay at 10 slides. | med | med |
| 7 | COBIT: add EDM01, set target capability levels for the key objectives, and name the design factors. | med | med |
| 8 | SAFe portfolio level: LPM, an epic and lean business case per use case, and gates mapped to guardrails. | med | med |
| 9 | Re-motivate Gartner (Preemptive Cybersecurity instead of DSLM?) and tie each trend to a decision. | med | low |
| 10 | Privacy: works council and employee monitoring. Fix the uncited references. | low | low |

## Round 2


### 1. Where I agree

- **Invented context presented as fact.** All three of us flag this (p.1, p.2, p.5, slide 2). Three reviewers independently finding the same breach means it is the first thing to fix. B's framing is better than mine: call them "working hypotheses, confirmed by the January OT baseline". That turns a weakness into a gate.
- **Gates without numbers, and a veto without bounds.** B (improvement 4) and C (improvement 6) reach the same point from architecture and security. B's addition is right: predictive maintenance cannot be proven on failures within six months, so gate 1 must accept leading indicators (alert precision, work-order uptake).
- **B on the runway** is the strongest finding of the three reviews, and I missed it. Predictive-maintenance value in 2027 depends on Maximo work orders (p.5–6, app. A), but the ERP-MES-Maximo link arrives in 2028 (p.5). The batch-2 IDMZs also cannot be pre-built if tranche 2 waits for gate 1. This makes the paper's own claim that the runway is "steeds één batch vooruit" (p.5) internally false and contaminates the 2027–2028 benefits. A CFO will see the money side of this immediately.
- **C on sequencing.** Risk #1 is rated high/high (app. F), yet seven plants keep flat networks until 2028 and XP isolation waits until 2029 (Fig. 4). The paper argues against its own risk ranking.
- **C on COBIT.** The §4 title promises "een COBIT-eigenaar" and delivers codes only. That is sharper than my point, and C's proposal (owner, key practice, capability level, KPI) is the right fix. DSS02 being absent is a clear gap.
- **B and C on slide 4.** Gartner does not belong next to use-case value.

### 2. Where I disagree

- **B: slides 1 and 10 duplicate the decisions.** Bookending the ask is deliberate board practice: the jury hears the decisions first and last. I would compress slide 10's decision text to keywords to free space, not drop it.
- **B: re-costing segmentation, MES and egress (improvement 5).** These are valid as an architect's critique, but every cost line is already labelled *aanname* (app. G). A position paper should not go into bottom-up costing. One cost-overrun sensitivity that explicitly covers these items is enough, and "kosten +25%" (app. G) is already there. This is a low priority for the jury.
- **B: "MES-sjabloon" on L4 (slide 7).** The template is governed centrally and the instances run at L3 (p.5). Placing it at L4 is defensible; at most the slide needs a clearer label.
- **C: NIS2 and the Machinery Regulation as a top-3 item.** It is a legitimate gap, but the case does not ask for it, and R7 names specific risks. One row in the risk table plus a clause in decision 4 is proportionate. A regulatory section would cost a page the paper does not have.
- **C: "XP isolation everywhere in 2027".** I agree with the direction, but that move itself needs each plant's go/no-go and maintenance windows. It should be framed as "isolate by default, unless the plant manager signs a time-limited risk acceptance", which ties it to the bounded veto.

### 3. Effect on my verdict

My verdict is unchanged: **ready after fixes**. I lower my score from **7 to 6.5**. B's runway/tranche contradiction is not cosmetic. It undermines the logic of decision 3 and the timing of the benefits, and it was invisible from my strategy lens. C's missing incident response and recovery block weakens the case's "continuity" pillar. Both can be fixed before 16 December.

### 4. Top 3 improvements across all three reviews

1. **Make decision 3 decidable.** Add quantitative gate criteria (leading indicators for predictive maintenance, OEE against a harmonised definition, IDMZ-ready count, zero programme-caused OT incidents with monitoring in place). Bound the plant veto: grounds limited to safety and continuity, a time-limited risk acceptance, and escalation to the COO and the board. Effect high, effort low.
2. **Re-sequence the runway and the risk, then update the business case.** Fund a 2027 runway line in tranche 1 that covers a minimal Maximo integration, the OEE model, batch-2 segmentation design, and XP isolation plus OT monitoring in all plants. Shift batch-2 benefits wherever the runway is not ready, and state the pre-commitment openly. Effect high, effort medium.
3. **Clean up the facts and assumptions, and remove the draft residue.** Label XP, flat networks, OEM tunnels, plants, lines and the skills gap as working hypotheses confirmed by the OT baseline. Remove "open voor de groep", the V5 history and the build-environment note. Effect high, effort low.

## Second exchange


### Final positions

- **D1, slide 10.** Keep it as a bookend, but cut the decisions to one line each. Use the space this frees for B's runway and dependency view.
- **D2, the plant veto.** I accept C's routing. Security-risk disputes go to the Steering Group and then the board. Continuity and operational disputes go to the COO. I also accept B's point: every exception and every risk acceptance carries an expiry date.
- **D3, XP isolation.** I accept B's concrete version, explicitly budgeted: passive OT monitoring in all 10 plants plus cell firewalls on the 18 XP lines in 2027. A plant can deviate only through a signed, time-limited risk acceptance.
- **D4, NIS2.** I accept B's wording: "the board confirms NIS2 applicability". That means one risk row and one clause in decision 4.
- **D5, COBIT and SAFe.** I accept C's order: owner, practice and metric per objective, plus EDM01. Capability levels and design factors move to the appendix at most. For SAFe, I accept B's single sentence: the tranches are the board's guardrail, and Lean Portfolio Management allocates within them.
- **D6, the business case.** I concede this to B. Re-phasing moves money into tranche 1, so the tranches, cash flow, payback and NPV must be recalculated and shown on slide 3. I still advise against bottom-up re-costing. A stated runway line plus one cost sensitivity is enough.

### Statement

I sign, with two edits.

1. **Replace the second fix with this text:** "Second, make decision 3 decidable: a harmonised OEE definition, three to five gate thresholds including security exit criteria, Sales named as owner of the sellable-output assumption (€23.5m of €37.9m), and a bounded plant veto. Time-limited risk acceptances and exceptions carry expiry dates. Security disputes escalate via the Steering Group to the board, and continuity disputes via the COO."
2. **Add at the end:** "and to state which AI actions (energy switching, quality rejects) are human or PLC-integrated under OT change control."

These edits close the two gaps where a CFO and the OT jury member would press hardest.

---

# Reviewer B · IT/OT enterprise architect

## Round 1


### 1. Verdict: ready after fixes, 6.5/10

The architecture choice is explicit and mostly right: hybrid, ISA-95/Purdue layers, an IDMZ at level 3.5, control and MES kept local, no write-back. But the roll-out sequence does not hold up. The runway does not actually run ahead of the use cases, 2028 is overloaded, and the tranche gates conflict with the runway logic. A jury architect will find that within five minutes.

### 2. Feedback per deliverable

#### PoV paper

**Strengths**
- p.4–5, Fig. 3: a clear Purdue/ISA-95 target picture. The IDMZ is the only bridge between IT and OT and has a firewall pair, broker, historian replica, jump host and patch server. Control and safety systems stay autonomous, and no AI writes back to control. This is textbook-correct and easy to defend.
- p.5: the group/plant split is concrete (platform, data model, IDMZ pattern, edge stack, OPC UA/MQTT, MES template versus PLC/SCADA brand, sensors, maintenance windows, line order). The Business Activity Model grounding (App. B) makes it more than an opinion.
- p.3 and App. E: the plant go/no-go and the CISO block are real mandates, and whoever asks for an exception does not decide on it. Good.
- p.4: an honest residual-risk statement (XP stays unpatchable, ≤6 months of data at gate 1, lock-in reduced but not removed).
- App. G: the cost lines exist for the OT baseline, the MES template, legacy and security tests. Most business cases forget these.

**Weaknesses**
- **The runway is not one batch ahead (p.5 vs p.7, Fig. 4).** The IDMZ for all 10 plants, the MES template and the ERP-MES-Maximo integration all land in 2028, the same year the 72 standard lines go live. 2028 benefits (€18.6m, App. G) already assume half-year effects on those lines. That is concurrent build, not runway.
- **A use case depends on something delivered later.** Predictive maintenance goes live in 2027 and its value rests on "advice becomes a Maximo work order" (p.5–6, App. A). The Maximo integration only arrives in 2028 (p.5). The same applies to "one OEE definition" before the MES template exists.
- **Tranche gating contradicts the runway.** If tranche 2 is only released at gate 1 (end of 2027), the batch-2 IDMZs, segmentation and MES template cannot be pre-built in 2027. Either batch 2 slips or tranche 1 secretly funds batch-2 runway. The unexplained "€16–22m" stop cost (p.3) hints at the second option. Say so.
- **Effort is underestimated.** €7m covers IDMZ, segmentation, remote access and the edge for 10 plants, about €0.7m per plant. Re-segmenting a flat OT network means re-IP work, switch replacement and downtime windows per line. A €2m MES template for 10 plants is not credible if some plants have no MES today ("CSV per day", p.5). Is that a template or a 10-plant MES roll-out? Legacy costs €2.7m for isolation and gateways only, while Fig. 4 says "migrate/modernise". XP replacement is not costed.
- **Batch 1 is unrealistic.** The decision is on 16 Dec, the platform is chosen in February (p.7), and 30 lines in 3 plants with new IDMZs go live mid-2027. That is about four months from vendor selection to production. Predictive-maintenance models also cannot be validated on six months of data with rare failure events.
- **OEE is defined nowhere.** "One OEE definition" is promised but not given: the time basis, micro-stop threshold and source of the ideal cycle time are missing. The 65% baseline is an assumption across plants that today measure differently, so harmonising the definition alone will move the number. Where OEE is computed also matters. The cockpit sits at L4 in the cloud, yet live OEE must survive a WAN outage, so it has to be calculated at the edge or in MES.
- **Lock-in is treated only at the protocol layer.** OPC UA/MQTT protect ingestion. Real lock-in sits in the edge orchestration, the MLOps toolchain, the lakehouse format and the data model. No exit criteria cover these (open table formats, model portability). Build-on-hyperscaler versus an industrial IIoT suite is not even framed.
- **Data volume is ignored.** High-frequency vibration and vision data from 120 lines cannot all go to the cloud. Edge feature extraction, bandwidth per plant and cloud egress/storage costs are missing from the €8.5m run cost.
- **Consistency problems.** Energy is described as "measurement and control per line" and "switch off standby and peaks" (p.5–6, App. A) next to "AI advises only". Quality AI "takes product out of the line" while there is no PLC feedback (p.6), so either the reject is manual (an OEE hit) or a reject gate exists (a PLC integration).
- **Case facts are invented and presented as facts.** These include 10 plants/120 lines, 18 XP/Profibus lines, flat networks, OEM tunnels, two PLC families and a pilot on OPC UA (p.1, p.2). They are labelled as an assumption only in App. G. Call them working hypotheses to be confirmed by the January OT baseline.

#### Deck

**Strengths:** slide 7 is the best slide in the set: it makes the R4 answer explicit with one picture and a "why not cloud-only / why not local" line. Slide 5 shows the mandates well. Slide 6 links each risk to COBIT cleanly. Slides 3 and 9 match the paper.

**Weaknesses**
- Slides 1 and 10 repeat the same 5 decisions word for word. That is one slide wasted out of ten. Use slide 10 for "runway vs. use-case dependencies".
- Slide 4 mixes use-case value with Gartner trends. Two messages, neither lands.
- Slide 9 does not show the dependency between the runway (IDMZ, MES template, Maximo integration) and the use cases, which is exactly where the plan is weakest.
- Slide 7 places "MES-sjabloon" on Level 4 while MES runs at L3. Fix the label.
- The slide 7 notes say "het centrale MES uit het groepsconcept vervalt", which is internal version history. Remove it from the board narrative.

### 3. Five hardest questions for the CIO

1. Your predictive-maintenance value in 2027 depends on Maximo work orders, but the ERP-MES-Maximo integration is a 2028 deliverable. What exactly happens to an alert in 2027?
2. If tranche 2 is only released at gate 1, who funds the IDMZ and segmentation for seven plants before their lines go live in 2028? If nobody does, what is your real 2028 benefit?
3. Give me your OEE definition. Where is it calculated, and does it still work when the plant is cut off from the cloud?
4. Your lock-in mitigation is OPC UA and MQTT. What is our exit cost from the edge orchestration and MLOps stack in 2030, and which contract clause guarantees it?
5. With €0.7m per plant for IDMZ, segmentation and edge, how many hours of line downtime does re-segmenting a flat network cost, and who in the plant signs that off?

### 4. Ranked improvements

| # | Improvement | Effect | Effort |
|---|---|---|---|
| 1 | Re-sequence the runway. Pull the IDMZ and segmentation for batch-2 plants, the MES/OEE model and a minimal Maximo integration into 2027. Fund them from a tranche-1 "runway" line and state the pre-commitment explicitly. Or shift batch-2 benefits by about six months and update the business case. | high | med |
| 2 | Define OEE in one box (formula, time basis, stop categories, ideal cycle time source). Compute it at edge/MES level and only aggregate it in the cloud. Re-baseline after harmonisation. | high | low |
| 3 | Label plants/lines/XP/Profibus/flat networks/OEM tunnels as working hypotheses, to be validated by the OT baseline (Jan–Feb 2027), with gate-1 criteria that depend on it. | high | low |
| 4 | Make gate criteria quantitative. For example: OEE delta per line against the harmonised baseline, a false-positive rate, zero OT incidents caused by the programme, and an IDMZ-ready count. For predictive maintenance, accept leading indicators at gate 1 (alert precision, work-order uptake), because failure-based validation will not be possible. | high | low |
| 5 | Re-cost the segmentation (per line, including downtime windows), the MES template versus MES roll-out, XP replacement, edge hardware refresh, data egress and storage. Show the sensitivity. | med | med |
| 6 | Widen lock-in to the edge, MLOps and lakehouse layers. Add exit criteria to the Q1 platform review (open table format, portable models, data export SLA). | med | low |
| 7 | Resolve the write-back inconsistencies (energy switching, quality reject). State which actions are human and which are PLC-integrated under OT change control. Put edge model updates under the OT change procedure. | med | low |
| 8 | Deck: drop the duplicate decisions on slide 10, add a dependency/runway slide, split slide 4, fix the MES label on slide 7 and clean up the notes. | med | low |

## Round 2


### 1. Where I agree

- **Invented facts (A, C).** All three of us flag them. The 18 XP lines, flat networks, OEM tunnels and two PLC families (p.1, p.2, slide 2) also size the cost model in App. G. If the January OT baseline disproves them, the €48m moves.
- **Gates without thresholds (A1).** This is the same gap I raised. Without a harmonised OEE definition, any OEE threshold is meaningless, so the two fixes belong together.
- **Sequencing leaves risk #1 open (C).** This strengthens my runway finding. Seven plants keep flat networks and OEM tunnels through 2027 (p.4 table, Fig. 4), while App. F rates that risk high/high. The plan sequences by value, not by risk.
- **OEM tunnels closed in January, before the jump host and contract changes exist (C, p.7 vs p.6).** This is a real dependency error, the same kind as my Maximo point: something is used before it is delivered. A single jump host is also a single point of failure.
- **Downward flows (C).** Models and patches pushed into OT need signing, staged rollout and rollback under OT change control. This matches my note on edge model updates.
- **An unbounded plant veto (A5, C6).** I missed this. Standards exceptions need expiry dates too, or the "group standard" erodes plant by plant.
- **Sales owns the sellable-output assumption (A4).** Agreed: €23.5m of €37.9m rests on it.

### 2. Where I disagree

- **C: "XP isolation is cheap and belongs in 2027 everywhere".** The direction is right but the cost is not. On a flat network, isolating an XP line means at least a cell firewall per line and a downtime window, which is the same work and coordination as segmentation. A realistic 2027 step is passive OT monitoring in all 10 plants (non-intrusive, via a SPAN port) plus cell firewalls on the 18 XP lines. Full zoning follows the IDMZ. Budget this explicitly, not as "+€1–2m" in passing.
- **A: SAFe Lean Portfolio Management and COBIT capability levels (A7, A8).** These are correct for the jury but low value for the board, and the paper has no room left (7 of 8 pages). I would also not treat tranches versus lean budgets as a contradiction. The gated tranche is the board's guardrail, and LPM allocates within it. One sentence fixes this; a new section does not.
- **A: no process/OT-impact slide (A6).** I agree there is a gap, but I would buy the space by dropping the duplicate decisions on slide 10, not Gartner on slide 4. Gartner is a stated case requirement (R10). The repeated decision text is not.
- **C: NIS2 in decision 4.** I agree with the content, but scoping is a legal assessment the case does not give. Phrase it as "the board confirms NIS2 applicability and adopts the OT risk appetite", not as a given.

### 3. Effect on my verdict

Verdict unchanged: **ready after fixes**. I lower the score from **6.5 to 6.0**. C's sequencing and tunnel findings show the 2027 plan is fuller than I thought. A security baseline in all 10 plants plus pre-built batch-2 runway raises tranche 1, which shifts the cash-flow curve on slide 3 and the 3.4-year payback. The fix is still feasible before 16 December, but it touches the business case, not just the text.

### 4. Top 3 improvements across all three reviews

1. **Re-phase 2027 as a "runway and security baseline" year (B1, C2, C8).**
   - Put OT monitoring, XP cell isolation and interim remote-access controls in all 10 plants.
   - Pre-fund the IDMZ, MES/OEE model and a minimal Maximo integration for batch 2 from tranche 1.
   - Close the OEM tunnels only after a redundant jump host and new contracts are in place.
   - Recalculate tranches, payback and NPV, and show the result on slides 3 and 9.

   Effect high, effort medium.
2. **Quantitative gate criteria on a harmonised OEE definition (A1, B2/B4, C6).**
   - Define OEE in one box, computed at the edge or in MES.
   - Gate 1: OEE delta against the re-baseline, alert precision, work-order uptake, tunnels closed and IDMZ-ready count, zero programme-caused OT incidents (measured by the new monitoring), and IEC 62443 SL-T reached as a G2 exit.
   - Write the criteria into decision 3.

   Effect high, effort low.
3. **Label every non-case fact as a working hypothesis to be confirmed by the OT baseline, and remove draft artefacts (A2, A3, C4, B3).** This covers p.1, p.2, p.6, slide 2, App. C and the slide 7 notes. All three reviewers found it, and a jury will too. Effect high, effort low.

A close fourth is C's incident response and recovery block (offline PLC backups, RTO/RPO per line class, DSS02).

## Second exchange


**D1, slide 10.** I concede. Keep the bookend, but cut each decision to one line. Use the space this frees for the runway/dependency view: which IDMZ, Maximo and OEE items must be live before which batch.

**D2, plant veto.** A and C combine well. The veto is limited to safety and continuity grounds and must be given in writing. Every veto and every standards exception carries an expiry date. Disputes about operations or continuity go to the COO. Disputes about security risk go to the Steering Group and then the board, because Operations cannot accept a risk it has a stake in.

**D3, XP isolation.** I hold my position, and it fits with A's. In 2027, passive OT monitoring goes into all 10 plants and cell firewalls go onto the 18 XP lines by default. A plant may defer only with a time-limited risk acceptance it has signed. Both items appear as an explicit budget line in tranche 1, not as "cheap".

**D4, NIS2.** One risk row, plus a clause in decision 4: "the board confirms NIS2 applicability and adopts the OT risk appetite". No separate section.

**D5, COBIT and SAFe.** Give an owner, a key practice and one metric for the five or six objectives that carry the plan (App. D). Add one sentence saying the tranches are the board's guardrail and Lean Portfolio Management allocates within them. Leave out capability levels and design factors; there is no room in a 7–8 page paper.

**D6, business case.** I partly concede. No bottom-up re-costing is needed. But pulling the runway into 2027 changes the tranche split and the timing of benefits. That is a spreadsheet update to App. G, slide 3 and the 3.4-year payback, not just a sensitivity. If the figures stay unchanged after re-phasing, the paper contradicts its own roadmap.

### Joint statement

I sign with two edits:

1. Replace "OT monitoring and protection of the XP lines in all plants" with "passive OT monitoring in all plants and cell isolation of the 18 XP lines, budgeted in tranche 1".
2. Replace "recalculate the business case" with "update the tranche split, benefit timing and payback accordingly (no bottom-up re-costing needed)".

---

# Reviewer C · OT cyber lead

## Round 1


### 1. Verdict
**Ready after fixes, 6.5/10.** The OT architecture is credible: Purdue/IDMZ, read-only integration, no write-back to control, local MES and a CISO stop are what I would want to see. But there is almost nothing on incident response and recovery, NIS2 is missing, the riskiest assets are fixed last, and the COBIT mapping lists objective codes without saying how anyone would govern through them.

### 2. Feedback per deliverable

#### PoV paper
**Strengths**
- p.4–5, fig. 3: the IDMZ as "the only bridge", the CISO approving every conduit, SIS staying local and "never write back automatically to control" are right and clearly stated.
- p.1 and p.3: the plant go/no-go plus a separate CISO block gives two independent stop mandates. Requesters do not decide on their own exceptions (p.3).
- p.4: residual risks are named honestly (XP stays unpatchable, gate 1 rests on at most six months of data, open standards only limit lock-in). The line "COBIT decides who; IEC 62443 decides how" is the right split.

**Weaknesses**
- **Invented facts presented as case facts.** p.1 states flat networks, OEM tunnels and "18 legacy lines on Windows XP and Profibus" as facts, and p.6 says "the case mentions a clear skills gap". None of this is in the case. Appendix G labels 10 plants and 120 lines as an assumption, but the XP lines and flat networks are never labelled.
- **No incident response or recovery.** There is no OT incident response plan, no offline backups of PLC/SCADA/HMI configurations, no RTO/RPO per line, no restore tests and no tabletop exercise. p.3 only gives an escalation line for multi-plant incidents. Production continuity in OT is mostly about recovery, and DSS02 (incidents) is absent from appendix D.
- **NIS2 and other regulation are missing.** An energy-sector multinational very likely falls under NIS2: management liability, a 24-hour early warning, supply-chain duties. MEA03 is used only for the GDPR (AVG). The Machinery Regulation (2027) and Cyber Resilience Act are also absent.
- **Sequencing leaves the biggest risk open.** Risk #1 is rated high/high (p.10), yet the IDMZ reaches only 3 plants in 2027 and the other 7 keep flat networks and OEM tunnels until 2028. XP isolation comes in 2029 (p.5, fig. 4). XP isolation is cheap and belongs in 2027 everywhere; integration can wait.
- **Closing the OEM tunnels in January (p.7)** is planned before the jump-host exists and before the OEM contracts are changed (p.6). That breaks 24/7 vendor support; one jump-host is also a single point of failure.
- **Downward flows are glossed over.** "Models go to the edge" and a patch server (fig. 3) are inbound paths into OT. No signing, staged rollout, rollback, or defence against model poisoning or sensor spoofing (p.4).
- **Security has a stop but no push.** "No central decision overrides a local stop" (p.3) means a plant can veto segmentation or emergency remediation indefinitely. A time-limited risk acceptance signed by the plant manager, with escalation to the board, is missing.
- **The COBIT mapping is partly decorative.** The section title (p.4) promises a "COBIT owner", but the table gives objective codes, not owners. There are no management practices (for example DSS05.02, BAI06.01), no target capability levels and no metrics. Weak picks: BAI10 for data integrity, APO05 for supplier dependency; APO09 and BAI07 are missing.
- **No IEC 62443 security levels per zone** and no security exit criteria at the gates. "No OT incidents caused by the programme" (p.3) is not measurable without OT monitoring, and passive OT monitoring and the SOC are not budgeted (appendix G). €7m for IDMZ and edge across 10 plants and €1.8m for security tests look thin.
- **Privacy:** the AI cameras at stations and live OEE per line can monitor workers. In the Netherlands that needs works council (OR) consent. Not mentioned.

#### Deck
**Strengths:** slide 6 is a compact, readable risk-measure-COBIT table with the residual risk stated. Slide 7's layered architecture is the strongest slide in the deck.

**Weaknesses:** slide 2 states the invented XP, tunnel and skills facts as the "complication". No slide covers incident response, recovery or NIS2. On slide 1, decision 4 ("risicogrenzen") is vague: the board should explicitly set the OT risk appetite and accept its NIS2 accountability, and that is not in the decision text. Slide 6 has COBIT codes but no owner or metric. Slide 9 shows "legacy isolate" in 2029.

### 3. Five hardest questions for the CIO
1. "Ransomware hits plant 4 through the office network in March 2027, before its IDMZ exists. Who decides to isolate the plant? How long until the lines run again, and where are the PLC backups?"
2. "Why do the Windows XP lines, your own highest-likelihood risk, get isolated only in 2029?"
3. "Is Buderus in scope of NIS2? If so, how do the five decisions show the board's personal accountability and the 24-hour reporting duty?"
4. "A plant manager uses his veto to refuse closing an OEM tunnel because of production pressure. What can the CISO do, and who carries that risk?"
5. "You push AI models and patches from the cloud into the OT zone. How do you prove that what runs on the edge is what you validated, and how do you roll it back?"

### 4. Ranked improvements
1. **Add an OT incident response and recovery block:** an IR playbook, offline configuration backups, RTO/RPO per line class, a yearly tabletop exercise, DSS02/DSS04 with owners. Effect high / effort low.
2. **Move XP isolation and OT monitoring to 2027 for all 10 plants**, plus interim remote-access controls where no IDMZ exists yet. Integration can stay in 2029. Effect high / effort med (re-phasing plus about €1–2m).
3. **Add NIS2 (and the Machinery Regulation) to the risk table and to decision 4.** Have the board adopt the OT risk appetite explicitly. Effect high / effort low.
4. **Label the XP, flat-network, OEM-tunnel and skills-gap statements as assumptions** on p.1, p.6 and slide 2, or reword them as "we expect, to be confirmed by the OT baseline". Effect high / effort low.
5. **Make the COBIT mapping operational:** one owner (role) per objective, two or three key practices, a target capability level and one KPI or KRI each. Fix BAI10/APO05 and add APO09/BAI07/DSS02. Effect med-high / effort med.
6. **Give security teeth both ways:** time-limited risk acceptance signed by the plant manager, escalation to the board, and IEC 62443 SL-T per zone plus a passed pen test as a G2 exit criterion. Effect med / effort low.
7. **Secure the downward flows:** signed models and patches, staged rollout, rollback, sensor-plausibility checks. Effect med / effort low.
8. **Sequence the OEM tunnel closure after the jump-host and contract changes,** and design a redundant jump-host. Effect med / effort low.
9. **Add a works council (OR) consent step and a worker-monitoring limit** for the cameras and line OEE. Effect low-med / effort low.

## Round 2


### 1. Where I agree
- **Invented facts (A, B, C).** All three reviews flag the same problem: the XP lines, flat networks, OEM tunnels, 10 plants and 120 lines are stated as facts on p.1–2 and slide 2. B has the best fix: call them working hypotheses that the January OT baseline must confirm, and tie gate 1 to that baseline.
- **The runway is not ahead (B).** This is the strongest finding of the round, and it makes my sequencing point worse. If the IDMZ for 7 plants arrives in 2028, the same year their 72 lines go live (p.5, fig. 4), then lines will be connected over flat networks before the IDMZ is there, or go-live slips. Either way, the €18.6m in 2028 benefits is unsafe.
- **Gates without numbers (A, B).** "No OT incidents" (p.3) is the only risk criterion. I would add security exit criteria next to A's and B's value criteria.
- **Bounding the plant veto (A #5).** This is the mirror image of my "stop without push".
- **Write-back inconsistencies (B).** I missed these. Energy "afschakelen" (switching off; App. A) and quality "product out of the line" (p.6) are actuations. If they run through a PLC, they need OT change control and a safety review. This touches decision 4 directly.
- **Thin costs (B).** €0.7m per plant for segmenting a flat network is not credible, and the downtime windows are not costed. My point about the unbudgeted OT monitoring and SOC adds to this.
- **Privacy and the works council (A).** A raised this too.

### 2. Where I disagree
- **A #5: escalating the veto to the COO.** That is not enough when the dispute is about security risk. A plant refusing to close an OEM tunnel creates a risk that, under NIS2, the board itself owns. A time-limited risk acceptance should go to the Steering Group and then the board, not stop at Operations, which has a stake in continuity.
- **A #7: COBIT target capability levels and design factors first.** A board does not need design factors. The credibility gap is that there is no owner, no practice and no metric per objective (p.4, app. D). Fix that first, then capability levels. I do agree on adding EDM01.
- **B #8: drop the repeated decisions on slide 10.** Closing on the ask is standard board practice. Condense the decisions to one line each and use the freed space for B's dependency view.
- **A #9: replace DSLM with Preemptive Cybersecurity.** I agree, but only if the paper ties it to a measure (XP isolation, OT monitoring). Otherwise it is just as decorative as DSLM.
- **Gaps both missed.** Neither A nor B mentions **incident response and recovery** or **NIS2**. For a jury with an OT security member, these are the first questions. Their absence does not make them less important.

### 3. Effect on my verdict and score
My verdict stays **ready after fixes, 6.5/10**. B's runway and write-back findings confirm that the plan is sound in architecture but not yet in sequence. If the authors fix only the presentation issues (labels, draft text) and not the sequencing, I would drop to 6.

### 4. Top 3 improvements across all three reviews
1. **Re-sequence the runway with security first.** Per batch, the IDMZ, segmentation, XP isolation, OT monitoring and a minimal Maximo integration must be live before any line connects. Pull the batch-2 items into 2027, fund them from a stated tranche-1 runway line, and shift the benefits if needed (B1, C2, C8). Effect high / effort med.
2. **Make gates and mandates quantitative and two-way.** This means 3–5 value thresholds, security exit criteria (IEC 62443 SL-T met, pen test passed, tunnels closed), and a bounded plant veto with time-limited risk acceptance escalating to the board (A1, A5, B4, C6). Effect high / effort low.
3. **Relabel invented facts as hypotheses** that the January OT baseline must confirm, in the body and on slide 2 (A2, B3, C4). Effect high / effort low.

A close fourth, which I would not trade away: an OT incident-response and recovery block plus NIS2 in decision 4 (C1, C3).

## Second exchange


### Final positions
- **D1, slide 10:** keep the decisions as a bookend, condensed to one line each. Use the freed half of the slide for the runway and dependency view, which answers B's concern.
- **D2, plant veto:** this combines A and B. Every veto or standards exception is time-limited, and a security dispute escalates through the Steering Group to the board, which owns the risk appetite. A continuity dispute may run through the COO. Operations should not close a security dispute alone.
- **D3, XP isolation:** I accept B's correction. "Cheap" was wrong on flat networks. The 2027 step is passive OT monitoring in all 10 plants plus cell firewalls on the 18 XP lines, explicitly budgeted. A's default-with-signed-risk-acceptance is the right mechanism where a plant cannot meet that step in time.
- **D4, NIS2:** I accept B's wording ("the board confirms NIS2 applicability") and A's proportion (one risk row plus a clause in decision 4, no new section). The board's own accountability must be in the clause.
- **D5, COBIT and SAFe:** the order is owner, then one key practice, then one metric per objective, plus DSS02 and EDM01, in app. D only. Capability levels and design factors are optional. On SAFe I side with B: one sentence saying the tranche is the guardrail and LPM allocates within it.
- **D6, business case:** I side with B. If tranche 1 grows by the security baseline and the batch-2 runway, the cash flows on slide 3 change. The authors must recalculate tranches, payback and NPV, although no bottom-up re-costing is needed. A "+25% costs" sensitivity does not show timing.

### Joint statement
I sign, with two edits:
1. In the first fix, replace "OT monitoring and protection of the XP lines in all plants" with "passive OT monitoring in all plants and cell firewalls on the XP lines, explicitly budgeted".
2. Replace the last sentence with: "We also ask for an OT incident-response and recovery block (offline PLC backups, RTO/RPO per line class, a tabletop exercise), and, under decision 4, for the board to confirm NIS2 applicability, adopt the OT risk appetite and own time-limited risk acceptances."

Score range 6.0–6.5 is correct; mine stays 6.5.
