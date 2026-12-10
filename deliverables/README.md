# Deliverables

What we hand in on 16 December 2026, with every version we made along the way. **The highest version number is the one we work in together.** Older versions stay unchanged, so everyone can find their earlier work.

## Presentation (max. 10 slides, 15 minutes)

| Version | File | Date | What it is |
|---|---|---|---|
| v1 | [`presentation/v1-werkdeck-google-slides-2026-11-05.pptx`](presentation/v1-werkdeck-google-slides-2026-11-05.pptx) | 5 Nov 2026 | Export of the group's Google Slides working deck. Slides 1–12 are group content (outline, SCR, as-is architecture, issue tree, frameworks); the rest is the layout template. |
| v2 | [`presentation/v2-board-presentation.pptx`](presentation/v2-board-presentation.pptx) | 5 Nov 2026 | 9-slide board deck in the order of v1 slide 2: decisions requested, management summary, business case, governance, future state architecture, IT organisation design, risk and control, programme and roadmap. Speaker notes on every slide. |
| **v3 (latest)** | [`presentation/v3-board-presentation.pptx`](presentation/v3-board-presentation.pptx) | 3 Dec 2026 | v2 aligned with the group's governance proposal (`materials/group-drafts/governance-voorstel-uitrol.md`). Slide 2: decisions 2 and 4 sharper. Slide 5: the Steering Group advises and the Board funds, Architecture & Security Board added, five escalation lines. Slide 6: MES runs locally or local-redundant, central template not final. Slide 9: who advises and who decides at each gate, monthly Steering Group. Chair shown as *proposed*. All changes listed in [`wijzigingen-v3-governance.md`](presentation/wijzigingen-v3-governance.md). |

