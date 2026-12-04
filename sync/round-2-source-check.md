# Round 2 · source and framework check (C9, C15, frameworks rule)

Checked 4 December 2026 with web search. eur-lex.europa.eu, gartner.com and weforum.org could not be opened from this session (network policy), so those items rest on search snippets of the primary page plus regulator or law-firm reproductions. Status: **verified**, **partly** (exists, but the claim needs rewording) or **not verified**.

## Sources used in the business case and paper

| # | Source | Exists | Claim in round 1 | Status | Action in round 2 |
|---|---|---|---|---|---|
| V4 | Deloitte (2024), *Predictive maintenance* position paper | yes | uptime +10–20%, maintenance cost −5–10%, planning −20–50% | partly: the paper gives cost −5–10% and planning −20–50%; uptime "up to 20%" | cite only maintenance cost −5–10% (the figure the model uses) |
| V6 | Manufacturing Digital (2024), P&G AI inspection | yes | scrap −10–20% | verified (company-reported, "on some products") | keep, labelled as a company claim |
| V7 | IEA (2025), *Energy and AI* | yes | AI process optimisation 3–10% of energy cost | partly: the 3–10% figure is in IEA, *Key questions on energy and AI*; the 2025 report gives 8% by 2035 for light industry | cite IEA as a range, add the second report |
| V8 | WorkTrek (2025), OEE myths; TeepTrak (2026) | yes | typical OEE 60–67%, world class 85% | partly: 85% confirmed but called a myth as universal target; ~60% typical is in a separate WorkTrek guide | keep as indicative vendor data |
| V5 | World Economic Forum (2025), Global Lighthouse Network | yes | defects −41%, energy −28% | **not found**: the release gives energy and water −25%, material waste −30% | **remove** the −41% / −28% claim; WEF only as "best plants achieve much more" without numbers |
| V10 | KPMG (2026), Cost of capital study | yes | average WACC 7,9% | verified (DACH sample) | keep |
| V3 | Siemens (2024), True cost of downtime | yes | ~11% of revenue of the 500 largest companies | verified | keep (not used in the paper body) |
| S1 | Bosch Home Comfort business year 2025 | yes | € 4,4 mld sales; ≈ 13.800 staff | partly: 13.800 is the 2024 figure; ≈ 24.000 at end 2025 after acquisitions | sales kept; headcount quoted as 2024 |
| V1 / V2 | Ariston FY2025; BDR Thermea Annual review 2025 | yes | € 2,7 mld; € 1,9 mld | verified | keep |
| A1–A3 | Microsoft SQL Server 2016, XP, Windows 7 lifecycle; SAP ERP 6.0 maintenance | yes | dates | verified (SQL 2016 ext. support ended 14 Jul 2026; XP 8 Apr 2014; Win 7 14 Jan 2020; SAP EHP 6–8 mainstream to end 2027) | keep |
| – | Cost benchmark for OT segmentation or an IDMZ | none found | – | – | segmentation costs stay *assumption, own estimate* (C14) |

## NIS2 (C15)

| # | Item | Status | Source |
|---|---|---|---|
| N1 | Annex II "Manufacturing" = NACE C26–C30 (incl. C27, C28); Annex I "Energy" covers operators, not equipment makers | verified (reproductions) | [CCB scope visual](https://ccb.belgium.be/sites/default/files/NIS-2%20Scope%20visual.pdf), [ENISA sectors](https://enisa.europa.eu/topics/cybersecurity-education/awareness-campaigns/network-and-information-systems-directive-2-nis2/files/enisa_nis2_infogr03_sectors.pdf) |
| N1b | Boilers: NACE C25.21 (not in Annex II); heat pumps usually C28.25 | partly (national NACE notes) | [NOGA 2521](https://www.kubb-tool.bfs.admin.ch/en/noga/2008/2521), [NOGA 2825](https://www.kubb-tool.bfs.admin.ch/en/noga/2008/2825) |
| N2 | Large Annex II entities are important entities (Art. 3(2)) | verified (secondary) | [Eversheds](https://www.eversheds-sutherland.com/en/germany/insights/size-of-organization-under-the-nis-2-directive-and-the-sme-recommendation) |
| N3 | Art. 20 management body; Art. 21(2) measures incl. incident handling, continuity, supply chain, MFA; Art. 23 reporting 24 h / 72 h / one month | verified (reproductions, not the Official Journal) | [ENISA reporting](https://enisa.europa.eu/topics/cybersecurity-education/awareness-campaigns/network-and-information-systems-directive-2-nis2/files/enisa_nis2_infogr05_incident-reporting.pdf), [CCB Art. 21](https://ccb.belgium.be/sites/default/files/nis2/Infofiche4-NIS2_EN.pdf) |
| N4 | NL: Cyberbeveiligingswet adopted by the Eerste Kamer on 7 July 2026, in force since 15 August 2026 | verified (primary) | [Rijksoverheid, 15 Aug 2026](https://www.rijksoverheid.nl/actueel/nieuws/2026/08/15/cyberbeveiligingswet-en-wet-weerbaarheid-kritieke-entiteiten-vanaf-vandaag-van-kracht), [Eerste Kamer 36764](https://www.eerstekamer.nl/wetsvoorstel/36764_cyberbeveiligingswet) |

## Frameworks

| Item | Status | Note |
|---|---|---|
| COBIT 2019 names used in §2.11 of `02-governance-risk.md` | partly: 15 names seen verbatim in reproductions of the ISACA core model (EDM01, EDM03, APO05, APO07, APO10, APO14, BAI05, BAI07, BAI10, BAI11, DSS02, DSS04, DSS06, MEA02, MEA03); the others are the standard titles but not seen verbatim | DSS02 and DSS04 confirmed as separate objectives. ISACA's own text is behind a login; check against the course material (OI-R2-08) |
| Gartner Top Strategic Technology Trends 2026 | partly: all ten names confirmed through snippets of the 20 Oct 2025 press release; the page itself not opened | closes the content of OI-11; exact capitalisation unchecked |
| SAFe terms (ART, PI planning, architectural runway, enabler) | from the round-1 sources; not re-checked | – |
