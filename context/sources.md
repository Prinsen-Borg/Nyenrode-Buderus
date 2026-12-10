# Sources

Every external source we used to support figures or claims, in one place. Accessed 5 November 2026 unless stated otherwise. When you cite a source in the paper or on a slide, take the APA details from here; when you find a new source, add it here first.

Label used elsewhere in the repo: **[source]**. Anything without a source here is **[assumption]** or **[case]**.

## Company (plausibility check for the case)

| # | Source | What we take from it | Used in |
|---|---|---|---|
| S1 | Bosch. (2026). *Business year 2025 of the Bosch Home Comfort Group in figures*. [bosch-presse.de](https://www.bosch-presse.de/pressportal/de/en/business-year-2025-of-the-bosch-home-comfort-group-in-figures-280903.html) | Sales ≈ €4.4 bn in 2024 and 2025 (excl. acquisition); ≈ 13,800 employees | `company-reference.md`, business case v2 (scale check) |
| S2 | Bosch. (2025). *Bosch Home Comfort Group at the ISH 2025*. [bosch-presse.de](https://www.bosch-presse.de/pressportal/de/en/bosch-home-comfort-group-at-the-ish-2025-274496.html) | Johnson Controls HVAC acquisition: USD 8 bn, plants 17 → 33 | `company-reference.md` |
| S3 | Bosch Home Comfort Group. (n.d.). *Company*. [bosch-homecomfortgroup.com](https://www.bosch-homecomfortgroup.com/en/company/) | Headquarters Wetzlar; current headcount and sites | `company-reference.md` |
| S4 | Bosch Home Comfort Group. (n.d.). *Production sites*. [bosch-homecomfortgroup.com](https://www.bosch-homecomfortgroup.com/en/company/production-sites.html) | European plants incl. Eibelshausen, Lollar, Wettringen | `company-reference.md` |
| S5 | Bosch. (2023). *Heat pump production in Eibelshausen has started*. [bosch-presse.de](https://www.bosch-presse.de/pressportal/de/en/heat-pump-production-in-eibelshausen-has-started-251584.html) | Heat pump production in Germany since 2023 | `company-reference.md` |
| S6 | pv magazine. (2023, 2 November). *Bosch invests €106 million in heat pump factory in Portugal*. [pv-magazine.com](https://www.pv-magazine.com/2023/11/02/bosch-invests-106-million-in-heat-pump-factory-in-portugal) | Aveiro heat pump plant | `company-reference.md` |
| S7 | Wikipedia. (n.d.). *Bosch Thermotechnik*. [wikipedia.org](https://en.wikipedia.org/wiki/Bosch_Thermotechnik) | Buderus is a brand; product range (boilers, heat pumps, tanks) | `company-reference.md` |
| S8 | Rietdijk, J. W. (2026, 7 October). *Advanced IT Leadership Programma: kick-off & module 1* [lecture slides]. Nyenrode Business University. | Programme director's background (BDR Thermea 2012–2019); basis for hypothesis 2 | `company-reference.md` |

## Predictive maintenance benchmarks (business case)

| # | Source | What we take from it | Used in |
|---|---|---|---|
| B1 | Reliamag. (n.d.). *Predictive maintenance ROI benchmarks: What the studies show*. [reliamag.com](https://reliamag.com/guides/predictive-maintenance-roi-benchmarks-what-the-studies-show/) | Review of benchmarks: McKinsey 30–50% less downtime (mature programmes); Deloitte 5–10% lower maintenance cost; US DOE 8–12% savings over preventive; warning that ~10% false positives can wipe out savings and that many quoted figures are weakly sourced | Business case v2 (downtime and maintenance benefit ranges, sensitivities), presentation v2 slide 4 |
| B2 | Körber. (n.d.). *Reducing downtime with AI-driven predictive maintenance in manufacturing*. [koerber.com](https://www.koerber.com/en/insights-and-events/ai-predictive-maintenance-in-manufacturing) | Practitioner view on downtime reduction; background only | Background |

Note: B1 is a secondary review. Before quoting McKinsey or Deloitte directly in the paper, find and cite the original reports, as B1 itself advises.

## Business case v3 (calibration and industry benchmarks, accessed 12 November 2026)

| # | Source | What we take from it | Used in |
|---|---|---|---|
| V1 | Ariston Group. (2026, March 3). *FY 2025 results* [Press release, analyst presentation]. [aristongroup.com](https://www.aristongroup.com/en/investors) | Cost structure (material 45.3%, services 18.2%, personnel 24.6%), adj. EBITDA 11.5%, D&A 5.1%, organic growth +3% | Business case v3 (baseline P&L) |
| V2 | BDR Thermea Group. (2026, March 30). *Annual review 2025*. [bdrthermeagroup.com](https://www.bdrthermeagroup.com) | Net sales ≈ €1.9 bn, 14 plants, normalised EBITDA ≈ 8% | Business case v3 (peer median margin) |
| V3 | Siemens. (2024). *The true cost of downtime 2024*. [siemens.com](https://assets.new.siemens.com/siemens/assets/api/uuid:1b43afb5-2d07-47f7-9eb7-893fe7d0bc59/TCOD-2024_original.pdf) | Unplanned downtime ≈ 11% of revenue for the 500 largest companies | Business case v3 (context) |
| V4 | Deloitte. (2024). *Predictive maintenance* [Position paper]. [deloitte.com](https://www.deloitte.com/content/dam/assets-zone2/de/de/docs/about/2024/Deloitte_Predictive-Maintenance_PositionPaper.pdf) | Uptime +10–20%, maintenance cost −5–10%, planning time −20–50% | Business case v3 (lever L1) |
| V5 | World Economic Forum. (2025). *Global Lighthouse Network 2025*. [weforum.org](https://www.weforum.org/press/2025/01/global-lighthouse-network-2025-world-economic-forum-recognizes-companies-transforming-manufacturing-through-innovation/) | Best-in-class ceiling: defects −41%, energy −28% | Business case v3 (upper bound) |
| V6 | Manufacturing Digital. (2024). *How P&G cut scrap up to 20% with AI inspection*. [manufacturingdigital.com](https://manufacturingdigital.com/news/quality-how-p-g-cut-scrap-up-to-20-with-ai-inspection) | AI visual inspection: scrap −10–20% | Business case v3 (lever L3) |
| V7 | International Energy Agency. (2025). *Energy and AI*. [iea.org](https://www.iea.org/reports/energy-and-ai) | AI process optimisation: 3–10% of energy cost (round 1). Round-2 check: the 2025 report gives ≈ 8% savings in light industry by 2035; the 3–10% range is in a different IEA publication. V7 cites only the 8% | Business case v3 (lever L4); V7 |
| V8 | WorkTrek. (2025). *Debunking 7 myths about OEE*; TeepTrak. (2026). *OEE benchmark 2026*. [worktrek.com](https://worktrek.com/blog/overall-equipment-effectiveness/), [teeptrak.com](https://teeptrak.com/en/oee-benchmark-2026/) | Typical OEE ≈ 60–67%, world class ≈ 85% (vendor data, indicative) | Business case v3 (baseline OEE) |
| V9 | Tractian. (2025). *The true cost of a condition monitoring program*. [tractian.com](https://tractian.com/en/blog/the-true-cost-of-a-condition-monitoring-program) | Installed cost per wireless sensor point and subscription ranges (vendor data) | Business case v3 (cost per line) |
| V10 | KPMG. (2026). *Cost of capital study 2026*. [kpmg.com](https://kpmg.com/de/en/insights/business-performance-and-resilience/capital-cost-study.html) | Average WACC 7.9% | Business case v3 (discount rate) |

Several of these are vendor or secondary sources: use them as ranges, and cite original reports in the paper. Codes inside the workbook (P1, B3, W1, ...) map to this table on tab 2 §I.

## Architecture deck v1 (vendor lifecycle pages)

| # | Source | What we take from it | Used in |
|---|---|---|---|
| A1 | Microsoft. *SQL Server 2016 lifecycle*. [learn.microsoft.com](https://learn.microsoft.com/en-us/lifecycle/products/sql-server-2016) | Extended support ended 14 July 2026 | Architecture deck v1, slide 4 |
| A2 | Microsoft. *Windows XP* and *Windows 7 lifecycle*. [XP](https://learn.microsoft.com/en-us/lifecycle/products/windows-xp), [Windows 7](https://learn.microsoft.com/en-us/lifecycle/products/windows-7) | Support ended 2014 (XP) and 2020 (Windows 7): no security patches | Architecture deck v1, slide 4 |
| A3 | SAP. (2020, February 4). *SAP S/4HANA maintenance commitment 2040*. [news.sap.com](https://news.sap.com/2020/02/sap-s4hana-maintenance-2040-clarity-choice-sap-business-suite-7/) | Mainstream maintenance for SAP ECC 6.0 (Business Suite 7) until end of 2027 | Architecture deck v1, slide 4 |

A1–A3 were added from general knowledge; the links could not be opened from the build environment (1 December 2026). Check them before citing in the paper.

## Frameworks and trends

| # | Source | What we take from it | Used in |
|---|---|---|---|
| F1 | ISACA. *COBIT 2019 Framework: Governance and management objectives*. | Objective codes linked to each risk (APO13, DSS05, BAI06, ...) | Workpage §11, presentation slide 8 |
| F2 | Gartner. (2025). *Top Strategic Technology Trends for 2026*. | Physical AI, AI Security Platforms, Domain-Specific Language Models (and Preemptive Cybersecurity as alternative) | Workpage §12, presentation slide 8 |
| F3 | IEC 62443; ISO/IEC 27001; ISO/IEC 42001 | OT security zones and conduits; information security; AI management | Workpage §11, presentation slide 8 |

F1–F3 come from the group's approach document and the programme, not from a fresh look-up in this repo. Add URLs when citing them.

## Programme material and readings

See [`../literature/README.md`](../literature/README.md) for the readings stored in this repository and the lecturers' presentations on Howspace.

## NIS2 (change round 2, accessed 4 December 2026)

| # | Source | What we take from it | Used in |
|---|---|---|---|
| N1 | European Union. (2022). *Directive (EU) 2022/2555 (NIS2)*, Annexes I and II; summarised by the Centre for Cybersecurity Belgium, [*NIS2 scope*](https://ccb.belgium.be/sites/default/files/NIS-2%20Scope%20visual.pdf) | Annex II "Manufacturing" covers NACE C26–C30; Annex I "Energy" covers operators, not equipment makers | `sync/02-governance-risk.md` §2.10, PoV §4 |
| N2 | Eversheds Sutherland. (n.d.). [*Size of organization under the NIS 2 Directive*](https://www.eversheds-sutherland.com/en/germany/insights/size-of-organization-under-the-nis-2-directive-and-the-sme-recommendation) | Large Annex II entities are "important entities" | same |
| N3 | ENISA. (n.d.). [*NIS2 incident reporting*](https://enisa.europa.eu/topics/cybersecurity-education/awareness-campaigns/network-and-information-systems-directive-2-nis2/files/enisa_nis2_infogr05_incident-reporting.pdf) | 24 h early warning, 72 h notification, final report within one month; Art. 20 and 21 duties | same |
| N4 | Rijksoverheid. (2026, 15 August). [*Cyberbeveiligingswet en Wet weerbaarheid kritieke entiteiten vanaf vandaag van kracht*](https://www.rijksoverheid.nl/actueel/nieuws/2026/08/15/cyberbeveiligingswet-en-wet-weerbaarheid-kritieke-entiteiten-vanaf-vandaag-van-kracht) | Dutch NIS2 law in force since 15 August 2026 | same |

Round-2 check of the existing sources (V4–V8, S1, A1–A3): see `sync/round-2-source-check.md`. V5 (WEF) no longer supports the −41% / −28% figures and is no longer cited for numbers.

## Round 3 · second source check (10 December 2026)

Checked again before the board presentation, through search results of each named page (the build environment cannot open the sites directly; no PDF was read in full). **Verified**: V4 Deloitte (maintenance cost −5–10%, planning −20–50%), V6 Manufacturing Digital (scrap −10–20% "on some products", company-reported; article date not confirmed, now cited as n.d.), V10 KPMG 2026 (average WACC 7.9%, DACH sample; full title *The discount rate puzzle: Navigating between cost of capital, alphas and premiums*), F2 Gartner 2026 trends (all ten names), V3 Siemens (≈ 11% of revenue), A1–A2 Microsoft lifecycle dates, F3 IEC/ISA 62443-3-2 zones and conduits, F1 COBIT 2019 objective names (through a reproduction of the ISACA core model).

**Wording adjusted**:

| # | What changed | Why |
|---|---|---|
| V7 | "up to ≈ 8% by 2035 in light industry, in the IEA Widespread Adoption Case" | The 8% is a scenario, not a forecast |
| V8 | "average OEE ≈ 67% in discrete manufacturing, world class 85%" instead of "typical 60–67%" | WorkTrek gives 66.8% average; 60% is not in this article |
| N4 | Date kept; "no transition period" removed from the paper and deck | Not in the Rijksoverheid item (it is in law-firm commentary) |
| N1, N3 | The directive itself is now the primary source (N5); CCB visual dropped from the reference list | The visual could not be read; the directive text is unambiguous |
| N2 | Cited only for the size test; title and date corrected: *Determining the size of your organization under the NIS2 Directive and the SME Recommendation* (21 October 2024) | The "important entity" rule comes from Art. 3 NIS2, not from this page |

| # | Source | What we take from it | Used in |
|---|---|---|---|
| N5 | European Union. (2022). *Directive (EU) 2022/2555 (NIS2)*, Art. 3, 20, 21, 23 and Annex II. OJ L 333, 27.12.2022. [eur-lex.europa.eu](https://eur-lex.europa.eu/eli/dir/2022/2555/oj) | Annex II manufacturing (NACE C26–C30); large Annex II entities are important entities; management duties; reporting 24 h / 72 h / one month | PoV §4, deck slide 6 and appendix A1 |

The deck's appendix A1 shows this check per source (`SOURCES_CHECK` in `exports/src/common.py`).
