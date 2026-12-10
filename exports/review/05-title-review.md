# 05 · Title review of the board deck (round 3, 10 December 2026)

Review of every slide title and subtitle against action-title standards (one complete "so what" sentence, provable by the slide, quantified, max ~20 words, one message) and a ghost-deck test of the storyline. The revised titles and subtitles are built into `exports/buderus-board-deck.*` from `exports/src/build_deck.py`; the body content was only changed where the group asked for it (title slide, as-is architecture, program structure, appendices).

**Audience:** Raad van Bestuur of Buderus (CEO Bert Smit, CFO Hubert Zwiers) and the professional jury, 16 December 2026.  
**Decision asked:** the five board decisions, including € 55,3 mln in three tranches.

## 1. Governing thought and supporting arguments

**Governing thought.** Buderus standardises the digital foundation at group level and scales per plant only after proof: in 2027 a security baseline in all ten plants, then two batches behind gates; € 55,3 mln that pays back in 2,9 years, provided Sales sells the extra volume.

1. The pilot works, but it cannot scale over today's IT/OT boundary (slides 2, 7).
2. A hybrid, federated architecture with an OT-DMZ per plant resolves the core tension: control stays local, data and AI go central (slide 7).
3. Gates, tranches and a plant veto keep safety and continuity in the board's hands (slides 5, 6).
4. The business case pays back in 2,9 years, but rests on sellable volume, so money is released per tranche (slides 3, 4).
5. A security year first, then two batches, carried by a central team and a champion per plant (slides 8, 9, 10).

## 2. Slide by slide

