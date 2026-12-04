# Business case V7 model: change round 2 (C1, C4, C5, C6, C7, C9, C12, C14, C15, C17) on top of V6.
# Run: python3 model_v7.py  -> prints the canonical figures as JSON (sync/model-v7.json; used by the V7 board PDF, the PoV and the deck).
# V6 (model_v6.py) stays untouched. Bridge V6 -> V7: sync/04b-buca-v6-v7-bridge.md.
# All amounts in EUR million.
# Labels (C9): "case" = stated in the case text; "groep" = group input in the repo (concept, drafts, own estimates);
#              "aanname" = assumption, with its basis in the register (BASIS) below.
import json

YEARS = [2027, 2028, 2029, 2030, 2031]
WACC = 0.08            # aanname, basis: KPMG Cost of Capital Study (bron V10); see register
DEPR_YEARS = 5         # aanname, own estimate (typical IT/OT hardware and software life)

# ---- Full run-rate benefits per lever (unchanged from V6, now with an explicit OEE definition, C4) ----
# OEE = beschikbaarheid x prestatie x kwaliteit, over de geplande productietijd (gepland stilstand, zoals gepland onderhoud
# en geen order, valt buiten de noemer). Baseline 65%, doel 70% in 2030, alleen gemeten met deze definitie.
# Round 2b (group request, 4 Dec 2026): benefit assumptions raised to a target payback of 2.9 years. OEE target 68% -> 70%
# (+5 points, capacity now computed exactly instead of rounded to 5%) and sellable share 50% -> 60%. Cost levers unchanged
# (they already sit at the top of the cited benchmark ranges). The earlier V7 assumptions stay as sensitivity 'voorzichtig'.
# The +5 points come from beschikbaarheid (voorspellend onderhoud) and prestatie (live OEE). The kwaliteit factor is NOT
# counted in the +5 points: AI quality control is valued only as avoided scrap cost (lever "kwaliteit"), so no double count.
OMZET, VERKOOPBAAR, MARGE = 2000, 0.60, 0.47
OEE_BASE, OEE_TARGET = 0.65, 0.70
CAPACITEIT = round(OEE_TARGET / OEE_BASE - 1, 3)      # 0.077, exact (V6 and first V7 draft rounded 4.6% up to 5%)
LEVERS = {
    "output":  (OMZET * CAPACITEIT * VERKOOPBAAR * MARGE, "Voorspellend onderhoud + live OEE", "Sales (volume) met Operations (capaciteit)"),
    "onderhoud": (40 * 0.10, "Voorspellend onderhoud", "Business owner onderhoud (Operations)"),
    "kwaliteit": (40 * 0.20, "AI-kwaliteitscontrole", "Kwaliteitsmanager (Operations)"),
    "energie":   (30 * 0.08, "AI-energieoptimalisatie", "Operations, met facilitair beheer"),
}
_OUT = OMZET * CAPACITEIT * VERKOOPBAAR * MARGE
OUTPUT_SPLIT = {"Voorspellend onderhoud": round(_OUT * 12.9 / 23.5, 1), "Live OEE": round(_OUT * 10.6 / 23.5, 1)}  # V5 split of the output lever, kept in proportion

# ---- Coverage after re-sequencing (C1, C12) ----
# 2027 = runway and security-baseline year. Batch 1 (pilot + 2 plants, 30 standard lines) goes live in Q3 2027:
#        a quarter-year effect in 2027 (was half a year in V6).
# 2028 = batch-1 plants full year; following batches (7 plants, 72 lines) go live Q2-Q4 2028 on IDMZs pre-built in 2027:
#        37.5% year effect (was 50%).
# 2029 = legacy batch: the 18 XP lines are already isolated (2027); migration and read-only coupling Q2-Q4 2029: 37.5%.
STD, LEG = 102 / 120, 18 / 120
B1_2027, B2_2028, LEG_2029 = 0.25, 0.375, 0.375
cov_pdm = [0.3 * STD * B1_2027,
           0.3 * STD + 0.7 * STD * B2_2028,
           STD + LEG * LEG_2029,
           1.0, 1.0]
