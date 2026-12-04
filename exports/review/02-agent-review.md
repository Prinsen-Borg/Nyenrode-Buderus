# 02 · Agent review, round 2

Independent review of the round-2 Point of View (`exports/buderus-point-of-view.pdf`, body 8 pages) and board deck (`exports/buderus-board-deck.pdf`, 10 slides), 4 December 2026. Round 1 is kept in `exports/round-1/review/02-agent-review.md`; the file `02-agent-review-round-1.md` in this folder is the same round-1 text.

**Set-up.** Three reviewer agents with the round-1 personas. Each received the full case text (transcribed from `materials/case/case-description-group-3.jpg`, including the sentence on the skills gap), the new paper and deck (text, PDF and speaker notes) and their own round-1 review. They did not receive the change prompt, the sync files or the business-case model. Focus areas: C (OT cyber lead) the security baseline year, incident response, NIS2, exposure windows and the jump-host order; B (IT/OT architect) the AI autonomy table, the runway and the Maximo sequence; A (IT strategy professor) the separation of facts and assumptions, Sales and the CFO logic. After the individual reviews each reviewer read the other two and responded (discussion round); A drafted a joint statement, B and C signed it with two edits each. **The deliverables were not changed in response to the reviews.**

## Outcome at a glance

| Reviewer | Round 1 (after discussion) | Round 2 | Verdict |
|---|---|---|---|
| A · IT strategy professor | 7 → 6,5 | **7,5** | ready after fixes |
| B · IT/OT architect | 6,5 → 6,0 | 7,5 → **7,0** after the discussion (C-N4, A-N2) | ready after fixes |
| C · OT cyber lead | 6,5 | **7,5** | ready after fixes |

What moved: 2027 is now a funded security-baseline year in all ten plants, the gates have numbers, the runway carries batch 2, Sales is in the governance, and the labels casus / groep / aanname are in the body. What holds the score back: the headline payback of 2,9 jaar rests on assumptions raised on the group's request (all three), risk ratings that claim more than the plan delivers (XP "migratie" is a gateway; B, C), NIS2 framed as a future project (C), and things used before they exist (February jump host vs IDMZ in H2 2027; Maximo in the pilot plant; B, C).

## Joint statement (signed by A, B and C)

1. All three reviewers judge version 2 of the Buderus Point of View **ready after fixes** at **7.0–7.5/10** (A and C 7.5, B 7.0; range 7–8 depending on the fixes made), a clear step up from round 1 now that 2027 is a funded security-baseline year in all ten plants, the gates have numeric criteria and the runway carries batch 2.
2. First, make the business case CFO-proof: present the prudent case (3.9 years, NPV €14.7m) as the base or justify the raised assumptions with evidence, measure and gate the benefit on good output rather than on OEE that excludes planned downtime, align the gate thresholds with a ramp-up curve, and make Sales an accountable owner of the €43.4m volume benefit (75% of the value).
3. Second, make the risk claims match the plan: the 2029 read-only gateways do not remove XP, so the XP rating stays "middel / hoog" unless replacement is funded, and before gate 1 offline backups and restore tests must cover all ten plants, with a named authority to isolate a plant at night, an RPO and a 24/7 SOC.
4. Third, state NIS2 as a duty that already applies if Buderus is in scope, with precautionary registration, show the €7.6m baseline line by line as largely no-regret spend, and word decision 4 as: 'De Raad aanvaardt nu de NIS2-bestuursplichten, laat Buderus uit voorzorg registreren en laat in Q1 de categorie (belangrijk of essentieel) juridisch bevestigen.'
5. Fourth, close the execution gaps where something is used before it is delivered, in one dependency table: the February jump host and tunnel closure for the seven plants whose IDMZ only arrives in H2 2027 (interim design and break-glass rules), Maximo coverage in the pilot plant, the MES template for batch 2, a defined write conduit with binding safety, OT and CISO approval for any category-B AI action, and a plant veto bounded in the decision text itself: continuity disputes may go to the COO, but security disputes and risk acceptances above appetite escalate via the Steering Group to the board.
6. In the deck, add a process/OT impact slide in place of Gartner on slide 4, and remove all internal version history and "op verzoek van de groep" wording.
7. Detail that belongs in the next design phase can stay open for the jury: SL-T per zone, key custody, data volume and egress, platform exit formats, and COBIT capability levels.

## Where the reviewers agree and disagree

| Topic | Positions | Settled as |
|---|---|---|
| Headline payback 2,9 jaar on raised assumptions | A found it (high); B, C agree | Prudent case (3,9 jaar) as base, or evidence for the increase |
| OEE excludes planned downtime | B found it; A calls it the strongest CFO finding | Measure and gate the benefit on good output |
| Gate thresholds (+1 / +2 OEE points) vs plan (+5) | A found it; B backs it | Ramp-up curve or plan-relative thresholds |
| 47% margin derivation | A only | Show the derivation; use contribution margin |
| XP "migreren" is a read-only gateway | B and C independently | XP stays "middel / hoog" or replacement is costed |
| February jump host before the IDMZ of seven plants | C found it; B calls it the strongest new finding | One dependency table with interim design |
| NIS2 a present duty (Cbw since 15 Aug 2026) | C: accept duties now; A: wait for legal check; B: Annex I low weight | Joint: duties now, precautionary registration, category check in Q1 |
| Restore tests in all ten plants before gate 1 | C: all plants; B: bottleneck lines only (OT capacity) | Offline backups everywhere; restore-tested bottleneck lines |
| Category-B write conduit into the PLC | B found it; A, C agree | Design the conduit with binding safety/OT/CISO approval, or drop B |
| Plant veto and escalation | A: disputed stop to COO; C: security to the board | Continuity to the COO; security via SG to the board |
| Slide 10 repeats the decisions | B: replace with dependency view; A: keep as bookend | Open: compress to one line each, or swap |
| Process/OT impact slide | A: replace Gartner on slide 4; B: take the space from slide 10 | Add it; where is the group's choice |
| Design-phase detail (SL-T per zone, key custody, data volume, exit formats, COBIT capability levels) | C, B raise; A: appendix level | Can stay open for the jury |

---

# Reviewer A · IT strategy professor


### 1. Verdict

**Ready after fixes: 7.5/10.** Round 1 was 7, which I lowered to 6.5 after the discussion.

This version fixes the structural problems we found in round 1. The runway now carries batch 2: the Maximo link comes in 2027 and the batch-2 IDMZs are built in H2 2027 from tranche 1. The gates have numeric criteria (app. E). XP isolation, incident response and NIS2 are part of a funded 2027 security baseline. Sales sits in the Steering Group. The labels casus / groep / aanname now appear in the body text.

What keeps this from "ready" is the CFO logic. The headline payback of 2.9 years rests on two benefit assumptions that were raised "op verzoek van de groep" without any new evidence. One of them is now above the group's own benchmark. Volume now carries 75% of the value (€43.4 of €57.8 mln, against 61% in round 1). And the gate thresholds would let a batch pass while the plan is missed by more than half. A critical CFO will take the 2.9 years apart in two questions.

### 2. Feedback per deliverable

#### PoV paper (8 body pages, appendices A–I)

**Strengths**
- **Position-paper form.** The standpoint, the ask (€55.3 mln, five decisions) and the answer to the core tension ("wat gedeeld kan worden is standaard, wat moet blijven draaien is lokaal") are all on p.1. The rejected alternatives follow in §1. §8 ends with a 100-day plan and a call to decide.
- **The arithmetic reconciles.** The net cash flows in Fig. 1 follow from the table in §2 (3.0 − 5.1 − 21.1 = −23.2 and so on). The five-year NPV is €66.6 mln at 8%, which I recomputed. The volume benefit of €43.4 mln also checks out: €2.0 bn × 7.7% × 60% × 47%. The incident illustration of €3.8 mln checks out too.
- **The sensitivity table is fuller and more candid (app. G).** It includes the zero-sales case (NPV −€46.5 mln, no payback) and a combined downside of 6.4 years, five-year NPV −€33.8 mln and seven-year NPV −€7.4 mln. Stating openly that the case does not pay back on cost savings alone is mature.
- **The OEE definition is a real improvement (§2).** It is harmonised, splits the gain into its components and rules out double counting ("minder afkeur telt alleen als bespaarde afkeurkosten"). The baseline is to be measured in all ten plants, and "dan schuift het doel mee, niet de verbetering".
- **The runway contradiction from round 2 is resolved (§5).** The rule "runway voor batch N+1 komt af terwijl batch N uitrolt" is now backed by concrete H1/H2 2027 and 2028 content. The Maximo link is placed at office level with no path to OT (§6).
- **Governance is sharper (§3, Fig. 2).** It separates who advises, who funds, who sets standards and who holds a local stop or a CISO block. Exceptions go through the A&SB only after the CISO has confirmed the residual risk. Risk acceptances are capped at six months with compensating measures.
- **Appendix E** gives quantified gate criteria for value, risk and readiness, plus four defined gate outcomes. This answers my main round-1 point.
- **The AI autonomy table (§5)** is clear, conservative and identical on slide 7. Category B requires the action to be reversible, never to touch the SIS and to have three months of proof in category A.
- **NIS2 and incident response** are now proportionate: one paragraph, one risk row, one clause in decision 4, recovery times per line class and a tabletop exercise before gate 1.
- **The facts and assumptions labels** are now used in the body. The assumption register (app. H) separates casus, groep and aanname, with sources.