| # | Current title | Revised action title | Subtitle | Why (one line) | Body supports title? |
|---|---|---|---|---|---|
| Title | – (new title slide) | Eén digitaal fundament, lokale regie | Point of View van de CIO: IT/OT-governance die data, AI en IoT structureel in productie en onderhoud brengt, met grip op veiligheid, continuïteit en schaalbaarheid | Case title, group and occasion; no message needed on a cover | n/a |
| 1 | Wij vragen vandaag vijf besluiten: één digitaal fundament voor de groep, lokale regie in elke fabriek | Wij vragen vijf besluiten die € 55,3 mln in drie tranches vrijgeven: één digitaal fundament, lokale regie per fabriek | Ter besluitvorming in de Raad van Bestuur van 16 december 2026; elk besluit wordt in deze presentatie onderbouwd | Puts the size of the ask (€ 55,3 mln) next to the choice; answer first | Yes |
| 2 | De pilot werkt, maar schaalt niet vanzelf: de bottleneck is de IT/OT-grens, niet het AI-model | Eerst een securitybasis in alle tien fabrieken, dan opschalen per batch: 120 lijnen in 2029, terugverdiend in 2,9 jaar | Situatie, complicatie en antwoord; labels tonen wat uit de casus komt, wat groepsinput is en wat een aanname is | The governing thought up front, quantified (120 lines, 2,9 years), instead of a diagnosis | Yes |
| 3 | € 55,3 mln in drie tranches, eerst een jaar securitybasis, terugverdiend in 2,9 jaar | € 55,3 mln verdient zich in 2,9 jaar terug, maar alleen als Sales het extra volume ook verkoopt | Business case V7, € mln, 2027–2031, NCW bij 8%; de casus geeft geen pilotcijfers, dus alle baten zijn aannames | States the condition the CFO must test: sellable volume decides the payback | Yes: sensitivity table shows 25% → 4,5 jr and 0% → > 8 jr |
| 4 | Vier toepassingen op één platform; de waarde ontstaat bij onderhoud en productie, niet in IT | Voorspellend onderhoud (€ 27,8 mln) en live OEE (€ 19,6 mln) dragen de case en gaan als eerste live, in Q3 2027 | Baten per jaar bij volledige uitrol, per toepassing; rechts de drie Gartner-trends 2026 die wij voor deze toepassingen kiezen | Names the two use cases that carry the value, with euros and go-live | Partly: the right half (Gartner top 3) is a second message; required for R8, so keep it but see issue 2 |
| 5 | De Steering Group adviseert, de Raad geeft vrij, de fabriek houdt een veto | Elke tranche komt pas vrij na een poort op waarde, risico en gereedheid; de fabriek houdt een veto | Beslisroute per poort, mandaten en escalatieroutes tussen Operations, Sales, Finance, IT, OT en Security | Leads with the control mechanism the board buys (money per gate), then the plant veto | Yes |
| 6 | Eerst de basis, dan koppelen: na 2027 draagt geen fabriek nog het hoogste cyberrisico | De securitybasis haalt elke fabriek in 2027 uit hoog/hoog en brengt het cyberrisico eind 2029 naar laag/middel | Zes casusrisico's met maatregel en COBIT 2019-doelstelling; rechts kans/impact van een aanval via de IT/OT-grens | Shows the risk trajectory with the new end state (laag/middel) instead of a slogan | Yes: exposure table ends at laag/middel; left table carries the measures |
| 7 | Besturing blijft lokaal, intelligentie centraal, met een harde grens ertussen | Een OT-DMZ per fabriek dicht het gat tussen IT en OT: besturing blijft lokaal, data en AI gaan centraal | Architectuur per ISA-95-niveau: vandaag (inventarisatie van de groep) en het doel voor 2029, hybride en federatief | Names the fix (an OT-DMZ per plant) for the gap the as-is shows | Yes: IDMZ row reads 'Ontbreekt' today and 'OT-DMZ per fabriek' in 2029 |
| 8 | Een centraal team plus een champion in elke fabriek; wat de machines raakt, bouwen we zelf | Een centraal team plus een champion per fabriek dicht het vaardighedengat; wat de machines raakt, bouwen we zelf | Bouwen, kopen of lenen per vaardigheid; organisatie en leerpad 2027–2029 | Links the people answer to the gap the case names | Partly: the slide shows the plan, not the size of the gap (case gives no number; it is measured in 2027) |
| 9 | Eerst een fundamentjaar, dan twee batches achter poorten (slide 10 in Google: "Program Structure & Roadmap") | Eerst de securitybasis in tien fabrieken; 7 fabrieken en 18 legacy-lijnen volgen pas na poort 1 en poort 2 | Vijf werkstromen 2027–2029 en de uitrolplanning per kwartaal; besluit 16 dec 2026, poorten dec 2027 en dec 2028 | Quantifies the sequence (10 plants, then 7 plants and 18 lines) and ties it to the gates | Yes: funding row and quarterly plan |
| 10 | Onze vraag: neem vandaag de vijf besluiten, dan start de securitybasis in januari | Met de vijf besluiten van vandaag start de securitybasis in januari en ligt batch 1 in maart klaar voor go/no-go | De eerste honderd dagen en de vijf besluiten, gelijk aan de opening | Turns the close into an action with dates | Yes: January and March in the 100-day strip |
| A1 | – (new) | Alle 14 externe bronnen zijn opnieuw getoetst: 8 bevestigen de claim, 6 pas na een scherpere formulering | Bron, waarvoor wij haar gebruiken en de uitkomst van de tweede controle; APA-lijst in bijlage I van de PoV | Proves the double check with counts | Yes |
| A2 | – (new) | De baten rusten op twaalf gelabelde aannames; het verkoopbare deel van de extra output beslist of de case rendeert | Business case V7: elke aanname met label en bron; bronnummers verwijzen naar context/sources.md | Points to the one assumption that decides the case | Yes: flag line shows 60% / 25% / 0% |
| A3 | – (new) | Poort 1 en 2 toetsen meetbare drempels; zonder bewijs blijft de tranche van € 24,4 of € 9,8 mln dicht | Waarde (Finance, Sales), risico (CISO, OT) en gereedheid (plantmanager) per poort; streefwaarden zijn een voorstel | Ties the gates to the tranches they unlock | Yes |
| A4 | – (new) | Tien programmarisico's hebben elk een maatregel en een COBIT 2019-doelstelling; vijf hebben een hoge impact | Kans en impact: inschatting van de groep vóór maatregelen; doelstellingen volgens het ISACA-kernmodel | Counts the risks and the high-impact ones | Yes: five rows with impact hoog |
| A5 | – (new) | AI adviseert in elke toepassing; alleen afkeuren en energie schakelen mogen na bewijs automatisch, via een vaste PLC-functie | Categorie per toepassing en de voorwaarden om naar automatisch handelen te gaan; gelijk aan de tabel in PoV §5 | States the autonomy rule as one boundary | Yes: two rows with 'Ja' |