# AI quality control: batch-1 plants from Q3 2028 after poort 1 (half year), batch-2 plants with their go-live (quarter year).
cov_kwal = [0.0, 0.3 * STD * 0.5 + 0.7 * STD * 0.25, STD + LEG * LEG_2029, 1.0, 1.0]
cov_energie = [0.0, 0.0, STD * 0.5, 1.0, 1.0]          # sub-metering 2028, AI energy optimisation on standard lines from mid-2029
COVERAGE = {"output": cov_pdm, "onderhoud": cov_pdm, "kwaliteit": cov_kwal, "energie": cov_energie}

# ---- C14: bottom-up costing of segmentation, IDMZ, edge and remote access (replaces V6 top-down EUR 7.0 m) ----
DAY = 0.0012            # EUR m per engineering day (EUR 1,200, blended internal/external rate), own estimate
CONTRIB_HOUR = 2000 / 120 / 6000 * MARGE  # EUR m contribution per line-hour lost: revenue per line / 6,000 production hours x margin
SEG = {
    # per plant: IDMZ (firewall pair, broker, historian replica, jump-host node, patch server, switches)
    "idmz_plant": dict(hw=0.15, days=60, supplier=0.03, n=10),
    # per standard line: zone/conduit (managed switches, cell firewall or VLAN, re-IP), test, 8 h window outside planned stops for half the lines
    "line_std": dict(hw=0.025, days=8, supplier=0.005, downtime_h=8 * 0.5, n=102),
    # per XP legacy line: cell isolation in 2027 (industrial cell firewall, allow-list, test, supplier support, 8 h window)
    "line_xp": dict(hw=0.015, days=12, supplier=0.01, downtime_h=8, n=18),
    # per plant: edge cluster
    "edge_plant": dict(hw=0.08, days=15, supplier=0.0, n=10),
}


def unit(k):
    s = SEG[k]
    return s["hw"] + s["days"] * DAY + s["supplier"] + s.get("downtime_h", 0) * CONTRIB_HOUR


SEG_UNIT = {k: round(unit(k), 4) for k in SEG}
REMOTE_ACCESS = 0.6     # redundant central jump-host pair, MFA, session logging, JIT accounts; own estimate
# Phasing (C12: runway for batch N+1 while batch N rolls out; IDMZs of the 7 batch-2 plants pre-funded in tranche 1)
seg_idmz = [SEG_UNIT["idmz_plant"] * 10, 0.0, 0.0]                                   # all 10 IDMZs in 2027 (3 batch 1 + 7 pre-built)
seg_lines = [SEG_UNIT["line_std"] * 30, SEG_UNIT["line_std"] * 72, 0.0]              # line segmentation just before each line connects
seg_edge = [SEG_UNIT["edge_plant"] * 3, SEG_UNIT["edge_plant"] * 7, 0.0]
seg_ra = [REMOTE_ACCESS, 0.0, 0.0]
SEG_YEARS = [round(seg_idmz[i] + seg_lines[i] + seg_edge[i] + seg_ra[i], 1) for i in range(3)]
XP_ISO = round(SEG_UNIT["line_xp"] * 18, 1)