**Weaknesses**
- **The benefit increase is disclosed but not justified (§2, app. H, slide 3).** "Op verzoek van de groep zijn twee aannames verhoogd": OEE goes from +3 to +5 points and the sellable share from 50% to 60%. The paper itself says 70% OEE "ligt boven de typische 60–67%". It gives no new evidence and no pilot data, only a request. Under the earlier assumptions the payback is 3.9 years and the five-year NPV €14.7 mln. Yet the paper headlines 2.9 years on p.1, in the §2 title, on slide 2 and in the slide 3 title. Disclosing the change is honest. Leading with it is not defensible.
- **Concentration on volume has grown.** €43.4 of €57.8 mln (75%) is margin on extra output (app. A). The use-case table in §2 and on slide 4 hides this: "voorspellend onderhoud €27.8 mln" contains only €4.0 mln of maintenance savings. The paper does not explain how the €43.4 mln of volume is split between predictive maintenance and live OEE.
- **Gate thresholds are inconsistent with the plan (app. E against §2).** The business case books the full +5 points from go-live: 2027 benefits are €3.0 mln for batch 1 from Q3. Yet gate 1 passes at "OEE batch-1-lijnen ≥ +1 punt" and gate 2 at "≥ +2 punten". A batch at +2 against a plan of +5 has delivered about 40% of its volume benefit, but gate 2 also requires "gerealiseerde baten 2028 ≥ 80% van plan". The two criteria contradict each other. Either the plan needs a ramp-up curve, or the thresholds need to be tied to the plan.
- **The Sales threshold sits below the base case.** Gate 1 accepts "≥ 50% verkoopbaar deel", while the base case uses 60%. The paper does not show what payback a batch has at exactly the threshold.
- **The margin derivation does not add up (app. H).** "Afgeleid van Ariston: materiaal 45,3% + diensten 18,2% van de omzet" gives 36.5%, not 47%, if both are cost lines. At 36.5% the volume benefit falls from €43.4 to about €33.7 mln. Either show the derivation or correct it. Incremental volume should also be valued at contribution margin, not gross margin.
- **The stop cost is net of benefits and stops at gate 1 (§2).** "€23.2 mln uitgegeven" is tranche 1 plus run costs minus €3.0 mln of assumed benefits. Gross exposure is €26.2 mln. The paper does not state the run costs that continue after a stop (batch 1 and the security baseline keep running). The downside figure of €30.1 mln has no derivation.
- **The security baseline of €7.6 mln is not traceable** to the investment lines in app. G. The 2027 security lines (IDMZ share, monitoring 1.5, XP 0.9, IR 0.8, transfer 0.4, NIS2 0.3) do not obviously sum to it.
- **The ramp parameter is unexplained (app. H).** The go-live effects are "25% / 37,5% / 37,5%", but batch 2 has 72 lines and the legacy batch 18. Explain what the percentages measure.
- **Draft residue and broken fiction remain.** Examples: "versie 7", "Met dezelfde baten-aannames als versie 6" (§2), "op verzoek van de groep", "Eigen schatting na herplanning C1" (C1 is a reviewer finding ID), "Volledige bronnen: context/sources.md" (a repository path) and "(bron V1, V2)" codes instead of APA citations (app. H). Inside the fiction, the board has no "groep". The label "groep" (input still to be confirmed) is useful, but it should read as a working hypothesis of the CIO's office to be confirmed by the OT baseline.
- **The plant veto is only partly bounded.** "Geen centraal besluit heft een lokale stop op" is still unconditional in decision 2. The grounds are limited to safety and continuity only in the slide 5 notes. The paper has no escalation route for a disputed or unjustified stop outside the security baseline. Readiness requires "go/no-go van elke plantmanager", so one reluctant plant can hold back its own batch indefinitely.
- **The §4 title promises "voor elk risico een COBIT-eigenaar"**, but the risk table has no owner column. App. D gives plain-language meaning but no owner, no metric and no capability level.
- **SAFe still stops at the ART.** The paper never says that the tranches are the board's guardrail and Lean Portfolio Management allocates within them. G0–G3 (app. E) is the right idea but is not called an epic or portfolio Kanban.
- **Privacy still omits the works council (ondernemingsraad)** and the employee-monitoring side of station cameras and per-operator OEE.
- **Decision 4 says the board "draagt de NIS2-verantwoordelijkheid"**, while §4 labels NIS2 applicability as *aanname* pending a Q1 legal check. The decision states as fact what the paper calls an assumption.

#### Board deck (10 slides)

**Strengths**
- **The decisions are verbatim identical** on slide 1, slide 10 and paper p.1. I checked all five.
- **Slide 3 is clean.** It shows four KPIs, the cash-flow chart, a sensitivity table that includes "Eerdere aannames 3,9 jr" and the 0% case, and a call-out on the absence of pilot data and the raised assumptions.
- **Slide 6** links each case risk to a measure and a named COBIT objective, and shows the exposure falling over time.
- **The runway and phasing are consistent** between slide 9, the slide 7 notes and §5.
- **Slide 5** shows the gate logic and escalation table at a size a board can read.

**Weaknesses**
- **The slide 3 title and KPI tile headline the optimistic 2.9 years.** The combined downside (6.4 years, NPV −€33.8 mln) and "kosten +25%" are only in the notes. The stop cost on the slide is the net figure.
- **There is still no process/OT impact slide.** The shift from calendar to condition-based maintenance (§6) is only in the slide 4 notes. Change management is one line on slide 10. The case explicitly asks for a process and OT impact analysis and change-management advice in the presentation.
- **Slide 4 still pairs Gartner with use-case value.** As in round 1, the trends do not support the value argument. Space would be better spent on the process-impact content.
- **The rejected alternatives and the Business Activity Model** appear only in the notes of slides 2 and 4.
- **English section labels remain on Dutch slides**, such as "IT governance, risk & compliance" and "Future state architecture & IT org design".
- **Slide 7 is dense**: the architecture plus the AI table. Slide 9 is a full roadmap. Each will take more than 90 seconds.
- **"Aannames verhoogd op verzoek van de groep"** on slide 3 will puzzle a jury that sits in the role of the board.

### 3. Judgement per round-1 finding

