# 01b · pov-check on the exports

This is the repository's `pov-check` skill, run on `exports/buderus-point-of-view.html` and `exports/buderus-board-deck.html` on 3 December 2026. It uses the CASE.md numbering R1–R10. The prompt's R1–R15 mapping is in `03-case-objectives.md`.

| Req. | Status | Where (PoV / deck) | What is missing |
|---|---|---|---|
| R1 Business case on pilot results | partly | §2, App. G / slide 3 | The case has no pilot figures, so the benefits are assumptions and benchmarks. They are labelled that way, but nothing is "based on pilot results" yet |
| R2 Governance across Operations, Business, Finance, IT, OT | covered | §3, App. E / slide 5 | — |
| R3 Decision-making, mandates, escalation | covered | §3 / slide 5 | Tolerance threshold still a proposal (OI-07) |
| R4 Edge/cloud/hybrid and platform | covered | §5 / slide 7 | Platform product open (OI-08) |
| R5 Roles | covered | §3, §7, App. E / slides 7, 8 | — |
| R6 Talent management and skills | covered | §7 / slide 8 | — |
| R7 Risks with COBIT 2019 | covered | §4, App. D, F / slide 6 | — |
| R8 Canvases, BAM, Gartner top 3 | covered | App. A–C / slide 4 | Gartner list not verified at the source (OI-11) |
| R9 Process/OT impact and change | covered | §6, §7 / slides 8, 10 | — |
| R10 Max. five decisions | covered | Decisions box / slides 1, 10 | — |

**Limits**
- The paper body is 7 pages. The deck has 10 slides, with the decisions on slide 1 and conclusion titles throughout. There are 5 decisions, each a decision rather than a status update.
- Position-paper structure is only **partly** there. The paper has a thesis, counter-arguments (§1) and APA references (App. H). The body is organised by theme (§2–§8), not as three explicit arguments, and it has no separate conclusion section; §8 ends with next steps.

**Figures**
- 23 "aanname" labels and the text "de casus geeft geen pilotcijfers" appear. No number is presented as a pilot result.
- Public sources F1–F3 are in `context/sources.md`, with incomplete APA details (OI-18).

**Consistency**
- The exports deliberately differ from `deliverables/business-case/v2-business-case.md`, the deck in `deliverables/presentation/` and the workpage. V6 and the roadmap supersede them; see OI-19.
- The central message of AGENTS.md §4 is kept word for word in substance.

**Hygiene**
- No template or AI leftovers.
- Company name is Buderus throughout.
- Dutch throughout, with English framework names.

## Fixes (most important first, not applied)
1. Verify the Gartner 2026 list and citation at the source (OI-11).
2. Settle decision 3 at € 48 mln, or cut scope (OI-03).
3. Rework the body into an explicit position-paper shape: name three arguments (for example value, control and capability) and add a short conclusion that repeats the thesis and the ask.
4. Collect a pilot baseline (OEE, downtime, MTTR, false positives) so R1 can rest on pilot data instead of benchmarks.
5. Complete the APA details for F1–F3 and A1–A3 (OI-18).