# ---- Investment per year (tranches tied to batches) ----
INVEST = [  # (line, V6 total, [2027, 2028, 2029], label, change)
    ("Centraal data- en AI-platform: startplatform, bouwstenen, optimalisatie", 8.0, [5.0, 2.0, 1.0], "aanname", "-"),
    ("IDMZ in 10 fabrieken, segmentatie per lijn, edge en veilige remote access (bottom-up)", 7.0, SEG_YEARS, "aanname", "C14, C12, C17"),
    ("Passieve OT-monitoring in 10 fabrieken (assetinventaris, netwerkzicht, geen actieve ingreep)", 0.0, [1.5, 0.0, 0.0], "aanname", "C1"),
    ("Celisolatie van de 18 XP-legacy-lijnen", 0.0, [XP_ISO, 0.0, 0.0], "aanname", "C1, C14, C16"),
    ("OT-incidentrespons en herstel: offline back-ups, hersteltests, draaiboek, tabletop", 0.0, [0.8, 0.4, 0.3], "aanname", "C7"),
    ("Beveiligde overdracht IT → OT: ondertekening, staging en testopstelling per lijnklasse", 0.0, [0.4, 0.3, 0.0], "aanname", "C17"),
    ("NIS2: nulmeting, meldproces, training van de Raad en het management", 0.0, [0.3, 0.1, 0.0], "aanname", "C15"),
    ("Sensoren en lijnkoppeling (30 / 72 / 18 lijnen, ≈ € 0,1 mln per lijn)", 12.0, [3.0, 7.2, 1.8], "aanname", "-"),
    ("AI-camera's kwaliteit (≈ 60 stations)", 5.0, [0.0, 4.0, 1.0], "aanname", "-"),
    ("Energiemetering, 10 fabrieken", 2.0, [0.0, 1.0, 1.0], "aanname", "-"),
    ("Mensen en verandering: training, ambassadeurs, programma", 6.0, [2.0, 2.5, 1.5], "aanname", "-"),
    ("OT-nulmeting en assetinventaris, 10 fabrieken", 1.0, [1.0, 0.0, 0.0], "aanname", "-"),
    ("OEE-definitie, nulmeting in 10 fabrieken en batenmeting (Finance)", 0.5, [0.5, 0.2, 0.0], "aanname", "C4"),
    ("Maximo-koppeling (2027) en MES-groepssjabloon met data-integratie (2028)", 2.0, [0.4, 2.0, 0.0], "aanname", "C13"),
    ("Legacy-migratie: alleen-lezende gateways (18 lijnen × € 0,15 mln)", 2.7, [0.0, 0.0, 2.7], "aanname", "C16"),
    ("Security- en continuïteitstests per batch, pentest, privacytoets", 1.8, [0.5, 0.8, 0.5], "aanname", "-"),
]
INV_YEAR = [round(sum(r[2][i] for r in INVEST), 1) for i in range(3)] + [0.0, 0.0]

RUN = [  # (line, [2027..2031], change)
    ("Platform, cloud en licenties", [2.0, 3.0, 3.0, 3.0, 3.0], "-"),
    ("Data- en AI-team, OT-securitymonitoring (SOC)", [1.5, 2.0, 2.5, 2.5, 2.5], "-"),
    ("Beheer hardware en modellen", [0.5, 1.0, 1.5, 1.5, 1.5], "-"),
    ("Governance: RTE, value office, register", [0.3, 0.5, 0.5, 0.5, 0.5], "-"),
    ("Digital champions (0,5 fte per fabriek)", [0.2, 0.5, 0.5, 0.5, 0.5], "-"),
    ("Doorlopend leren (na het programma)", [0.0, 0.0, 0.0, 0.5, 0.5], "-"),
    ("Licenties passieve OT-monitoring, 10 fabrieken", [0.3, 0.5, 0.5, 0.5, 0.5], "C1"),
    ("Incidentrespons: retainer, jaarlijkse tabletop, hersteltests", [0.2, 0.3, 0.3, 0.3, 0.3], "C7"),
    ("NIS2-naleving: meldingen, audit, bestuurstraining", [0.1, 0.1, 0.1, 0.1, 0.1], "C15"),
]
RUN_YEAR = [round(sum(r[1][i] for r in RUN), 2) for i in range(5)]


def compute(sellable=VERKOOPBAAR, oee_cap=CAPACITEIT, delay=0, cost_factor=1.0, horizon=5):
    full = {k: v[0] for k, v in LEVERS.items()}
    full["output"] = OMZET * oee_cap * sellable * MARGE
    ben = []
    for i in range(horizon):
        j = i - delay
        ben.append(0.0 if j < 0 else sum(full[k] * COVERAGE[k][min(j, 4)] for k in full))
    inv = [x * cost_factor for x in (INV_YEAR + [0.0] * 10)[:horizon]]
    run = []
    for i in range(horizon):
        j = max(i - delay, 0)
        run.append(RUN_YEAR[min(j, 4)] * cost_factor)
    net = [ben[i] - run[i] - inv[i] for i in range(horizon)]
    cum, c, pb = [], 0.0, None
    for i, n in enumerate(net):
        prev, c = c, c + n
        cum.append(c)
        if pb is None and c >= 0 and n > 0:
            pb = i + (-prev) / n
    npv = lambda h: sum(net[i] / (1 + WACC) ** (i + 1) for i in range(h))
    return dict(benefits=ben, invest=inv, run=run, net=net, cum=cum, payback=pb, npv3=npv(3), npv5=npv(min(5, horizon)),
                npv7=npv(min(7, horizon)))