| Round-1 finding / improvement | Status | Evidence in the new version |
|---|---|---|
| W1 / Imp 2: invented context presented as case fact | **partly** | Tags in the body and register (app. H); XP, tunnels, flat networks are "groep". But "tien fabrieken" and "120 lijnen" are untagged on p.1, §1 and slide 2, and the Maximo landscape itself is not in the register. |
| W2 / Imp 1: gates without criteria | **closed** (new inconsistency, see A-N2) | App. E: e.g. "Juistheid ≥ 70% over ≥ 3 maanden", "≥ 60% … werkorder", "≥ 95% … binnen de RTO". |
| W3 / Imp 4: Sales owns the volume assumption; downside NPV on slide 3 | **partly** | Sales is in the SG, in decision 2 and in gate 1 ("≥ 50% verkoopbaar"). Volume share has risen to 75%, and the combined downside is still only in the slide 3 notes. |
| W4 / Imp 3: draft residue and V5 history | **partly** | "Open voor de groep" and "controleer de lijst" are gone, and #3 is decided. "versie 6/7", "C1", "context/sources.md" and "op verzoek van de groep" remain. |
| Imp 3b: decide the SG chair | **partly** | "Voorgesteld is dat de COO haar voorzit en de CIO vicevoorzitter is" is a proposal, but it is not part of decision 2. |
| W5 / Imp 7: COBIT as codes, EDM01 | **partly** | EDM01 and DSS02 have been added, and app. D gives plain-language meaning. There are no owners (despite the §4 title), no metrics and no capability levels. |
| W6 / Imp 8: SAFe portfolio level | **open** | Still one ART. There is no LPM, lean budget or epic language. "Waardegedreven portfolio" only appears in 2029. |
| W7 / Imp 9: Gartner top 3 | **partly** | #3 is decided (DSLM), with Preemptive Cybersecurity as "alternatief voor 3". Physical AI is still a stretch for condition monitoring. The trends do not drive any decision. |
| W8 / Imp 10: privacy, works council, uncited references | **partly** | Privacy assessment, data minimisation and AVG are under MEA03. There is no works council or employee-monitoring point. Siemens and the other uncited sources are gone, but the "bron V1…V10" codes are not APA citations. |
| Imp 5: bound the plant veto | **partly** | Six-month risk acceptance for security-baseline steps. Grounds are limited to safety and continuity only in the slide 5 notes. There is no COO route for a disputed stop. |
| Imp 6: process/OT impact slide; drop Gartner from slide 4 | **open** | §6 in the paper is good. The deck has no impact slide, and Gartner is still on slide 4. |
| Deck: rejected alternatives and downside only in notes | **open** | Still only in the notes of slides 2 and 3. |
| Deck: English labels, density | **open** | The labels are unchanged, and slides 7 and 9 are still full. |
| R2: runway/tranche contradiction (from B) | **closed** | "In het tweede halfjaar … volgen de IDMZ's in de zeven volgende fabrieken"; Maximo link 2027 (§5–6). |
| R2: risk sequencing (risk #1 high/high until 2028) | **closed** | Security baseline in all 10 plants in 2027; "Na 2027 draagt geen fabriek nog hoog/hoog" (§4). |
| R2: incident response and recovery (from C) | **closed** | DSS02/DSS04 row, RTO 8/24/48 h *aanname*, tabletop Q3 2027, €1.5 mln line. |
| R2: NIS2 one row plus one clause | **closed**, with wording issue A-N7 | Decision 4 and risk #8. |
| R2: AI actions human or PLC under OT change | **closed** | AI autonomy table §5 and slide 7. |
| R2: recalculate the business case after re-phasing | **closed** | V7 discloses "3,4 → 3,9 jaar" for the re-phasing alone. |

### 4. New findings

- **A-N1: headline payback rests on assumptions raised without evidence.** Severity: **high**. Location: p.1, §2, app. H, slides 2–3. The headline is 2.9 years; with the earlier assumptions it is 3.9 years. The reason given is "op verzoek van de groep", and the paper itself says 70% OEE is above the typical benchmark. Either justify the increase with evidence, for example the case fact that demand rises through the energy transition (which supports sellability), or headline the cautious case and show 2.9 years as the upside.
- **A-N2: gate thresholds are not tied to the plan.** Severity: **high**. Location: app. E against §2 and app. G. The plan books +5 points from go-live, while gate 1 passes at "+1 punt" and gate 2 at "+2 punten". Gate 2 also demands "≥ 80% van plan". Add a ramp-up curve to the business case, or make the thresholds plan-relative, and show the payback of a batch that only just meets the thresholds.
- **A-N3: the 47% gross margin is not derivable from the cited figures.** Severity: **should fix**, but high if it is wrong. Location: app. H. 45.3% + 18.2% implies 36.5%, which would cut about €9.7 mln a year from the benefits. Show the derivation and use contribution margin.
- **A-N4: volume dependence is hidden in the use-case split.** Severity: **should fix**. Location: §2, slide 4, app. A. €43.4 of €57.8 mln (75%) is sellable output, but the use-case table shows "voorspellend onderhoud 27,8". Add one line: "waarvan volume €43,4 mln, eigenaar Sales".
- **A-N5: the stop cost is net, partial and the downside figure is underived.** Severity: **should fix**. Location: §2, slide 3. Show gross exposure (€26.2 mln), the run costs that continue after a stop, the derivation of €30.1 mln, and what part of the €7.6 mln security baseline can be justified on its own merits (NIS2) regardless of the AI case.
- **A-N6: draft and repository residue that breaks the fiction.** Severity: **should fix**. Location: §2 ("versie 6/7"), app. H ("herplanning C1", "context/sources.md", "bron V1…V10"), slide 3 ("op verzoek van de groep"). Replace these with in-world wording and APA citations.
- **A-N7: decision 4 asserts what §4 calls an assumption.** Severity: **should fix**. Location: decision 4 on p.1 and slides 1 and 10. Use "De Raad bevestigt na de juridische toets in Q1 de NIS2-toepasselijkheid en draagt dan de verantwoordelijkheid", so that it matches the *aanname* tag.
- **A-N8: Sales "bevestigt" but carries no commitment.** Severity: **should fix**. Location: §3, app. E. Name the accountable role (CCO or sales director), make the volume plan part of the commercial budget, and add a "Sales" column or row to the decision rights in Fig. 2. Confirming a number is not owning it.
- **A-N9: the €7.6 mln security baseline is not traceable to app. G, and the ramp parameter "25% / 37,5% / 37,5%" is unexplained.** Severity: **cosmetic**. Location: §2, app. H.
- **A-N10: the §4 title promises a COBIT owner per risk; the table has none.** Severity: **cosmetic** to **should fix**. Location: §4. Add an owner column (CISO, OT, Finance and so on) to the table.

### 5. Five hardest questions for the CIO

1. "Your payback went from 3.9 to 2.9 years because two assumptions were raised 'op verzoek van de groep'. What evidence changed between versions? If none, why should I approve against 2.9 rather than 3.9?"
2. "Three quarters of the benefit, €43.4 mln a year, is margin on extra volume. Which Sales executive has put that volume in the commercial plan, at what price? And what happens to the case if extra output only lowers overtime rather than adding sales?"
3. "Gate 1 passes at +1 OEE point, but your plan assumes +5 from go-live. If batch 1 delivers +2 at gate 2, I have 40% of the planned volume benefit. Do you still ask for tranche 3? Under which rule?"
4. "How do you get 47% gross margin from Ariston's 45.3% material and 18.2% services? And why value extra volume at gross rather than contribution margin?"
5. "If we stop at gate 1, what do I keep paying each year for the platform, the security baseline and the batch-1 run costs? How much of the €7.6 mln security baseline would you spend anyway for NIS2, with no AI programme at all?"

### 6. Ranked improvements (before 16 December)

1. **Re-anchor the headline.** Either justify OEE +5 and 60% sellable with evidence (rising demand per the case, a capacity-constraint argument, a benchmark) or present 3.9 years / €14.7 mln as the base case with 2.9 years as the upside. Show the combined downside (6.4 years, NPV −€33.8 mln) on slide 3, not only in the notes. Replace "op verzoek van de groep" with a neutral statement of what changed and why. Effect high, effort low.
2. **Tie the gate thresholds to the plan.** Add a ramp-up curve to benefits (for example 40% / 80% / 100% of the OEE gain in years 1–3 after go-live) and recompute. Alternatively, keep the thresholds and show "payback at threshold" in app. G. Make "≥ 50% verkoopbaar" consistent with the 60% base case. Effect high, effort medium.
3. **Make Sales an accountable owner.** Name the role, put the volume in the commercial budget, add Sales to Fig. 2 and the slide 5 mandates, and split the use-case table into volume (€43.4 mln, Sales) and cost (€14.4 mln, Operations). Effect high, effort low.
4. **Fix or explain the 47% margin, and the CFO-grade stop cost.** Show the gross exposure, the post-stop run costs, the derivation of €30.1 mln, and the no-regret NIS2 share of the security baseline. Effect high, effort low.
5. **Add a process/OT impact and change slide.** Use the §6 table: from/to, OT impact, what if it fails. Free the space by moving Gartner from slide 4 to one line or the notes. This closes a requirement the case explicitly assigns to the presentation. Effect medium-high, effort medium.
6. **Clean residue and align the labels.** Remove "versie 6/7", "C1", "context/sources.md" and the "bron V-n" codes, using APA citations instead. Tag "tien fabrieken" and "120 lijnen" where they first appear. Align the NIS2 wording of decision 4 with the *aanname*. Bound the veto in decision 2 text itself ("op grond van veiligheid of continuïteit; een betwiste stop gaat binnen vier weken naar de COO"). Effect medium, effort low.
7. **Add one SAFe sentence and the missing COBIT owners.** "De tranches zijn de guardrail van de Raad; Lean Portfolio Management verdeelt daarbinnen; elke toepassing is een epic met een lean business case (G0–G3)." Add an owner column to the §4 table, and a works-council line under privacy. Effect medium, effort low.

### Discussion

#### 1. Where I agree

- **We converge.** All three of us land on "ready after fixes" at 7.5/10. All three name the same credibility problem in the business-case text: "op verzoek van de groep" plus V6/V7 history (B-N11, my A-N1/A-N6). All three find the €7.6m security baseline untraceable to app. G (C-N13 shows the dedicated lines total only €3.9m). All three find the works council missing, and the plant veto only partly bounded.
- **B-N4 (OEE excludes planned downtime) is the strongest finding of round 2 for the CFO, and I missed it.** Predictive maintenance turns unplanned stops into planned ones. Measured OEE can therefore rise while sellable output does not. That hits 75% of the value (€43.4m) directly. It also sharpens my A-N2: the gate tests OEE, while the benefit depends on extra output hours. Measure the benefit on good output or TEEP, and gate on that.
- **B-N1 (no Maximo in the pilot plant) undermines a gate-1 value criterion.** "≥ 60% … werkorder in Maximo" cannot be measured in the plant with the most data. This is a CFO problem too: no cost line covers a CMMS roll-out, as opposed to an interface.
- **B-N7 and C-N1: the XP "migration" is a gateway.** Either the €2.7m is too low (replacement is not costed) or the 2029 "laag" rating is wrong. A CFO reads that as an under-costed liability, and the jury will ask. I support C's fix: keep XP at "middel / hoog" as named residual risk, rename "migreren", and optionally show replacement as an unfunded option.
- **C-N2 (NIS2 is a present duty).** If Buderus is in scope, it is non-compliant today. That changes the framing of the €7.6m: much of it is no-regret compliance spend, not an AI cost. It strengthens the CFO argument, and I want that framing in §2 (my A-N5).
- **C-N3 (isolation authority) and C-N5 (recovery in all ten plants before gate 1).** These are cheap fixes, mostly re-phasing within €1.5m. They make the board's "continuïteit" pillar credible.
- **B-N2 (no write conduit for category B) and B's point on a binding safety approver.** Decision 4 promises "aparte safety-, change- en securitygoedkeuring", while §5 has only "beoordelen". The decision text and the procedure must match. B-N3 (compressors are a production utility) is a correct, small fix.

#### 2. Where I disagree, and why

- **B: "stop cost after gate 1 = closed".** I hold this at partly. €23.2m is net of €3.0m of assumed benefits. It also omits the run costs that continue after a stop, and the €30.1m downside has no derivation. A CFO wants gross exposure plus the annual tail.
- **B improvement 6: lock-in and data volume as a top-7 item.** It is valid for the architecture, but three sentences and one run-cost assumption for egress are enough. It does not belong in the joint top fixes.
- **B: replace the decision text on slide 10 with a dependency table.** I keep my round-2 position. Keep the bookend but compress it to one line per decision. The freed space can hold B's dependency view or the missing process-impact content. The decisions must stay visible at the close.
- **C-N9 (HSM and dual signing) and C-N14 (article numbers, Annex I).** These are correct for a security design document. In a 6–8 page position paper they are appendix-level at most. One sentence on an OT-side second approval is proportionate. Article numbers are cosmetic.
- **C-N4 (remote-access interim design).** I agree with the substance, but it needs only one sentence (temporary central jump host or tunnels under signed acceptance until the plant's IDMZ is live) plus a corrected gate-1 wording. It does not need a new section.
- **Priorities for 16 December.** B and C rank mostly technical items first. The jury includes a role-played CFO, and the case names CFO criticism explicitly. If the group has limited time, the headline-payback and output-measurement fixes must come before key custody, data volume or SL-T per zone.

#### 3. Effect on my verdict

My verdict is unchanged: **ready after fixes, 7.5/10**. B-N4 and B-N7/C-N1 add CFO-relevant weaknesses that I had not seen: benefits measured on a gameable metric, and an under-costed legacy liability. C-N2, on the other hand, gives the group a stronger no-regret argument for the 2027 spend. These roughly offset. All the issues are fixable in text and tables before 16 December. None requires a new strategy.

#### 4. Top 3 improvements across all three reviews

1. **Make the business case CFO-proof.**
   - Headline the prudent case (3.9 years, NPV €14.7m) or justify the raised assumptions with evidence, such as the case fact of rising demand. Drop "op verzoek van de groep".
   - Measure and gate the benefit on good output or TEEP, not on OEE that excludes planned downtime (B-N4).
   - Add a ramp-up curve that matches the gate thresholds (A-N2).
   - Show the 47% margin derivation, and give gross stop exposure plus the run-cost tail.
   - Make Sales an accountable owner, with a named role and the volume in the commercial budget.
   - Split the €7.6m baseline and present the NIS2 share as no-regret spend (C-N2, C-N13).
2. **Make the risk claims match the plan.**
   - Keep XP at "middel / hoog" after the 2029 gateways, or cost the replacement, and rename "migreren" (B-N7, C-N1).
   - Before gate 1: offline backups and restore-tested bottleneck lines in all ten plants (C-N5).
   - Define the isolation authority, RPO and a 24/7 SOC with its run cost (C-N3, C-N6, C-N7).
   - State NIS2 as a present duty with precautionary registration, and align the decision 4 wording with that.
3. **Close the gaps where a gate or a decision depends on the execution chain.**
   - Maximo for the pilot plant, or a measurement in its own CMMS (B-N1).
   - A category-B write conduit with a binding safety, OT and CISO approval that matches decision 4. Take compressors out of category B (B-N2, B-N3).
   - Bound the plant veto in the decision text itself.
   - Add a process/OT impact slide in place of Gartner on slide 4.
   - Remove the V6/V7, C1 and repository residue.

---

# Reviewer B · IT/OT enterprise architect


### 1. Verdict

**Ready after fixes, 7.5/10.** In round 1 I gave 6.5, and I lowered that to 6.0 after the round-2 exchange.

The structural errors I raised are mostly fixed. The runway is now explicitly funded from tranche 1: all ten IDMZs are live by end 2027, before batch 2. A minimal Maximo integration comes in H1 2027 for batch 1. There is one AI autonomy table with a gated route to automatic action. OEE has a definition and a re-baseline rule. What still stops it scoring higher is the detail an architect will probe. The pilot plant has no Maximo, but the plan still promises Maximo work orders and a Maximo gate criterion. Category B (automatic action) creates a write path into the PLC that the architecture does not show. Compressors are classed as "non-production loads". The OEE definition, which excludes planned downtime, can be inflated by the use case itself. Data volume and lock-in below the protocol layer are still missing.

### 2. Feedback per deliverable

#### PoV paper

**Strengths**
- **§5 runway rule ("de runway voor batch N+1 komt af terwijl batch N uitrolt").** It is made concrete per half-year: H1 2027 gives the start platform, data model, MLOps, minimal Maximo and the batch-1 IDMZs. H2 2027 gives the IDMZs in the seven next plants. In 2028 each plant gets its MES template and ERP-MES-Maximo integration before go-live. App. G funds the 2027 IDMZ work from tranche 1 (€4.8m of the €8.7m line), and App. E makes "IDMZ live in alle 10 fabrieken" a gate-1 risk criterion. This resolves the tranche-versus-runway contradiction from round 1.
- **§5 AI autonomy table.** There is one table with category A ("AI adviseert, een mens beslist en handelt") and category B ("de actie zit in de PLC en loopt automatisch"). The entry conditions for B are reversible, inside an OT/Engineering safety limit, never touching the SIS, and at least three months in A at the agreed accuracy. Who does what is explicit: the business owner requests, OT/Engineering, the CISO and the A&SB assess, and the plant manager decides per line. The plant manager or the CISO can always revert to A. Quality now says plainly that "Operator keurt af" in A, with a PLC reject gate only as B from 2029 at the earliest. That closes my round-1 write-back inconsistency.
- **Fig. 3 (Purdue/ISA-95).** This is still textbook. L3 now reads "Lokale MES-instantie · edge-cluster · lokale historian" and "draait door als de verbinding wegvalt". The IDMZ includes staging, and "de edge haalt op, de cloud duwt niets" is the right pull model for downward flows. The IT→OT row in §4 adds signing, an offline test rig, OT change approval and rollback.
- **§6 alert-to-work-order flow (steps 1–7).** It is coherent and uses correct CMMS semantics: a work request first, which the planner converts into a work order. Completion data feeds back as training data. The Maximo link is placed at office level "zonder pad naar OT", which is the correct boundary.
- **§2 OEE.** It is defined as "beschikbaarheid × prestatie × kwaliteit over de geplande productietijd". The +5 points are attributed to availability and performance only, with scrap counted separately to avoid double counting. The re-baseline rule is good: "wijkt die af van 65%, dan schuift het doel mee, niet de verbetering".
- **App. E gates are now quantitative.** Examples: alert accuracy ≥70% over ≥3 months, ≥60% of confirmed alerts become work orders, OEE ≥+1 point, recovery tested on ≥95% of lines within RTO, and IEC 62443 SL-T reached at gate 2. These are leading indicators for predictive maintenance, as I asked.
- Non-case facts now carry a *groep* label and are listed as working hypotheses in App. H. OEM tunnels close only after the redundant jump host has been tested with each supplier. XP cell isolation (€0.9m) and passive monitoring (€1.5m) are separate budget lines.

**Weaknesses**
- **Maximo in the pilot plant (§6, last sentence).** "De pilotfabriek heeft ... nog geen Maximo". This is the plant with the most sensor history and the strongest predictive-maintenance case. No roadmap item or cost line says when it gets Maximo, and a CMMS roll-out (asset register, failure codes, planners) is not a "koppeling". The gate-1 criterion "≥60% van de bevestigde meldingen wordt een werkorder in Maximo (batch 1)" can therefore not be measured in one of three batch-1 plants. Maximo coverage in the other two batch-1 plants is not stated either. The BAM in App. B ("één groepsproces in Maximo") assumes a uniformity the paper itself denies.
- **The asset mapping is missing.** Turning an alert into a work order needs machine IDs in the ISA-95 model to match Maximo asset numbers. Step 7 (feedback as training data) also needs disciplined failure and cause codes. Neither is mentioned, and the €0.4m budget for 2027 looks like interface work only.
- **Category B has no write path in the architecture.** Fig. 3 and the §4 table say integration is "alleen-lezend via de edge", and the arrows only go up. A PLC reject gate or automatic load switching needs a conduit from the edge (L3) into L1. The paper needs to name that conduit, set its IEC 62443 SL-T, and state its fail-safe default when the model or edge fails (for example, divert to manual inspection rather than pass). It should also confirm that the PLC stays the authority, with the AI only writing a request tag. Without this, "automatisch handelen ... na aparte goedkeuring" is a governance gate without a technical design.
- **"Persluchtcompressoren" listed as non-production loads (§5 table).** Compressed air is a production utility. Shedding compressors drops header pressure and can stop pneumatic stations. Remove compressors from the B scope, or allow only sequencing within a pressure band set by OT.
- **"G2" is undefined.** The AI table says "per lijn bij G2". App. E only mentions "kleinere poorten (G0 selectie tot G3 waardebewijs)" and never defines G1 or G2. The board gates are called "Poort 1/2", so a reader will confuse G2 with Poort 2 (December 2028).
- **Decision 4 versus the §5 rule.** Decision 4 promises "aparte safety-, change- en securitygoedkeuring". §5 says OT/Engineering, the CISO and the A&SB "beoordelen" and the plant manager "beslist", so nobody holds an explicit approval or veto on safety. Name a functional-safety approver (HSE or the machine-safety owner) and make the CISO and OT approval binding, not advisory.
- **The OEE definition can be gamed by the use case itself.** Planned downtime falls outside the denominator. Predictive maintenance turns unplanned stops into planned ones, so availability rises even if total stop hours stay the same. Yet the €43.4m "marge op verkoopbare extra output" depends on real extra output hours. Measure the business-case benefit in output per calendar or available time (TEEP or good units), or count planned maintenance in the base. The micro-stop threshold, the treatment of changeovers and the source of the ideal cycle time are also still missing.
- **The place where OEE is computed is only implied.** The §6 table says "Edge en lokale MES". Fig. 3 puts "één OEE-definitie" and the OEE cockpit at L4 (cloud), and L3 only "buffert data". State plainly that live OEE is computed at L3 (edge or MES) and that the cloud only aggregates. Also say how batch-1 plants compute live OEE in Q3 2027, since the MES template only arrives in 2028.
- **The runway is one batch ahead only for the IDMZs.** The MES template and line zoning for batch 2 are built in 2028 ("per fabriek ... vóór de livegang"; "zones per lijn vlak vóór die lijn koppelt"). Batch 2 goes live from Q2 2028 and tranche 2 opens at gate 1 in December 2027. That leaves about 3–5 months for the first batch-2 plants to get an MES template, which is risky where a plant has no MES today. Either call this just-in-time and add a buffer, or move the first MES template instance into H2 2027, to be funded by tranche 1.
- **Legacy "migreren" versus "alleen-lezende gateways" (Fig. 4, App. G €2.7m).** A gateway is not a migration: the XP hosts stay. §4 itself says "XP-systemen blijven onpatchbaar tot ze vervangen zijn", yet the exposure table drops the XP lines to "laag / hoog" by end 2029. Either cost XP replacement or keep the residual risk at medium.
- **Lock-in and data volume (round 1) are still largely open.** The platform review lists "exit-, data-export- en supporteisen". Nothing addresses an open table format for the lakehouse, model portability, edge orchestration exit, or the choice between building on a hyperscaler and buying an industrial IIoT suite. Risk 10 is rated "laag / middel", which is too low for a platform holding every plant's data and models. There is also no word on bandwidth per plant, feature extraction at the edge, keeping vibration and vision raw data local, or cloud egress and storage inside the €9.4m annual run cost.
- **Board-credibility point (not architecture, but a jury will notice).** §2 and App. H say that two assumptions "op verzoek van de groep" were raised (OEE +5 instead of +3, 60% instead of 50% sellable), and that 70% "ligt boven de typische 60–67%". The base case thus rests on the optimistic set, while the prudent set gives 3.9 years and an NPV of €14.7m. The wording "op verzoek van de groep" is internal history. Also, the €7.6m "securitybasis" cannot be traced to specific App. G lines.

#### Board deck

- **Slide 7** is still the strongest slide: it gives the R4 answer, the hybrid/federated choice and the AI table in one view. But the paper says "Eén tabel, dezelfde in deze paper en in de presentatie", and the slide version is not the same table. It drops the "Wie beslist en handelt" column and the "Nieuwe toepassingen" row. The caption reduces the B route to "plantmanager beslist per lijn" and leaves out OT, the CISO and the A&SB. The energy row has no timing. Either make the slide version identical or drop the claim.
- **Slide 9** matches Fig. 4 exactly, so roadmap consistency between paper and deck is now good. The tranche amounts, batch sizes, gate dates and Q3 2027 batch-1 go-live all agree with §2, §8 and App. E/G. But there is still no visible dependency view: which IDMZ, Maximo, MES or OEE item must be live before which batch. The runway sequence lives only in the slide 7 notes. That was my improvement #8 and my D1 compromise.
- **Slide 10** still repeats the five decisions word for word (the notes say "Herhaal de vijf besluiten woord voor woord"). In D1 I agreed to keep the bookend, but with one line per decision. The freed space should hold the runway and dependency view.
- **Slide 4** says "AI Canvas: de AI voorspelt, de planner bevestigt, Maximo maakt de werkorder". In the paper the planner converts a work request into a work order, and in the pilot plant there is no Maximo. Align the wording.
- **Slide 3 notes and the slide footnote** ("Aannames verhoogd op verzoek van de groep", "Twee wijzigingen ten opzichte van V6") are internal version history in a board narrative. This is the same kind of issue as the round-1 MES note, which has now been removed from slide 7.
- **Slide 6** has a three-column exposure table that is consistent with the paper's five columns. Fine.

### 3. Judgement per round-1 finding

| Round-1 finding / improvement | Status | Evidence |
|---|---|---|
| Runway not one batch ahead (IDMZ, MES, Maximo all in 2028) | **Partly** | IDMZs for 7 plants are live in H2 2027 from tranche 1 (§5, App. G, App. E). The MES template and line zoning for batch 2 are still built in 2028, just-in-time. |
| Predictive maintenance in 2027 depends on 2028 Maximo integration | **Partly** | Minimal Maximo moves to H1 2027 (€0.4m). But the pilot plant has no Maximo (§6), with no date or cost for it. |
| OEE before the MES template exists | **Partly** | Definition and re-baseline rule are added. How batch-1 plants compute live OEE in 2027 without the MES template is not stated. |
| Tranche gating contradicts the runway / unexplained stop cost | **Closed** | Tranche 1 explicitly funds the batch-2 IDMZs (slide 6 notes "uit tranche 1"). Stop after gate 1 = €23.2m, which equals the 2027 net cash. |
| Effort underestimated (segmentation, MES template, legacy, XP) | **Partly** | Segmentation is now bottom-up at €8.7m, and XP isolation €0.9m and monitoring €1.5m are separate. MES template is still €2.0m. XP replacement is still not costed (gateways only). |
| Batch 1 unrealistic (about 4 months) | **Partly** | Go-live moves to Q3 2027 and the paper admits gate 1 rests on "drie tot vijf maanden meetdata". That is still about 5–7 months from a February platform choice to production, alongside 10-plant security work. |
| OEE undefined, no compute location | **Partly** | The formula and planned-time basis are given. Micro-stops, changeovers and ideal cycle time are missing. The compute location is implied ("Edge en lokale MES"), not stated. |
| Lock-in only at the protocol layer | **Partly** | Exit, data-export and support requirements appear in the Q1 platform review. Lakehouse format, MLOps and edge orchestration exit, and hyperscaler versus IIoT suite are not addressed. |
| Data volume ignored | **Open** | No bandwidth, edge feature extraction or egress and storage assumptions. "Vision-edge in eigen zone" is the only hint. |
| Write-back inconsistencies (energy, quality) | **Partly** | The A/B table resolves quality. The B route lacks a write conduit in the architecture, and compressors are wrongly classed as non-production loads. |
| Invented facts presented as facts | **Closed** | *groep* labels in the body, plus App. H: "werkhypothese, te bevestigen door de OT-nulmeting". |
| Quantitative gate criteria, leading indicators for predictive maintenance | **Closed** | App. E: ≥70% accuracy, ≥60% work-order uptake, +1/+2 OEE points, RTO tests, SL-T. |
| Edge model updates under OT change | **Closed** | §4 row "Van IT naar OT": signed, offline test rig, OT change, edge pulls, rollback. |
| OEM tunnels closed before the jump host exists (agreed in round 2) | **Closed** | §8: the jump host stands in February and is tested with each supplier, and only then do tunnels close, with an emergency fallback. The jump host is redundant (§4). |
| Passive OT monitoring in all plants plus XP cell isolation, budgeted (D3) | **Closed** | App. G: €1.5m and €0.9m in 2027. Signed risk acceptance of at most six months as the fallback. |
| Plant veto bounded (D2) | **Partly** | Exceptions and risk acceptances carry end dates. The go/no-go itself is still unbounded in the paper; the safety and continuity grounds appear only in the slide 5 notes. |
| Business case updated after re-phasing (D6) | **Closed** | V7 re-phased: the security year costs 0.5 years of payback (3.4→3.9 on the same assumptions). Slides 3 and 9 are updated. |
| Deck: duplicate decisions on slide 10 | **Open** | Still word for word. |
| Deck: runway/dependency slide | **Open** | Not added. It is in the slide 7 notes only. |
| Deck: MES label on L4 / internal note on slide 7 | **Closed** | L3 now shows "Lokale MES-instantie" and L4 the "MES-sjabloon" as a group artefact, which is defensible. The note has been removed. |

### 4. New findings

- **B-N1 · Maximo coverage gap in batch 1. Severity: high.** Locations: §6, App. E (gate-1 value criterion), App. B, App. G. The pilot plant has no Maximo, and coverage in the other batch-1 plants is not stated. No cost or date covers a Maximo roll-out, as opposed to an interface. The gate-1 "≥60% werkorder in Maximo" criterion cannot be measured plant-wide.
- **B-N2 · No write conduit for category B. Severity: high.** Locations: Fig. 3, §4 ("alleen-lezend via de edge"), §5 rule, decision 4. Automatic action needs an edge-to-PLC conduit with an IEC 62443 SL-T, a PLC-side interlock (the AI writes a request tag and the PLC decides), a watchdog and a fail-safe default. The paper should name a functional-safety approver, and the CISO and OT approval should be binding, not "beoordelen".
- **B-N3 · Compressors are classed as non-production loads. Severity: should fix.** Location: §5 AI table, energy row. Compressed air is a production utility. Limit B to HVAC, lighting and stand-by, or to compressor sequencing within an OT-set pressure band.
- **B-N4 · The OEE denominator excludes planned downtime. Severity: should fix.** Locations: §2 "Eén OEE-definitie", App. H. Predictive maintenance shifts stops from unplanned to planned and inflates availability without adding output. Gate OEE can then improve while the €43.4m output benefit does not. Measure the benefit on output or TEEP, and add micro-stop, changeover and ideal-cycle-time rules.
- **B-N5 · "G2" undefined and easily confused with Poort 2. Severity: should fix.** Locations: §5 table and rule, slide 7, App. E. Define G0–G3 in one line and use different labels for board gates and use-case gates.
- **B-N6 · Deck AI table is not "dezelfde" table. Severity: cosmetic.** Locations: §5 ("Eén tabel, dezelfde in deze paper en in de presentatie") versus slide 7. The slide drops the decision column and the new-use-cases row, and its caption gives only "plantmanager beslist".
- **B-N7 · Legacy "migreren" is really gateways, while exposure drops to low. Severity: should fix.** Locations: Fig. 4 and slide 9 ("nu migreren"), App. G (€2.7m gateways), §4 exposure table and residual-risk text. Either the cost or the risk rating is wrong.
- **B-N8 · MES template runway is just-in-time for batch 2. Severity: should fix.** Locations: §5 runway paragraph, App. G (€2.0m in 2028). The first batch-2 go-lives in Q2 2028 leave about 3–5 months after tranche 2 opens. Either state it as an accepted risk with a buffer, or pull one reference MES-template plant into H2 2027.
- **B-N9 · Live OEE in batch 1 before any MES template. Severity: should fix.** Locations: §6 table ("Edge en lokale MES"), Fig. 3, §5. Say that OEE is computed on the edge in batch-1 plants and keeps running offline. Today the text only says the edge "buffert".
- **B-N10 · The maintenance cockpit is missing from the architecture. Severity: cosmetic.** Location: Fig. 3 lists only the "OEE-cockpit". §6 step 3 and the Fig. 3 caption ("advies gaat naar de cockpit en Maximo") rely on an "onderhoudscockpit".
- **B-N11 · Internal history in board text. Severity: should fix.** Locations: §2 and App. H "op verzoek van de groep verhoogd"; slide 3 footnote and notes "V6/V7". Present the prudent case next to the base case as a CFO choice, not as a group request. The €7.6m "securitybasis" should be traceable to App. G lines.

### 5. Five hardest questions for the CIO

1. Your pilot plant has no Maximo. In Q3 2027 a model flags a bearing there. Walk me through the alert to a closed work order, and tell me how that plant counts towards your gate-1 criterion "≥60% wordt een werkorder in Maximo".
2. In 2029 the quality model is moved to category B. Physically, what writes to the PLC: which conduit, which security level, and which tag? What does the reject gate do when the edge node dies mid-shift? Who signs the functional-safety assessment, given that the plant manager decides?
3. Your OEE excludes planned downtime, and predictive maintenance converts unplanned stops into planned ones. How do you prove to the CFO that the +5 points are extra sellable output and not a reclassification of stops?
4. Ten IDMZs, passive monitoring, 18 XP cells, offline backups, recovery tests and a batch-1 go-live, all in 2027, with a platform chosen in February. How many OT engineer-days is that? Which batch-1 milestone do you drop first when capacity runs short?
5. In 2031, what does leaving the platform supplier cost? Name the table format, the model format and the edge-orchestration exit route. How much raw vibration and vision data leaves each plant per day, and what does that cost inside your €9.4m run budget?

### 6. Ranked improvements (doable before 16 December)

1. **Close the Maximo gap (B-N1).** Add one sentence and one cost line. State which batch-1 plants have Maximo today (*groep*). Either bring the pilot plant onto Maximo in H1 2027 (a CMMS roll-out, including asset-ID mapping to the ISA-95 model and failure codes) or measure its gate-1 work-order criterion in its own CMMS. Align slide 4 ("werkaanvraag → werkorder").
2. **Give category B a technical gate (B-N2, B-N3, B-N5).** In §5, add the write route: edge → dedicated conduit → PLC request tag, with the PLC logic as the authority, a watchdog, a fail-safe default and its own IEC 62443 SL-T. Make the safety, OT and CISO approval binding in line with decision 4. Remove compressors from B. Define G0–G3 in one line. Copy the full table onto slide 7, or drop "dezelfde".
3. **Fix OEE locality and gaming (B-N4, B-N9).** Say that live OEE is computed at L3 (edge in 2027, MES from 2028) and only aggregated in the cloud. Add micro-stop, changeover and ideal-cycle-time rules. Track the business-case benefit on good output or TEEP next to OEE.
4. **Make the runway honest per element (B-N8).** Add a small dependency table, either in §5 or replacing the duplicated slide-10 text, with these rows: IDMZ (one batch ahead), Maximo (H1 2027 batch 1; per plant before go-live), MES template (just-in-time in 2028, or pull a reference plant into H2 2027), line zones (just before each line), legacy gateways (design in 2028). Show it on slide 10, with the decisions cut to one line each.
5. **Reconcile the legacy story (B-N7).** Either rename "migreren" to "read-only connection via gateways, XP hosts stay isolated" and keep the XP exposure at medium/high, or add an XP replacement cost line and keep low/high.
6. **Close the lock-in and data-volume gap in three sentences (§5 or App. F, risk 10).** Cover platform-review exit criteria (open table format, portable model format, edge orchestration exit, data-export SLA), the hyperscaler versus IIoT-suite framing, and the principle that raw high-frequency and vision data stay at the edge with features up. Add a run-cost assumption for egress and storage, and raise risk 10 to medium/medium.
7. **Remove internal history from board text (B-N11).** Rewrite "op verzoek van de groep" as "base case versus prudent case; the CFO chooses which one sets the gate". Delete the V6/V7 references from the slide 3 notes, and show the €7.6m security baseline as a subtotal in App. G.

### Discussion

#### 1. Where I agree

- **C-N4: the February jump host for seven plants without an IDMZ.** This is the strongest new finding of the round, and it sits in my own focus area (the runway), where I missed it. §8 has the jump host standing and tested "met elke leverancier" in February, followed by tunnel closure. But Fig. 3 places the jump host in the IDMZ, and §5 builds the IDMZs for the seven next plants only in H2 2027. That is the same kind of error as the round-1 Maximo problem: something is used before it is delivered. It belongs in the same dependency table as my B-N1 (Maximo in the pilot plant) and B-N8 (MES template just-in-time).
- **C-N1 and my B-N7: XP "migratie" is only a gateway.** Two reviewers found this independently. Keep the XP lines at "middel / hoog" after 2029, or fund real replacement, and rename "migreren".
- **A-N2: gate thresholds are not tied to the plan.** I checked it against App. G. 2027 benefits of €3.0m equal roughly 25% of €57.8m over about 2.5 months, so the plan books the full effect from go-live with no ramp. A gate pass at "+1 punt" against a +5 plan, next to "≥ 80% van plan" at gate 2, is contradictory. It also compounds my B-N4: an OEE definition that excludes planned downtime lets the gate OEE rise through reclassified stops while output does not. Both fixes belong together, with a ramp curve and the benefit measured on good output or TEEP.
- **A-N1: the headline rests on assumptions raised "op verzoek van de groep".** This matches my B-N11. A also flags A-N3, the 47% margin that does not follow from 45.3% + 18.2%. I cannot check Ariston's cost structure, but if A is right, the volume benefit drops by about €9.7m a year and the 2.9-year headline goes with it.
- **C-N3, C-N6, C-N7: isolation authority, RPO and the SOC.** These are correct. C is also right that "schakelt naar handbediening" is often impossible. The realistic first step is to cut the IDMZ conduit while the lines keep running, and the architecture already makes that the single cut point.
- **C-N9: signing-key custody.** This links to my B-N2. A category-B write path and model pulls both need a second, OT-side approval that the edge verifies, so a compromised cloud tenant cannot reach the PLC.
- **C-N5 and C-N15: recovery in all ten plants before the baseline changes, and the tabletop before batch-1 go-live.** Agreed. Every IDMZ, TAP and cell-firewall install is itself an OT change that needs a way back.
- **A and C on the plant veto, the works council and the €7.6m trace.** Agreed. All three of us flag the €7.6m baseline as untraceable to App. G (A-N9, C-N13, my B-N11).

#### 2. Where I disagree, and why

- **A, strengths: "The AI autonomy table ... is identical on slide 7."** It is not. Slide 7 drops the "Wie beslist en handelt" column and the "Nieuwe toepassingen" row. Its caption reduces the B route to "plantmanager beslist per lijn", leaving out OT, the CISO and the A&SB. The paper claims "dezelfde" table (B-N6). This matters because the decision rights for automatic action are exactly what the board is asked to adopt in decision 4.
- **A, Gartner off slide 4 for a process/OT-impact slide.** I partly concede. The case says "gebruik waar passend", so Gartner is optional, but the presentation must explain the "proces- en OT-impactanalyse en advies over verandermanagement". That makes A's slide the stronger claim on space. But the cheapest space is still slide 10, where the five decisions are repeated word for word. Shorten slide 10 to one line per decision and put the impact and change content there. Keep Gartner as one line on slide 4. The runway dependencies can go in as an extra row on slide 9.
- **C-N2, Annex I because the case says "energiesector".** One sentence is fine, but I would not give it weight. Annex I covers energy operators (electricity, gas, district heating and similar), not manufacturers of heating equipment. The real point in C-N2 is the precautionary registration and treating the roadmap as the NIS2 improvement plan. I support that, phrased conditionally ("indien in scope"), because scope is still an *aanname*.
- **C-N5 scope.** Restore tests on every line in all ten plants in 2027 would collide with the OT capacity risk the paper already rates high (risk 9). I support C's narrower version: offline backups of all PLC and SCADA everywhere in Q1, and restore tests on bottleneck lines per plant before gate 1. Not a full restore test on every line.
- **A, "decisions verbatim identical on slides 1 and 10" as a strength.** Consistency is good, but repeating 150 words on 1 of 10 slides costs the space the case requirement needs (see above).

#### 3. Effect on my verdict

Verdict unchanged: **ready after fixes**. I lower my score from **7.5 to 7.0**. C-N4 is a sequencing defect inside my own focus area (remote access depends on IDMZs that arrive six months later). A-N2 shows that the gates can pass while the plan fails, which makes my B-N4 worse. Both are fixable before 16 December with text, one dependency table and a ramp curve in App. G. They do not need a new architecture.

#### 4. Top 3 improvements across all three reviews

1. **One dependency table that fixes every "used before delivered" error** (C-N4, B-N1, B-N8, C-N5, C-N15, C-N11). Rows: jump host (interim design for the seven plants until their H2 IDMZ, vendor tests spread over H1, break-glass rules), Maximo (which batch-1 plants have it; the pilot plant's route and cost), MES template (just-in-time in 2028 with a buffer, or a reference plant in H2 2027), offline backups (all plants, Q1 2027), tabletop (before batch-1 go-live), and the exposure drops (each tied to the control that causes it). Put it in §5 and as a row on slide 9. Effect high, effort low.
2. **Make the business case and the gates CFO-proof together** (A-N1, A-N2, A-N3, B-N4, B-N11). Show the base and prudent cases side by side without "op verzoek van de groep". Add a ramp curve and recompute. Make the OEE gate thresholds relative to the plan, and measure the volume benefit on good output or TEEP, not on OEE with planned downtime excluded. Show or correct the 47% margin, and trace the €7.6m to App. G. Effect high, effort medium.
3. **Make the OT boundary rules executable** (C-N1/B-N7, C-N3/C-N6/C-N7, B-N2/C-N9, B-N3). Keep the XP exposure honest, or fund replacement, and rename "migreren". Pre-authorise who may cut the IDMZ conduit, name one incident commander, and add an RPO and a 24/7 OT-capable SOC with its run cost. Give category B a designed write conduit: PLC request tag, watchdog, fail-safe default, its own SL-T, an OT-side second signature, and binding safety, OT and CISO approval. Take compressors out of B. Effect high, effort low.

### Joint statement

I sign with these edits:

1. **Point 1:** replace "judge version 2 of the Buderus Point of View **ready after fixes** at **7.5/10** (range 7–8 depending on the fixes made)" with "judge version 2 of the Buderus Point of View **ready after fixes** at **7.0–7.5/10** (A and C 7.5, B 7.0; range 7–8 depending on the fixes made)".
2. **Point 5:** replace "close the execution gaps that a gate or decision depends on: Maximo coverage in the pilot plant," with "close the execution gaps where something is used before it is delivered, in one dependency table: the February jump host and tunnel closure for the seven plants whose IDMZ only arrives in H2 2027 (interim design and break-glass rules), Maximo coverage in the pilot plant, the MES template for batch 2,".

**Final score: 7.0/10, ready after fixes.**


---

# Reviewer C · OT cyber lead


### 1. Verdict

**Ready after fixes, 7.5/10** (round 1: 6.5/10).

The authors fixed the order of work. 2027 is now a security-baseline year in all ten plants: passive OT monitoring, XP cells, an IDMZ in every plant, tested recovery and NIS2. The baseline is budgeted line by line (App. G), sits in the gate criteria (App. E) and shows up as an exposure table per plant group (§4, App. F, slide 6). The IT→OT chain, the order "jump host tested, then tunnels closed" and the incident-and-recovery block are new and mostly right. What stops me from going higher:
- The exposure table claims more than the plan delivers. The XP lines drop to "laag" in 2029 through a "migration" that is only a read-only gateway.
- Recovery is promised "in all ten plants" in 2027, but gate 1 tests it on batch 1 only.
- There is no RPO, and no named authority to isolate a plant at night.
- The NIS2 text treats compliance as a 2027 project, while the Cyberbeveiligingswet has applied without a transition period since 15 August 2026.

### 2. Feedback per deliverable

#### PoV paper

**Strengths**
- **§2 and §4, App. G: the baseline is real money and comes first.** Monitoring €1.5m, XP isolation €0.9m, IR and recovery €1.5m, IT→OT transfer €0.7m and NIS2 €0.4m are separate lines. Batch 1 goes live in Q3 2027 on an IDMZ built in H1 2027 (§5 runway), and the 72 lines of the next batches go live in 2028 "op OT-DMZ's die er al staan" (slide 9 notes). The core sequencing complaint from round 1 is resolved: no plant is connected before it is protected.
- **§8, first hundred days: the order of work is right.** Monitoring starts in January, before the XP isolation plan in March. The isolation rules can therefore be based on flows that were actually observed rather than guessed, and that is how cell firewalls should be introduced on legacy lines.
- **§4 "Van IT naar OT" row and the fig. 3 IDMZ text: the IT→OT chain.** The chain reads "ondertekend, offline getest op een testopstelling, goedgekeurd onder OT-change, door de edge opgehaald via de IDMZ, altijd terug te draaien", and "de cloud duwt niets". This is the pull-through-staging pattern I asked for. BAI07 is now used correctly.
- **§4 exposure table: honest about impact.** Impact stays "hoog" in every cell, with the line "segmentatie verlaagt de kans, niet de schade. Daarom horen incidentrespons en herstel bij de basis". That is the right message for a board.
- **App. E: security exit criteria with numbers.** The gates now include "Herstel van PLC-configuratie getest op ≥ 95% van de batch-1-lijnen binnen de RTO", "IEC 62443 SL-T gehaald … pentest per fabriek" (gate 2) and "Geen OT-incident … aangetoond met OT-monitoring". That last criterion is measurable now, which it was not in round 1.
- **§4 NIS2 paragraph: the scope reasoning is honest.** "Ketelproductie alleen valt daar niet onder" is correct: boilers and radiators fall under NACE C25, which is not in Annex II, so scope rests on the electrical-equipment and machinery activities. A legal check is planned. The 24 h / 72 h / one-month sequence and the board duties (approve, oversee, train) match Art. 23 and Art. 20. The date of the Cyberbeveiligingswet (15 August 2026) is correct.
- **§3, last line: the plant veto is bounded.** A baseline step that slips needs "een getekende risicoacceptatie van maximaal zes maanden met compenserende maatregelen". App. F lists the compensating measures for an XP cell that is late: alarms on the cell, remote access off, USB blocked and a spare image ready. That is concrete and good.

**Weaknesses**
- **The XP exposure falls to "laag" for the wrong reason (§4 table, App. F, slide 6).** The 2029 step for the 18 lines is "Legacy-migratie: alleen-lezende gateways (18 lijnen × € 0,15 mln)" (App. G). A gateway does not remove XP. The paper's own residual risk says so: "XP-systemen blijven onpatchbaar tot ze vervangen zijn". Connecting those lines in 2029 adds a conduit; it does not take one away. The likelihood should stay "middel", or the paper should fund and plan real replacement of the XP HMIs and engineering stations. Calling the step "migreren" (fig. 4, slide 9) suggests replacement that is not in the budget.
- **"Getest herstel" in all ten plants is not what the gate tests.** §2 lists "getest herstel" in all ten plants in 2027, but gate 1 tests recovery on "≥ 95% van de batch-1-lijnen". The seven plants that stay at "middel / hoog" through 2027 (§4 table) are exactly the ones without a tested recovery until gate 2. Offline backups and a restore test of the bottleneck lines in all ten plants are cheap. They belong in Q1–Q2 2027, before the baseline changes start, because every IDMZ, TAP and cell-firewall install is itself an OT change that needs a way back.
- **Incident response has an RTO but no RPO and no isolation authority (§4 "Incidentrespons").**
  - "8 / 24 / 48 uur" is an RTO. There is no RPO: how old may the restored PLC/SCADA configuration and recipe data be (for example, the last approved change), and how often are backups taken and checked for integrity?
  - "De fabriek isoleert" does not say who. Can the SOC or the OT on-call engineer cut the IDMZ conduit at 03:00 without the plant manager? Can the CISO order a plant isolated against a plant manager who wants to keep running?
  - §3 makes the plant manager "lead local incident response" and the CISO "lead" the incident. That is two leaders with no named incident commander.
  - "Schakelt naar handbediening" is not possible on many lines. The normal first step is to cut IT/OT at the IDMZ while the lines keep running.
- **The SOC is a box, not a service (fig. 3, App. D DSS05).** The paper does not say whether the SOC is in-house or managed, whether it is 24/7, whether it is OT-capable, or where it sits in the run costs. Without a 24/7 function, nobody can meet the 24-hour NIS2 early warning at a weekend. An "incidentrespons-retainer" appears only in the canvas partners (App. A), not in the budget.
- **NIS2 is treated as a future project, while the duties already apply.**
  - The Cyberbeveiligingswet has applied since 15 August 2026 with no transition period, and it includes a duty to register (with the NCSC entity register).
  - The paper puts the legal check in Q1 2027 and "NIS2-maatregelen" in the 2028 column of fig. 4. If the scope assumption holds, Buderus is out of compliance today and will be until the baseline is complete. The board should hear that plainly, register as a precaution, and adopt the roadmap as its compliance plan. Gate 1 already mentions an "NIS2-verbeterplan", which is the right instrument.
  - The case says Buderus is "in de energiesector". The paper reasons only through Annex II (manufacturing) and never mentions Annex I (energy). If any activity falls under Annex I, Buderus is an essential entity, with proactive supervision and higher fines. That deserves one sentence.
  - The paper cites ENISA but never the articles. Naming Art. 20, 21 and 23 would cost one line.
- **Remote-access timing does not fit the architecture (§8 vs fig. 3).**
  - The jump host sits in the IDMZ (Level 3.5), but in February only batch 1 has a planned IDMZ (H1). The other seven get theirs in H2. Where does the February jump host connect for those seven plants? If it is central, it lands on a flat network. If it is per plant, it is not there yet.
  - Testing "met elke leverancier" in one month across ten plants is not credible. The OEM contract changes (§6) have no date.
  - The "noodprocedure als terugval" (break-glass) has no owner, no approval rule, no time limit and no logging requirement.
  - Gate 1 asks for "OEM-tunnels dicht waar de jump-host getest is". That criterion is met automatically if nothing is tested.
- **Who signs a risk acceptance, and can it be renewed? (§3, App. F)** The six-month acceptance does not say who signs it (the plant manager? the CISO?), whether it can be renewed, or that an acceptance above appetite goes to the board. Round 2 agreed that a security dispute escalates through the Steering Group to the board.
- **Third-party risk is reduced to platform lock-in (App. F #10, "laag / middel").** The case asks for third-party and supplier-dependency risk. The real exposure is OEMs, the implementation partner, the SOC provider and the AI partner, all with access to or influence over OT. Supplier compromise needs its own row, covering NIS2 Art. 21(2)(d) supply-chain security, security clauses and a right to audit, IEC 62443-2-4 for service providers, and software provenance for patches and models.
- **The IT→OT chain has one gap: who holds the signing key (§4, fig. 3 "MLOps: modellen ondertekend").** If the cloud MLOps pipeline signs and the cloud is compromised, the attacker can sign too. The edge should also require an OT-side approval (a second signature from OT change control or the IDMZ staging step). Vendor patches should be checked against the vendor hash and malware-scanned in the IDMZ before staging.
- **COBIT in plain language is a clear improvement, but ownership is still only implied (App. D).** Each objective now has one Buderus sentence, and DSS02, DSS04, BAI07 and EDM01 are added with correct ISACA names. The §4 title still promises "voor elk risico een COBIT-eigenaar", but no table names an owning role per objective or one metric. Several metrics already exist in App. E (RTO test ≥ 95%, accuracy ≥ 70%) and could simply be cross-referenced.
- **Privacy and the works council are still missing.** Live OEE per line and "AI-camera bij het station" (§6) can monitor workers. In the Netherlands that needs works council (OR) consent under WOR art. 27 lid 1 sub l. The paper names a "privacytoets" but never the works council.
- **The €7.6m baseline does not add up visibly (§2).** The five dedicated baseline lines in App. G total €3.9m for 2027. The rest must be the IDMZ share of the €4.8m "IDMZ … edge en veilige remote access" line, but the paper does not show it. Give the split so the CFO can trace it.

#### Board deck
- **Slide 1 / 10, decision 4:** "De Raad stelt de OT-risicobereidheid vast en draagt de NIS2-verantwoordelijkheid" is what I asked for. Consider adding "en accepteert het restrisico per fabriek tot de basis staat", because the exposure table effectively asks the board to accept "middel / hoog" for seven plants and the XP lines.
- **Slide 5:** the escalation table now has "OT-incident: fabriek isoleert; CISO leidt; NIS2-melding 24 u / 72 u". It is compact and good, but "fabriek isoleert" has the same gap as the paper: who, and with what pre-authorisation.
- **Slide 6:** the strongest security slide. The risk, measure and COBIT rows are readable, and the exposure table works visually. Two problems:
  - It drops the paper's condition ("mits de OT-DMZ's … eind 2027 live zijn en alle XP-cellen geïsoleerd zijn"). "Na 2027 draagt geen fabriek nog hoog/hoog" reads as a promise, not a conditional.
  - Because the "eind 2028" column is gone, the XP lines appear to drop from "middel" straight to "laag" in 2029 on a step (the gateway) that does not lower their likelihood.
  - The slide has no RTO figure, although one number ("bottlenecklijn terug binnen 8 uur") would land with the CFO.
- **Slide 7:** the architecture is unchanged and still strong. "De cloud duwt niets" and "tunnels gaan pas dicht als de jump-host met die leverancier getest is" are clear.
- **Slide 9:** "Legacy-lijnen migreren" and "geïsoleerd sinds 2027, nu migreren" repeat the migration overstatement.
- **Slide 10:** "Februari: jump-host getest, dan tunnels dicht" invites the jury question about the seven plants without an IDMZ (see finding C-N4).

### 3. Judgement per round-1 finding

| ID | Round-1 finding / improvement | Status | Evidence |
|---|---|---|---|
| C1 | No OT incident response or recovery (offline backups, RTO/RPO, tabletop, DSS02/DSS04) | **Partly** | Offline backups, RTO 8/24/48 h, ransomware tabletop in Q3 2027, DSS02/DSS04 and €1.5m are all added (§4, App. G). There is no RPO, no named isolation authority, no 24/7 SOC definition, and recovery is gated for batch 1 only. |
| C2 | Re-sequence: XP isolation and OT monitoring in 2027 for all plants, interim remote-access controls | **Closed** | §2, fig. 4 and App. G put monitoring, XP cells and an IDMZ in all 10 plants in 2027. Gate 1 requires "IDMZ live in alle 10 fabrieken" and the XP lines isolated or covered by a signed acceptance. |
| C3 | Add NIS2 to the risk table and decision 4; board adopts OT risk appetite | **Partly → mostly** | Risk #8, decision 4 ("draagt de NIS2-verantwoordelijkheid") and the January risk appetite are in. Still missing: the duties already apply since 15 Aug 2026 (registration, no transition period), Annex I is not considered, and no articles are cited. |
| C4 | Label XP, flat networks, OEM tunnels and skills gap as assumptions | **Closed** | They are labelled "groep" on p.1, slide 2 and App. H. The skills gap is correctly relabelled "casus". |
| C5 | Operational COBIT: owner, practice, metric per objective; fix BAI10/APO05; add APO09/BAI07/DSS02 | **Partly** | App. D now explains each objective in plain language, and BAI07, DSS02, DSS04 and EDM01 are added. There is still no owner role or metric per objective, and APO09 is still missing. |
| C6 | Two-way teeth: time-limited risk acceptance, escalation to the board, SL-T per zone, pen test at the gate | **Partly** | The six-month signed acceptance (§3) and SL-T plus a pen test at gate 2 (App. E) are in. The signatory, renewal rule and board escalation for acceptances above appetite are not stated, and SL-T is not defined per zone. |
| C7 | Secure downward flows: signing, staged rollout, rollback, sensor plausibility | **Mostly closed** | The IT→OT chain is in (§4, fig. 3, slide 7). Key custody and dual signing, vendor-hash checks and an explicit canary order (line → plant → batch) are missing. |
| C8 | OEM tunnel closure after the jump host and contracts; redundant jump host | **Partly** | "Redundante jump-host … eerst met elke leverancier getest, dan pas tunnels dicht" is in. Still open: the jump host depends on an IDMZ that seven plants lack until H2, the contract dates, the break-glass rules, and the gate-1 criterion that can be met by testing nothing. |
| C9 | Works council (OR) consent and a limit on worker monitoring | **Open** | No mention of the ondernemingsraad. The privacy row covers only cloud exchange, minimisation and RBAC. |
| (R1) | Thin budget; OT monitoring and SOC not funded | **Partly** | Monitoring €1.5m and IDMZ bottom-up €8.7m are funded. The SOC and IR retainer run costs are not visible, and the €7.6m baseline is not itemised. |
| (R1) | Write-back inconsistencies (energy switching, quality reject) | **Closed** | §5 AI table: energy only for non-production loads, quality reject via PLC "op zijn vroegst in 2029 … bij G2", category-B rules. |

### 4. New findings

- **C-N1 · high · §4 exposure table, App. F, App. G "Legacy-migratie", fig. 4, slides 6 and 9.** The XP likelihood drops to "laag" in 2029 on the basis of read-only gateways at €0.15m per line. A gateway neither replaces nor patches XP, and it adds a conduit. Either keep "middel / hoog" for the XP lines after 2029 and say so as residual risk, or plan and fund real replacement of the XP HMIs and stations. Rename "migreren" to "alleen-lezend ontsluiten" if replacement is not funded.
- **C-N2 · high · §4 NIS2 paragraph, fig. 4 (NIS2 measures in 2028), §8.** The paper treats NIS2 as something to reach by 2027–2028. Under the Cyberbeveiligingswet the duties (care, reporting, registration) have applied since 15 August 2026 with no transition period. The board should hear: "if in scope, we are not yet compliant; we register now as a precaution, and this roadmap is our NIS2 improvement plan, adopted by the board". Also add one sentence on Annex I, because the case says "energiesector".
- **C-N3 · high · §4 "Incidentrespons", §3 roles, slide 5.** The isolation authority is undefined. The paper needs pre-authorised isolation steps:
  1. The SOC or OT on-call engineer may cut the IDMZ conduit immediately.
  2. The plant manager decides on isolating a cell or stopping a line.
  3. The CISO may order IT/OT disconnection of a plant against local wishes when a multi-plant spread is suspected.

  It should also name one incident commander per incident. Without this, the local veto and the "CISO leidt" line collide in the first hour.
- **C-N4 · high · §8 February, §4 remote-access row "H1 2027", fig. 3 (jump host in IDMZ), §5 runway (IDMZ for 7 plants in H2).** The order "jump host tested, then tunnels closed" cannot be carried out in February for the seven plants without an IDMZ. State the interim design (for example a central jump host with a temporary firewalled conduit per plant, or tunnels staying open under the six-month acceptance with session recording and on-demand activation). Give the OEM contract dates and the break-glass rules: who approves, maximum duration, recording, and a review within 24 h.
- **C-N5 · should fix · §2 vs App. E gate 1.** "Getest herstel" in all ten plants in 2027 does not match the gate-1 test on batch-1 lines only. Add a criterion: offline backups for 100% of PLC/SCADA in all ten plants and restore-tested bottleneck lines in every plant before gate 1. Schedule the backups in Q1 2027, ahead of the baseline changes.
- **C-N6 · should fix · §4 "Incidentrespons", App. H.** There is no RPO. Add one per line class (for example "laatste goedgekeurde configuratie; historian ≤ 24 h"), a backup frequency, and an integrity check of backups (hash, stored offline and offsite).
- **C-N7 · should fix · fig. 3 "SOC", App. A "incidentrespons-retainer", App. G.** The SOC and IR retainer have no definition or run cost. State whether the SOC is in-house or managed, 24/7 and OT-capable, and put the annual cost in the run costs. Without a 24/7 function the 24 h early warning is not credible.
- **C-N8 · should fix · App. F #10, §4 "Leveranciersafhankelijkheid" row.** Third-party risk covers only platform lock-in. Add a supplier-compromise row (OEM, integrator, SOC, AI partner): security clauses, right to audit, IEC 62443-2-4, NIS2 Art. 21(2)(d), and provenance of patches and models.
- **C-N9 · should fix · §4 "Van IT naar OT", fig. 3 MLOps.** Signing-key custody is not addressed. Require a second, OT-side approval signature that the edge verifies, keys in an HSM outside the platform tenant, and a vendor-hash check plus malware scan in the IDMZ staging step.
- **C-N10 · should fix · §3 last sentence, App. F footnote.** The risk acceptance has no named signatory (plant manager plus CISO), no rule against silent renewal (one renewal at most, and only by the Steering Group), and no board escalation when the risk is above appetite.
- **C-N11 · should fix · §4 exposure table, column "eind Q3 2027".** The next seven plants and the XP lines drop to "middel" by Q3, before their IDMZ (H2) and, for the XP lines, possibly before isolation (the plan is only due in March, and the plants with XP lines are "nog niet bekend"). Give one line per drop explaining which control drives it, or keep "hoog" until the control is live.
- **C-N12 · should fix · slide 6.** The paper's condition ("mits … eind 2027 live … en alle XP-cellen geïsoleerd") is missing. Add "mits IDMZ en XP-cellen eind 2027 live".
- **C-N13 · cosmetic · §2 "€ 7,6 mln van tranche 1".** The App. G baseline lines visibly add up to €3.9m. Show the IDMZ share that makes up the rest.
- **C-N14 · cosmetic · §4 NIS2.** Cite Art. 20 (board), 21 (measures; the paper names four of the ten) and 23 (reporting) by number, and name the recipients of reports (CSIRT/NCSC and the sector supervisor).
- **C-N15 · cosmetic · §4 incident response, slide 9 notes.** The tabletop "in het derde kwartaal van 2027, vóór poort 1" is in the same quarter as batch 1 going live. Run it before go-live (Q2).

### 5. Five hardest questions for the CIO

1. "Your 2029 'migration' of the XP lines is a read-only gateway at €150k per line. XP is still there and now has a new connection. Why does your table show that risk as 'laag'?"
2. "Saturday, 02:00. The SOC sees lateral movement towards the OT network of plant 6, one of the seven without an IDMZ until late 2027. Who may pull the plug without calling the plant manager? And if the plant manager refuses because of a delivery deadline, who wins?"
3. "The Cyberbeveiligingswet has applied since 15 August with no transition period. Are we registered? If we are in scope, we are out of compliance today. Why does the board hear about a legal check in Q1 instead of a precautionary registration now? And have you checked Annex I, since the case calls us an energy company?"
4. "In February you test the jump host 'with every vendor' and then close the tunnels. The jump host lives in an IDMZ that seven plants do not have until H2. Where does it connect for them, how many OEMs are we talking about, and what is the break-glass procedure when a press line stops on Sunday and the OEM cannot get in?"
5. "Your MLOps pipeline signs the models. If an attacker gets into the cloud tenant, he signs his own. What does the edge check that the cloud cannot forge? And what is your RPO when you restore a PLC after ransomware: which configuration version do you trust?"

### 6. Ranked improvements (doable before 16 December)

1. **Fix the XP exposure claim (C-N1).** Keep the XP lines at "middel / hoog" after 2029 and name them as residual risk the board accepts, or add a funded replacement line. Rename "migreren" to "alleen-lezend ontsluiten" in fig. 4 and on slides 6 and 9. Effect high / effort low.
2. **Make the isolation authority explicit (C-N3, C-N6, C-N7).** Add three lines to §4 incident response: pre-authorised conduit cut (SOC or OT on-call), plant manager for cell or line, CISO for plant-wide disconnection, and one incident commander. Add RPO and backup frequency per line class, and say whether the SOC is in-house or managed, 24/7 and OT-capable, with its run cost. Mirror the authority on the slide 5 escalation row. Effect high / effort low.
3. **State NIS2 as a present duty (C-N2, C-N14).** Add "Indien in scope gelden de plichten sinds 15 augustus 2026; wij registreren uit voorzorg in januari en deze roadmap is het NIS2-verbeterplan van de Raad". Add one sentence on Annex I (energy) and cite Art. 20, 21 and 23. Effect high / effort low.
4. **Pull recovery forward to all ten plants (C-N5).** Q1 2027: offline backups of all PLC/SCADA in all plants. Gate 1: restore-tested bottleneck lines in every plant, not only batch 1. Move the tabletop before batch-1 go-live. Effect high / effort low (mostly re-phasing within the €1.5m).
5. **Close the remote-access gap (C-N4).** Describe the interim design for the seven plants without an IDMZ until H2. Spread the vendor tests over H1 with a vendor count. Date the OEM contract changes. Define break-glass (approver, time limit, recording, review). Change the gate-1 criterion to "alle OEM-tunnels van batch 1 dicht; overige tunnels alleen met getekende risicoacceptatie en sessie-opname". Effect med-high / effort low.
6. **Strengthen third party and the IT→OT chain (C-N8, C-N9, C-N10).** Add a supplier-compromise row to App. F, a second OT-side signature verified by the edge, and the signatory and renewal rule for risk acceptances, with board escalation above appetite. Effect med / effort low.
7. **Finish the round-1 leftovers (C5, C9, C-N12, C-N13).** Add one owner role and one metric per COBIT objective in App. D (reuse App. E numbers), works council consent before the AI cameras and line-level OEE go live, the "mits" condition on slide 6, and the €7.6m split. Effect med / effort low.

### Discussion

#### 1. Where I agree
- **Legacy "migreren" (B-N7 = my C-N1).** B reached the same finding independently: a read-only gateway leaves the XP hosts in place, so the exposure table cannot drop them to "laag". Either the cost line is wrong or the risk rating is. That two of us found it separately makes it the most robust technical finding of this round.
- **Category B has no write conduit (B-N2).** I missed this, and it is a security finding as much as an architecture one. A PLC reject gate or load switching needs a new conduit from L3 to L1. That contradicts "alleen-lezend via de edge" (§4) and "data gaat omhoog" (fig. 3). It needs its own zone and SL-T, a PLC-side interlock (the AI writes a request tag and the PLC decides), a watchdog and a fail-safe default. It also needs a named functional-safety approver whose approval is binding. Without this, decision 4's "aparte safety-, change- en securitygoedkeuring" has nothing technical to approve.
- **Compressors are not non-production loads (B-N3).** Agreed. Shedding compressed air can stop pneumatic stations and safety-relevant actuators.
- **Platform dependency is rated too low (B, risk 10 to "middel / middel").** Agreed. I would merge this with my C-N8: one third-party row covering lock-in and supplier compromise (OEMs, integrator, SOC, AI partner).
- **Re-anchor the headline (A-N1, B-N11).** This is outside my field, but it matters to me. A security baseline argued on top of an inflated 2.9 years is easy to attack. On the prudent 3.9 years it is easy to defend.
- **A-N5: show the no-regret share of the €7.6m.** This helps the security case. If NIS2 applies, most of the baseline (monitoring, IDMZ, IR, backups, remote access, NIS2 process) is required whatever happens to the AI programme. All three of us flag that the €7.6m cannot be traced to App. G. Show it as a subtotal.
- **The capacity question (B question 4).** Agreed. I would add that risk #9 (OT capacity) is rated "hoog / middel", but its impact is really "hoog": if the baseline slips, seven plants stay exposed into 2028.
- **The works council (A).** Two of us raise it. It is one line under privacy.
- **The process/OT-impact slide and the dependency view (A, B).** Both are valid. On B's dependency view I would add the security preconditions per batch: IDMZ live, offline backups done, vendor tunnels closed, restore tested.

#### 2. Where I disagree
- **A-N7, wording of decision 4.** A proposes "De Raad bevestigt na de juridische toets in Q1 de NIS2-toepasselijkheid en draagt dan de verantwoordelijkheid". That makes the paper consistent but legally weaker. The Cyberbeveiligingswet has applied since 15 August 2026 with no transition period. If Buderus is in scope, the board's Art. 20 duties apply today, not after a Q1 memo. Better wording: "De Raad aanvaardt nu de NIS2-bestuursplichten, laat Buderus uit voorzorg registreren en laat in Q1 de categorie (belangrijk of essentieel) juridisch bevestigen." That keeps the *aanname* label on the category, not on the board's duty.
- **A's veto route ("een betwiste stop gaat binnen vier weken naar de COO").** This is fine for a disputed continuity stop. It is wrong for a security dispute: a plant refusing to close an OEM tunnel creates a risk the board owns under NIS2. My position from round 1 (D2) stands: security disputes and risk acceptances above appetite go through the Steering Group to the board.
- **Severity of the legacy finding.** B rates B-N7 "should fix"; I rate it **high**. This is not a costing detail. The board would be asked to oversee (Art. 20) and accept a residual risk that is presented as lower than it is. Board-level risk statements must not overstate how much a measure reduces risk.
- **What only I raised.** Neither A nor B mentions the isolation authority, the RPO, the 24/7 SOC, the registration duty or Annex I. I keep these. For a jury with an OT security member, "who pulls the plug at 03:00" is the first question after "are you in scope". It costs three lines to answer.
- **A's reading that incident response and NIS2 are "closed".** I would call them partly closed. The block exists and is proportionate, but recovery is tested on batch-1 lines only, while §2 promises tested recovery in all ten plants (C-N5).

#### 3. Effect on my verdict and score
**Unchanged: ready after fixes, 7.5/10.** B-N2 is a real gap, but category B is gated and no earlier than 2029, so it does not undermine the 2027–2028 security case. A's CFO findings do not change the security assessment, although they would hurt the presentation if left unfixed. All three reviewers now score 7.5, and I think that is right. If the authors fix only the wording (labels, residue, the payback headline) and leave the risk statements unchanged, I would drop to 7.

#### 4. Top 3 improvements across all three reviews
1. **Make every risk and benefit statement honest (C-N1/B-N7, B-N2, B-N3, A-N1).** Keep the XP lines at "middel / hoog" after 2029, or fund replacement, and rename "migreren". Design the category-B write conduit (zone and SL-T, PLC interlock, fail-safe, binding safety approver) or state that no write path exists until it is designed. Take compressors out of B. Headline the prudent business case (3.9 years) and show 2.9 years as the upside. Effect high / effort low.
2. **Settle incident command and NIS2 as a present duty (C-N2, C-N3, C-N5, C-N6, C-N7, A-N7).**
   - Pre-authorised isolation steps: SOC or OT on call cuts the conduit; the plant manager isolates a cell or line; the CISO orders plant-wide disconnection. One incident commander per incident.
   - RPO per line class and a 24/7 OT-capable SOC with a run cost.
   - Offline backups in all ten plants in Q1 2027.
   - Decision 4: "De Raad aanvaardt nu de NIS2-bestuursplichten, laat Buderus uit voorzorg registreren en laat in Q1 de categorie juridisch bevestigen."

   Effect high / effort low.
3. **Make the order of work visible and traceable (B #4, A-N5, C-N4, C-N13).** Replace the duplicated decision text on slide 10 with a per-batch dependency view: IDMZ, backups and restore test, tunnels closed, Maximo, MES template. Give the interim remote-access design for the seven plants without an IDMZ until H2 2027. Show the €7.6m baseline as an App. G subtotal with its no-regret NIS2 share. Effect med-high / effort low.

A close fourth: a process/OT-impact slide (A), made by moving Gartner off slide 4, with the works council line added under privacy.

### Joint statement

I sign with these edits:

1. **Point 4.** Replace "and align the NIS2 wording of decision 4 with that." with "and word decision 4 as: 'De Raad aanvaardt nu de NIS2-bestuursplichten, laat Buderus uit voorzorg registreren en laat in Q1 de categorie (belangrijk of essentieel) juridisch bevestigen.'"
2. **Point 5.** Replace "and a plant veto bounded in the decision text itself." with "and a plant veto bounded in the decision text itself: continuity disputes may go to the COO, but security disputes and risk acceptances above appetite escalate via the Steering Group to the board."

**Final score: 7.5/10, ready after fixes.**

