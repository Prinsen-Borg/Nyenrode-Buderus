# 05b · pov-check on the round-3 exports (10 December 2026)

The repository's `pov-check` skill, run on `exports/buderus-point-of-view.pdf` (cover + 7-page body + appendix A–I) and `exports/buderus-board-deck.pdf` (title slide, slides 1–10, appendices A1–A5). Only what changed since `01b-pov-check.md` is new.

| Req. | Status | Where (PoV / deck) | What is missing |
|---|---|---|---|
| R1 Business case on pilot results | partly | §2, App. G, H / slides 3–4, A2 | Still no pilot figures in the case; all benefits are labelled assumptions (A2 lists all twelve). Unchanged by design. |
| R2 Governance across Operations, Business, Finance, IT, OT | covered | §3, App. E / slide 5, A3 | — |
| R3 Decision-making, mandates, escalation | covered | §3 / slide 5, A3 | — |
| R4 Edge/cloud/hybrid and platform | covered | §5, Fig. 3 / slide 7 (now as-is → target 2029) | Platform product still open (chosen Q1 2027) |
| R5 Roles | covered | §3, §7 / slides 5, 8 | — |
| R6 Talent management and skills | covered | §7 / slide 8 | Size of the skills gap is measured in 2027, not known now |
| R7 Risks with COBIT 2019 | covered | §4, App. D, F / slide 6, A4 | Exposure table now ends at laag/middel (group comment); impact "middel" depends on segmentation per line, tested recovery and the XP migration actually landing |
| R8 Canvases, BAM, Gartner top 3 | covered | App. A–C / slide 4, A5 | Gartner list now confirmed through search results of the press release |
| R9 Process/OT impact and change | covered | §6, §7 / slides 8–10 | — |
| R10 Max. five decisions | covered | decisions box / slides 1, 10 | — |

**Limits.** Paper body 7 pages (cover and appendices outside the count). Deck: 10 numbered slides plus a title slide and five appendices; if the jury counts the title slide the deck is 11 (see `05-title-review.md`, issue 3). Five decisions, early (slide 1). All titles are action titles.

**Figures.** No number is presented as a pilot result; the deck says twice that the case has none. Every public source in the deck is in `context/sources.md`, including the new N5 (NIS2 directive). Second source check: 8 verified, 6 reworded (deck A1).

**Consistency.** Roadmap in PoV Fig. 4 and deck slide 9 come from the same data (`common.py`) and match `sync/01-roadmap.md` R3 and model V7 (go-live 25 / 37,5 / 37,5%). The exposure table matches `sync/02-governance-risk.md` §2.12. The central message of AGENTS.md §4 is unchanged.

**Hygiene.** No template or AI leftovers; Buderus throughout; Dutch throughout (the group's English roadmap slide was translated).

## Fixes (most important first, not applied)
1. Decide whether the title slide counts toward the 10-slide limit; if so, merge slide 10's 100-day strip into slide 9.
2. Consider moving the as-is → target slide to position 3 (diagnosis before the business case).
3. Give slide 4's Gartner top 3 its own place (appendix or slide 7) so slide 4 carries one message.
4. Confirm with the plant managers that "impact middel by end 2029" is the group's view for the 18 XP lines too (XP stays unpatchable until replaced).
5. Before citing V6 (Manufacturing Digital), confirm the article date.