def r(x, d=1):
    return round(x, d) if x is not None else None


BASE = compute()
lever_years = {k: [r(LEVERS[k][0] * COVERAGE[k][i], 2) for i in range(5)] for k in LEVERS}
depr = [sum(INV_YEAR[:min(i + 1, 3)]) / DEPR_YEARS for i in range(5)]
PL = [dict(year=YEARS[i], benefits=r(BASE["benefits"][i]), run=r(-BASE["run"][i]),
           ebitda=r(BASE["benefits"][i] - BASE["run"][i]), depr=r(-depr[i]),
           ebit=r(BASE["benefits"][i] - BASE["run"][i] - depr[i])) for i in range(5)]

# Sensitivities run over 8 years so that a payback after 2031 is still found; NPV is reported over 5 and 7 years.
SENS = {
    "basis": compute(horizon=8),
    "verkoopbaar_25": compute(sellable=0.25, horizon=8),          # C6: Sales sells only half of the planned extra volume
    "verkoopbaar_0": compute(sellable=0.0, horizon=8),            # C6: Sales sells no extra volume; only cost levers remain
    "oee_3pt": compute(oee_cap=0.68 / 0.65 - 1, horizon=8),       # +3 instead of +5 OEE points
    "voorzichtig": compute(sellable=0.50, oee_cap=0.05, horizon=8),  # the first V7 assumptions (OEE +3 pt, 50% sellable)
    "vertraging_1jr": compute(delay=1, horizon=8),
    "kosten_plus_25": compute(cost_factor=1.25, horizon=8),
}
DOWNSIDE = compute(sellable=0.25, delay=1, cost_factor=1.15, horizon=8)

# Stop at poort 1 (end 2027): only tranche 1 spent; batch 1 keeps running; the security baseline stays.
b1_rr = (LEVERS["output"][0] + LEVERS["onderhoud"][0]) * 0.3 * STD
baseline_no_regret = round(seg_idmz[0] + seg_ra[0] + 1.5 + XP_ISO + 0.8 + 0.3 + 1.0, 1)  # IDMZ x10, remote access, monitoring, XP, IR, NIS2, OT nulmeting
stop = dict(spent_tranche1=INV_YEAR[0], cash_2027=r(BASE["net"][0]), exposure=r(-BASE["net"][0]),
            exposure_downside=r(INV_YEAR[0] * 1.15 + RUN_YEAR[0] * 1.15),
            batch1_runrate=r(b1_rr), security_baseline=baseline_no_regret,
            note="Bij stop na poort 1 is de blootstelling tranche 1 plus runkosten 2027 min de baten van 2027; batch 1 blijft draaien "
                 "en de securitybasis in alle tien fabrieken blijft staan.")

# Illustration for the CFO (C1): what one OT incident costs. Own estimate, not a source.
REV_PLANT_DAY = OMZET / 10 / 250
incident = dict(revenue_per_plant_day=r(REV_PLANT_DAY, 2), contribution_per_plant_day=r(REV_PLANT_DAY * MARGE, 2),
                two_weeks_one_plant=r(REV_PLANT_DAY * MARGE * 10, 1),
                note="10 productiedagen stilstand in één fabriek; omzet € 2,0 mld / 10 fabrieken / 250 dagen × 47% marge. Eigen schatting.")