**Case export, round 4 (10 Dec 2026, latest), not yet a numbered version:** [`../exports/buderus-board-deck.pdf`](../exports/buderus-board-deck.pdf) (+ image `.pptx`, `.html`, and [`buderus-board-deck-google.pptx`](../exports/buderus-board-deck-google.pptx) as editable slides). **English**, no speaker notes. Title slide, 10 slides and appendices A1–A6. New: slide 1 is a situation–complication–recommendation intro (CEO's question, the pilot, why it does not scale by itself, our answer); slide 2 is a fuller management summary (numbers, answer in four points, the five decisions, next steps); slide 10 holds the decisions in full and the first 100 days (the old decisions-first slide is merged into 2 and 10). Business case slide shows how the €57.8m is built; decision 3 says that today only tranche 1 (€21.1m) is released. Appendix A1 lists 16 sources without the check column; new A6 glossary. One term, OT-DMZ, instead of IDMZ. Cold-reader review and fixes: [`../exports/review/06-reader-review.md`](../exports/review/06-reader-review.md). Round 3 (Dutch) is kept in [`../exports/round-3/`](../exports/round-3/). Google Slides copy: [Buderus board deck – round 4 (English, V7)](https://docs.google.com/presentation/d/1q7bGuhOoouPjOs1UioGr6FtKEni1bcJnTr4bsBDEcIA/edit) (the round-2 and round-3 decks are untouched).

**Case export, round 3 (10 Dec 2026), Dutch:** [`../exports/round-3/buderus-board-deck.pdf`](../exports/round-3/buderus-board-deck.pdf) (+ `.pptx` with notes, `.html`, and [`buderus-board-deck-google.pptx`](../exports/round-3/buderus-board-deck-google.pptx) as editable slides). Title slide (Casus 3, Groep 3), 10 Dutch slides and appendices A1–A5 (sources with a second check, assumptions, gate criteria, risk matrix with COBIT, AI autonomy). Changes: action titles and subtitles on every slide ([`../exports/review/05-title-review.md`](../exports/review/05-title-review.md)), slide 7 now shows the architecture as-is → target 2029, slide 9 the group's new program structure with a quarterly rollout plan, risk impact "middel" by end 2029. pov-check: [`../exports/review/05b-pov-check.md`](../exports/review/05b-pov-check.md). Round 2 is kept in [`../exports/round-2/`](../exports/round-2/). Google Slides copy: [Buderus board deck – ronde 3 (V7)](https://docs.google.com/presentation/d/1O5aCGZmTsrl5wI5PkxD51ZCgEaj3fIURN00ore0GTyQ/edit) (the round-2 deck is untouched).

**Case export, round 2 (4 Dec 2026):** [`../exports/buderus-board-deck.pdf`](../exports/buderus-board-deck.pdf) (+ `.pptx` with notes, `.html`) and the [Google Slides version](https://docs.google.com/presentation/d/1ELkJnfYGDn6qLnNpVu7T9BAixzTg7MA18fGX6_AVaf8/edit). 10 Dutch slides on business case v7. Round 1 is kept in [`../exports/round-1/`](../exports/round-1/). Change log: [`../exports/review/01-sync-review.md`](../exports/review/01-sync-review.md).

**Case export, round 1 (3 Dec 2026):** [`../exports/buderus-board-deck.pdf`](../exports/buderus-board-deck.pdf) (+ `.pptx` with Dutch speaker notes). A Dutch 10-slide deck built from the leading roadmap and business case v6. Its governance matches v3 (Steering Group advises, Board funds, Architecture & Security Board, five escalation lines, chair proposed). It differs from v3 on the business case (€ 48 m, payback 3,4 years, versus € 24 m, ≈ 4,5 years) and on the roadmap (three batches with two gates, versus four phases). The group chooses which line becomes v4. See [`../exports/review/01-sync-review.md`](../exports/review/01-sync-review.md).

v2 is generated by [`presentation/build-v2.ps1`](presentation/build-v2.ps1) (Windows with PowerPoint). v3 is generated from v2 by [`presentation/build-v3.py`](presentation/build-v3.py) (`python3 build-v3.py`, needs python-pptx). You can also edit the .pptx directly; if you do, the script no longer matches, so stop using it or update it.

### Architecture deck (supporting deck for decision 1)

| Version | File | Date | What it is |
|---|---|---|---|
| **v1 (latest)** | [`presentation/v1-architectuur-deck.pdf`](presentation/v1-architectuur-deck.pdf) (+ [`.pptx`](presentation/v1-architectuur-deck.pptx), [`.html`](presentation/v1-architectuur-deck.html)) | 1 Dec 2026 | 14 slides (NL) in the DESIGN.md style: as-is architecture of central Group IT and the plants (from working deck v1 slide 3), calibration against the case and business case v5, twelve capabilities derived from the four v5 use cases, capability gap, target architecture 2029, edge/cloud/hybrid choice (R4), standards vs local choice, architecture runway per wave, risks with COBIT (R7), decision and open points. Every element labelled case, werkdeck, BC v5, bron or aanname. The .pptx holds one image per slide plus speaker notes, for import into Google Slides. Generated by [`presentation/build-architectuur-v1.py`](presentation/build-architectuur-v1.py). |

More than 10 slides: use it as backup or pick slides 3, 7, 9 and 12 for the board deck.

### Risk slide (Eric's part, agreed in the group meeting of 23 Nov 2026)

| Version | File | Date | What it is |
|---|---|---|---|
| **v2 (latest)** | [`presentation/v2-risico-slide.pptx`](presentation/v2-risico-slide.pptx) (+ [`.png`](presentation/v2-risico-slide.png)) | 1 Dec 2026 | Same content as v1, but the numbers now follow the priority (1 = most urgent), so matrix and table read in the same order. Generated by [`presentation/build-risico-slide-v2.ps1`](presentation/build-risico-slide-v2.ps1). |
| v1 | [`presentation/v1-risico-slide.pptx`](presentation/v1-risico-slide.pptx) (+ [`.png`](presentation/v1-risico-slide.png)) | 1 Dec 2026 | One slide (NL) for the board deck: risk matrix (likelihood × impact, group assessment) with seven risks of AI/IoT on existing plants, and per risk the mitigation, where it is anchored (programme: waves, gates G0–G3, SAFe ART; or architecture: OT-DMZ, local control, edge, open standards) and the COBIT 2019 objectives. Consistent with business case v5, the governance proposal and the group's risk analysis. Speaker notes included. Generated by [`presentation/build-risico-slide-v1.ps1`](presentation/build-risico-slide-v1.ps1). |

The live working deck stays in [Google Slides](https://docs.google.com/presentation/d/1kC8puREHKKjRJ-3MsSN5h03dvNwbiGbqCRT9cOtdZKU/edit).

## Business case

| Version | File | Date | What it is |
|---|---|---|---|
| v1 | [`business-case/v1-concept-groep.docx`](business-case/v1-concept-groep.docx) | Oct 2026 | The group's concept: scale model (10 plants, 120 lines, €2 bn), revenue scenarios of 15–25% extra output (€300–500 m), architecture, governance and COBIT risks. |
| v2 | [`business-case/v2-business-case.md`](business-case/v2-business-case.md) + [`v2-business-case-model.xlsx`](business-case/v2-business-case-model.xlsx) | 5 Nov 2026 | Keeps the v1 scale model; values avoided downtime, maintenance and quality with public benchmarks; adds investment (≈ €24 m), run costs, payback (≈ 4.5 years base) and NPV. The Excel model has live formulas: change the yellow cells. |
| v3 | [`business-case/v3-business-case.md`](business-case/v3-business-case.md) + [`v3-business-case-model.xlsx`](business-case/v3-business-case-model.xlsx) | 12 Nov 2026 | Group concept calibrated to peers (Ariston, BDR Thermea, Bosch HC) and industry benchmarks. Four AI & IoT levers, options A/B/C, 3-year P&L, TCO, NPV (3/5/7 yrs), four sensitivities and stress tests. IBM Carbon light style. |
| v4 | [`business-case/v4-business-case-board.pdf`](business-case/v4-business-case-board.pdf) | 12 Nov 2026 | Board-versie, 4 pagina's (NL): aannames, business case uitgelegd, kosten en baten 2027–2029 met simpele P&L, referenties. € 37 m investering, ≈ € 38 m baten per jaar, terugverdientijd ≈ 2,5 jaar. Gebouwd met [`build-board-pdf-v4.py`](business-case/build-board-pdf-v4.py). |
| v5 | [`business-case/v5-business-case-board.pdf`](business-case/v5-business-case-board.pdf) | 12 Nov 2026 | Het stuk dat naar de Raad van Bestuur gaat: titelpagina, management summary met vijf besluiten, aannames, programma, kosten en baten 2027–2029, referenties. Gebouwd met [`build-board-pdf-v5.py`](business-case/build-board-pdf-v5.py). |
| v6 | [`business-case/v6-business-case-board.pdf`](business-case/v6-business-case-board.pdf) | 3 Dec 2026 | v5 gelijkgetrokken met de leidende roadmap: drie batches, twee poorten, toepassingen na elkaar, baten pas na livegang, plus € 11 m kosten die v5 miste. € 48 m in tranches 15/23/10, € 37,9 m baten per jaar vanaf 2030, terugverdientijd 3,4 jaar, NCW5 € 29,8 m, gevoeligheden, neerwaarts scenario. Model [`model_v6.py`](business-case/model_v6.py), gebouwd met [`build-board-pdf-v6.py`](business-case/build-board-pdf-v6.py). Brug v5→v6: [`../sync/04-buca-v5-v6-bridge.md`](../sync/04-buca-v5-v6-bridge.md). |
| **v7 (latest)** | [`business-case/v7-business-case-board.pdf`](business-case/v7-business-case-board.pdf) | 4 Dec 2026 | Ronde 2: eerst een jaar securitybasis in alle tien fabrieken (2027), dan twee batches achter poorten met drempels. € 55,3 m in tranches 21,1/24,4/9,8; baten € 57,8 m per jaar vanaf 2030; terugverdientijd 2,9 jaar; NCW5 € 66,6 m. Baten-aannames verhoogd op verzoek van de groep (OEE 65→70%, 60% verkoopbaar); de eerdere aannames staan als gevoeligheid "voorzichtig" (3,9 jaar, NCW5 € 14,7 m). Sales is eigenaar van het extra volume; scenario's 0% en 25% verkoopbaar. Model [`model_v7.py`](business-case/model_v7.py), gebouwd met [`build-board-pdf-v7.py`](business-case/build-board-pdf-v7.py). Brug v6→v7: [`../sync/04b-buca-v6-v7-bridge.md`](../sync/04b-buca-v6-v7-bridge.md). Dit is de geldende business case. |

Intern, voor de groep: [`business-case/v5-vergelijking-met-concept.pdf`](business-case/v5-vergelijking-met-concept.pdf), één pagina met wat v5 overneemt van het concept-docx, waar het afwijkt en wat de groep nog moet beslissen.

The v2 Excel model is generated by [`business-case/build-model.ps1`](business-case/build-model.ps1); v3 by [`business-case/build-model-v3.py`](business-case/build-model-v3.py) (`python3 build-model-v3.py`).

## Paper (6–8 pages)

| Version | File | What it is |
|---|---|---|
| – | [`paper/README.md`](paper/README.md) | Outline and agreements for writing. |
| draft round 1 (3 Dec 2026) | [`../exports/round-1/buderus-point-of-view.pdf`](../exports/round-1/buderus-point-of-view.pdf) | 7-page body plus appendix A–H, on business case v6. Review: [`../exports/round-1/review/02-agent-review.md`](../exports/round-1/review/02-agent-review.md). |
| **draft round 4 (10 Dec 2026, latest)** | [`../exports/buderus-point-of-view.pdf`](../exports/buderus-point-of-view.pdf) + [Google Doc](https://docs.google.com/document/d/1ELp-p2ZIhNZlIM3Zasx40tChnjwymEf619r5PecQkw4/edit) | English. Opens with situation, complication and recommendation (the pilot, why it does not scale by itself, the answer); label key before the first label; today only tranche 1 is released; new appendix J glossary; OT-DMZ as the one term. Body 7 pages. |
| draft round 3 (10 Dec 2026), Dutch | [`../exports/round-3/buderus-point-of-view.pdf`](../exports/round-3/buderus-point-of-view.pdf) + [Google Doc](https://docs.google.com/document/d/1kXAaEZhORt39wV02buozZ4zfp4AT2Min8BUN_VJE2TQ/edit) | Title page added; program structure (Fig. 4) as redesigned by the group, with a quarterly rollout plan; exposure table: impact drops to middel by end 2029 (Albert's comment); sources rechecked (NIS2 directive as primary source). Body 7 pages. |
| draft round 2 (4 Dec 2026) | [`../exports/round-2/buderus-point-of-view.pdf`](../exports/round-2/buderus-point-of-view.pdf) + [Google Doc](https://docs.google.com/document/d/10PIyCDszRKCgQ63gku3zE4HdShX8eRx1G-PUJWRbEgU/edit) | 8-page body plus appendix A–I (gates, risk and exposure, assumption register), on business case v7. Review: [`../exports/review/02-agent-review.md`](../exports/review/02-agent-review.md). |

## Related

- [`../tools/pov-workpage/index.html`](../tools/pov-workpage/index.html): the workpage that walks through every part of the PoV (Dutch).
- [`../context/open-points.md`](../context/open-points.md): what the group still has to decide.