## 3. Ghost deck (titles only)

1. Wij vragen vijf besluiten die € 55,3 mln in drie tranches vrijgeven: één digitaal fundament, lokale regie per fabriek
2. Eerst een securitybasis in alle tien fabrieken, dan opschalen per batch: 120 lijnen in 2029, terugverdiend in 2,9 jaar
3. € 55,3 mln verdient zich in 2,9 jaar terug, maar alleen als Sales het extra volume ook verkoopt
4. Voorspellend onderhoud (€ 27,8 mln) en live OEE (€ 19,6 mln) dragen de case en gaan als eerste live, in Q3 2027
5. Elke tranche komt pas vrij na een poort op waarde, risico en gereedheid; de fabriek houdt een veto
6. De securitybasis haalt elke fabriek in 2027 uit hoog/hoog en brengt het cyberrisico eind 2029 naar laag/middel
7. Een OT-DMZ per fabriek dicht het gat tussen IT en OT: besturing blijft lokaal, data en AI gaan centraal
8. Een centraal team plus een champion per fabriek dicht het vaardighedengat; wat de machines raakt, bouwen we zelf
9. Eerst de securitybasis in tien fabrieken; 7 fabrieken en 18 legacy-lijnen volgen pas na poort 1 en poort 2
10. Met de vijf besluiten van vandaag start de securitybasis in januari en ligt batch 1 in maart klaar voor go/no-go
- A1. Alle 14 externe bronnen zijn opnieuw getoetst: 8 bevestigen de claim, 6 pas na een scherpere formulering
- A2. De baten rusten op twaalf gelabelde aannames; het verkoopbare deel van de extra output beslist of de case rendeert
- A3. Poort 1 en 2 toetsen meetbare drempels; zonder bewijs blijft de tranche van € 24,4 of € 9,8 mln dicht
- A4. Tien programmarisico's hebben elk een maatregel en een COBIT 2019-doelstelling; vijf hebben een hoge impact
- A5. AI adviseert in elke toepassing; alleen afkeuren en energie schakelen mogen na bewijs automatisch, via een vaste PLC-functie

Read on its own, slides 1–10 give the ask, the answer, the money and its condition, the control model, the risk path, the architecture, people, the sequence and the next step. A CEO who reads only the titles knows what to decide (slide 1) and what has to be true for it to pay off (slide 3).

## 4. Top 3 storyline issues

1. **The diagnosis comes late.** The as-is architecture (why the pilot does not scale) is now slide 7, after the business case and governance. In a pyramid storyline it belongs right after the summary: 1 decisions, 2 summary, 3 as-is → target, then business case, governance, risk, people, roadmap, ask. We kept the agreed agenda order (working deck v1, slide 2; sections 01–06); **the group decides** whether to move slide 7 to position 3. It is a one-line change in `build_deck.py`.
2. **Slide 4 carries two messages.** Use-case value and the Gartner top 3. Gartner must stay (R8), so either move the trends to an appendix slide with the motivation (PoV appendix C) or add them as a strip on slide 7, where Physical AI and AI Security Platforms fit the architecture.
3. **The five decisions take two slides.** Slides 1 and 10 repeat the decisions word for word. That is good practice for the close, but it uses 2 of the 10 slides. If the jury counts the title slide, the deck is 11 slides: then merge the 100-day strip into slide 9 and end on slide 1's decisions as a backup, or ask the lecturer whether the title slide counts.

## 5. Self-check

- Every number in a title is on the slide: € 55,3 mln (decision 3), 120 lines and 2,9 years (result line), € 27,8 / 19,6 mln (table), 10 / 7 plants and 18 lines (funding row), counts in A1–A5 are computed from the tables.
- No topic-label titles remain; no question titles; no end punctuation.
- Terminology: "securitybasis", "poort 1 / poort 2", "tranche", "OT-DMZ" are used the same way in every title.
- Two titles are long (slide 4 and 7, ~20 words); both stay within two lines on the slide.