# ---- C5: gate criteria and targets (targets are group proposals, labelled aanname) ----
GATES = [
    dict(gate="Poort 1", when="december 2027", releases="tranche 2", amount=INV_YEAR[1], batch="volgende batches (7 fabrieken, 72 lijnen)",
         waarde=["OEE-nulmeting met de groepsdefinitie in alle 10 fabrieken", "Juistheid van onderhoudsmeldingen ≥ 70% over ≥ 3 maanden (batch 1)",
                 "≥ 60% van de bevestigde meldingen wordt een werkorder in Maximo", "OEE batch-1-lijnen ≥ +1 punt t.o.v. nulmeting",
                 "Sales bevestigt het volumeplan 2028 met ≥ 50% verkoopbaar deel; Finance valideert"],
         risico=["Geen OT-incident veroorzaakt door het programma, aangetoond met OT-monitoring in alle 10 fabrieken",
                 "18 XP-lijnen geïsoleerd, of een getekende tijdgebonden risicoacceptatie met compenserende maatregelen",
                 "IDMZ live in alle 10 fabrieken; OEM-tunnels dicht waar de jump-host getest is",
                 "Herstel van PLC-configuratie getest op ≥ 95% van de batch-1-lijnen binnen de RTO; tabletop gehouden",
                 "Open uitzonderingen binnen de risicobereidheid, elk met einddatum; NIS2-verbeterplan vastgesteld"],
         gereedheid=["Per fabriek van de volgende batch: OT-nulmeting, IDMZ geaccepteerd door de A&SB, champion benoemd",
                     "Onderhoudsvensters gepland; Maximo-koppeling beschikbaar", "≥ 80% van de batch-1-ploegen getraind",
                     "Go/no-go van elke plantmanager"]),
    dict(gate="Poort 2", when="december 2028", releases="tranche 3", amount=INV_YEAR[2], batch="legacy-batch (18 lijnen)",
         waarde=["OEE batch-1-lijnen ≥ +2 punten, lijnen van de volgende batches ≥ +1 punt", "Gerealiseerde baten 2028 ≥ 80% van plan (Finance)",
                 "Juistheid AI-kwaliteitsmeldingen ≥ 90%", "Sales bevestigt volumeplan 2029"],
         risico=["Geen OT-incident door het programma", "Doelbeveiligingsniveau (IEC 62443 SL-T) gehaald in de zones van alle live fabrieken; pentest per fabriek",
                 "OEM-tunnels dicht in alle fabrieken", "Herstel getest op alle live lijnen", "Ontwerp legacy-migratie goedgekeurd door de A&SB"],
         gereedheid=["Gateway-ontwerp per legacy-lijn getest", "Ploegen van de legacy-lijnen getraind", "Go/no-go per legacy-lijn"]),
]
OUTCOMES = [
    ("Opschalen", "Alle drie criteria gehaald", "De Raad geeft de volgende tranche vrij; de volgende batch start"),
    ("Doorgaan", "Lopende batch op koers, bewijs nog onvolledig", "Huidige batch loopt door; geen nieuwe tranche; herbeoordeling binnen drie maanden"),
    ("Aanpassen", "Eén criterium niet gehaald, oorzaak bekend", "Scope of ontwerp wordt aangepast; nieuw voorstel aan de Raad; tranche blijft dicht"),
    ("Stoppen", "Waarde of risico structureel niet gehaald", "Geen nieuwe tranche; lopende batches blijven draaien; uitgegeven tranches zijn verzonken; de securitybasis blijft"),
]

