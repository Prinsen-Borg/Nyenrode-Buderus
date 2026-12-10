# Round 4: English, SCR intro and a cold-reader test (10 December 2026)

## What the user asked

- All output in proper English (the group now presents in English; AGENTS.md allows this when the group chooses it).
- A fuller management summary, and a situation–complication–recommendation (SCR) intro, because the audience does not know the current state.
- No speaker notes.
- A reader who does not know the case must understand it: the pilot, why act, the recommendation, the board asks and the next steps.
- Appendix A1 (sources) without the check column.

## What changed

| Where | Change |
|---|---|
| Deck slide 1 | New SCR slide: the CEO's question (with one line on IT vs OT), situation (company, demand, the pilot, approved budget), complication (pilot does not scale by itself, OT constraints, flat networks/OEM tunnels/XP, skills, NIS2, CFO), recommendation. Subtitle is the label key. |
| Deck slide 2 | Fuller management summary: four numbers, the answer in four points (why, what, how, why not the alternatives), the five decisions in short, next steps. |
| Deck slide 10 | Decisions in full plus the first 100 days. The old slide 1 "decisions requested" is merged into slides 2 and 10, so the decisions no longer appear twice in full. |
| Deck slide 3 | Flag explains how the €57.8m is built (OEE +5 points → 7.7% capacity, 60% sellable at 47% margin = €43.4m, plus maintenance, scrap, energy); €23.2m labelled as net cash out if we stop at gate 1. |
| Deck slide 4 | Line that splits predictive maintenance into lower maintenance cost and margin on extra output. |
| Deck slides 5, 6, 9, 10 | CISO and A&SB spelled out; NIS2 reporting 24 h / 72 h / 1 month everywhere; SAFe named as management's choice; supplier tunnels close one by one after a test, all by end Q3. |
| Decision 3 | Says the €55.3m comes from the budget the Supervisory Board approved and that today only tranche 1 (€21.1m) is released (`sync/besluiten.json`, `text_en`). |
| Appendices | A1: 16 sources (Ariston and BDR Thermea added), columns #, source, used for, where; no check column (the check stays recorded in `context/sources.md`). A2: author-year citations instead of V-numbers. New A6 glossary (28 terms); the paper has the same glossary as appendix J. |
| Terms | One term, OT-DMZ, instead of IDMZ. The per-line "G2" is now "at go-live per line", so it cannot be confused with gate 2. |
| Paper | Fully English. Opens with Situation, Complication, Recommendation; the label key comes before the first label; the pilot is described (and why the case's lack of figures makes it proof of technology, not of value); COO explained; €7.6m baseline traced to appendix G. Body 7 pages. |
| Notes | No speaker notes in either pptx. |

## Cold reader, first pass (deck and paper only, no case knowledge)

- Clear: company and situation, recommendation, next steps.
- Partly: the pilot (no detail), why now, what is released today.
- Unexplained terms: IT/OT, labels, NIS2, OEE, OT-DMZ vs IDMZ, MES, NPV, tranche, gate, A&SB, CISO, COBIT codes, ISA-95, MQTT, MLOps, SAFe, PI, G2.
- Inconsistencies: source numbering (A1 vs V-numbers), February vs end-Q3 tunnel closure, 24/72 h vs 1 month.
- All points above are addressed in the changes table.

## Cold reader, second pass

- Clear now: the pilot and why it does not scale by itself, the recommendation, the money released today (€21.1m, then €24.4m and €9.8m after the gates), next steps and dates. The A6 glossary covered most terms.
- Still partly clear: what Buderus makes and where it is based; why act now (the cost of a one-year delay sits only in the sensitivity table).
- Fixed after the second pass: running costs named on slide 3; NIS2 "in Dutch law"; slide 6 says "key risk areas (from the case, plus NIS2)"; "AI autonomy table (A5)"; Siemens and Microsoft added to the APA list; gate 1 Maximo criterion allows the pilot plant's own maintenance system; OEM / WACC / V7 in the glossary.

## Open points for the group

1. The size of the budget the Supervisory Board approved is not in the case. Do we name an amount (assumption) next to the €55.3m?
2. Who pays the running costs (€5.1m in 2027 to €9.4m a year)? Now only shown in the business case.
3. The €7.6m security baseline cannot be rebuilt from the 2027 security lines in appendix G (they add up to about €8.3–8.7m). Finance or the model owner should reconcile it in `sync/model-v7.json`.
4. Gate 1 requires OEM tunnels closed "where tested", while the first-100-days plan says all tunnels close by end Q3 2027. Pick one.
5. What Buderus makes and where it is based (the case only says "energy sector"); we assume Dutch NIS2 law applies.