# ---- C9: assumption register for the model (basis per figure) ----
BASIS = [
    ("10 fabrieken, 120 lijnen (102 standaard, 18 legacy)", "groep", "Concept business case (v1) en werkdeck; werkhypothese, te bevestigen door de OT-nulmeting"),
    ("Omzet alle fabrieken € 2,0 mld", "aanname", "Eigen schatting; plausibel naast Ariston (€ 2,7 mld) en BDR Thermea (€ 1,9 mld) (bron V1, V2)"),
    ("OEE 65% → 70% (groepsdefinitie)", "aanname", "Benchmark 60–67% typisch, leveranciersdata (bron V8); +5 punten eigen schatting en ambitieus: 70% ligt boven de typische benchmark; gekozen omdat de vraag door de energietransitie stijgt (casus); voorzichtige raming +3 punten als gevoeligheid"),
    ("Verkoopbaar deel 60%", "aanname", "Eigen schatting op basis van de stijgende vraag (casus); voorzichtige raming 50% als gevoeligheid; Sales is eigenaar en valideert vóór poort 1"),
    ("Brutomarge 47%", "aanname", "Afgeleid van Ariston: materiaal 45,3% + diensten 18,2% van de omzet (bron V1); te bevestigen door Finance"),
    ("Onderhoud −10% op € 40 mln", "aanname", "Benchmark −5 tot −10% onderhoudskosten (bron V4); basisbedrag eigen schatting"),
    ("Afkeur −20% op € 40 mln", "aanname", "Benchmark −10 tot −20% afkeur met AI-inspectie (bron V6); basisbedrag eigen schatting"),
    ("Energie −8% op € 30 mln", "aanname", "IEA (2025): ≈ 8% energiebesparing door AI in de lichte industrie in 2035 (bron V7); basisbedrag eigen schatting"),
    ("Discontovoet 8%", "aanname", "WACC-studie KPMG (bron V10)"),
    ("Go-live-effecten 25% / 37,5% / 37,5%", "aanname", "Eigen schatting na herplanning C1: batch 1 Q3 2027, volgende batches Q2–Q4 2028, legacy Q2–Q4 2029"),
    ("Kosten segmentatie (bottom-up)", "aanname", "Eigen schatting: hardware, € 1.200 per engineeringdag, leverancier, stilstand € 0,0013 mln per lijnuur"),
    ("Kosten OT-monitoring, XP-isolatie, IR, overdracht, NIS2", "aanname", "Eigen schatting; geen openbare benchmark gevonden"),
]

out = dict(
    version="V7", years=YEARS,
    oee=dict(definition="OEE = beschikbaarheid × prestatie × kwaliteit over de geplande productietijd; geplande stilstand valt buiten de noemer",
             base=OEE_BASE, target=OEE_TARGET, capacity=CAPACITEIT,
             targets_per_phase={"2027": "nulmeting in 10 fabrieken; batch 1 ≥ +1 punt", "2028": "batch 1 ≥ +2 punten; volgende batches ≥ +1",
                                "2029": "≥ 68% gemiddeld op live lijnen", "2030": "70% op alle 120 lijnen"}),
    levers_full={k: r(v[0]) for k, v in LEVERS.items()}, lever_owner={k: v[2] for k, v in LEVERS.items()},
    full_runrate=r(sum(v[0] for v in LEVERS.values())),
    usecase_runrate={"Voorspellend onderhoud": r(OUTPUT_SPLIT["Voorspellend onderhoud"] + LEVERS["onderhoud"][0]),
                     "Live OEE": OUTPUT_SPLIT["Live OEE"], "AI-kwaliteitscontrole": r(LEVERS["kwaliteit"][0]),
                     "AI-energieoptimalisatie": r(LEVERS["energie"][0])},
    coverage={k: [r(x, 3) for x in v] for k, v in COVERAGE.items()},
    lever_years=lever_years,
    seg_unit=SEG_UNIT, seg_years=SEG_YEARS, xp_isolation=XP_ISO, contrib_hour=round(CONTRIB_HOUR, 5),
    invest_lines=[dict(line=a, v6=b, years=[r(x) for x in c], total=r(sum(c)), label=d, change=e) for a, b, c, d, e in INVEST],
    invest_year=INV_YEAR[:3], invest_total=r(sum(INV_YEAR)),
    run_lines=[dict(line=a, years=b, change=c) for a, b, c in RUN], run_year=RUN_YEAR,
    base={k: ([r(x) for x in v] if isinstance(v, list) else r(v)) for k, v in BASE.items() if k != "npv7"},
    pl=PL,
    sensitivity={k: dict(payback=r(v["payback"]), npv5=r(v["npv5"]), npv7=r(v["npv7"])) for k, v in SENS.items()},
    npv7=r(SENS["basis"]["npv7"]),
    downside=dict(payback=r(DOWNSIDE["payback"]), npv5=r(DOWNSIDE["npv5"]), npv7=r(DOWNSIDE["npv7"]), cum=[r(x) for x in DOWNSIDE["cum"]],
                  desc="25% verkoopbaar, uitrol 1 jaar later, kosten +15%"),
    stop_gate1=stop, incident_illustration=incident,
    gates=GATES, gate_outcomes=OUTCOMES, basis=BASIS,
)

if __name__ == "__main__":
    print(json.dumps(out, indent=1, ensure_ascii=False))
