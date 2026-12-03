# Business case V6 model: one set of assumptions, calibrated to the leading roadmap 2027-2029.
# Run: python3 model_v6.py  -> prints the canonical figures as JSON (used by the V6 board PDF, the PoV and the deck).
# All amounts in EUR million. Labels: case / bron (public source) / aanname (group assumption).
import json

YEARS = [2027, 2028, 2029, 2030, 2031]
WACC = 0.08            # aanname, KPMG 2026 average WACC 7.9% (bron V10)
DEPR_YEARS = 5         # aanname

# ---- Full run-rate benefits per lever (unchanged from V5) ----
OMZET, CAPACITEIT, VERKOOPBAAR, MARGE = 2000, 0.05, 0.50, 0.47
LEVERS = {
    # lever: (full run-rate, use case driving it)
    "output":  (OMZET * CAPACITEIT * VERKOOPBAAR * MARGE, "Voorspellend onderhoud + live OEE"),  # 23.5
    "onderhoud": (40 * 0.10, "Voorspellend onderhoud"),                                         # 4.0
    "kwaliteit": (40 * 0.20, "AI-kwaliteitscontrole"),                                          # 8.0
    "energie":   (30 * 0.08, "AI-energieoptimalisatie"),                                        # 2.4
}
OUTPUT_SPLIT = {"Voorspellend onderhoud": 12.9, "Live OEE": 10.6}  # V5 page 3 split of the output lever

# ---- Coverage: share of full run-rate realised per year, from the roadmap batches ----
# Batch 1 (2027): pilot + 2 plants = 3 of 10 plants, standard lines only, live mid-year (half-year effect).
# Following batches (2028): standard lines in the other 7 plants, live during the year (half-year effect).
# Legacy batch (2029): 18 legacy lines, live during the year (half-year effect).
STD, LEG = 102 / 120, 18 / 120
cov_pdm = [0.3 * STD * 0.5,                   # 2027
           0.3 * STD + 0.7 * STD * 0.5,        # 2028
           STD + LEG * 0.5,                    # 2029
           1.0, 1.0]
cov_kwal = [0.0, STD * 0.5, STD + LEG * 0.5, 1.0, 1.0]   # roadmap: AI quality control scaled in 2028
cov_energie = [0.0, 0.0, 0.5, 1.0, 1.0]                 # roadmap: AI energy optimisation in 2029
COVERAGE = {"output": cov_pdm, "onderhoud": cov_pdm, "kwaliteit": cov_kwal, "energie": cov_energie}

# ---- Investment per year (tranches tied to batches) ----
INVEST = [  # (line, V5 total, [2027, 2028, 2029], label, origin)
    ("Centraal data- en AI-platform: startplatform, bouwstenen, optimalisatie", 8.0, [5.0, 2.0, 1.0], "aanname", "V5"),
    ("OT-DMZ, segmentatie, remote access en edge per fabriek", 7.0, [3.0, 3.5, 0.5], "aanname", "V5"),
    ("Sensoren en lijnkoppeling (30 / 72 / 18 lijnen, ≈ € 0,1 mln per lijn)", 12.0, [3.0, 7.2, 1.8], "bron/aanname", "V5"),
    ("AI-camera's kwaliteit (≈ 60 stations)", 5.0, [0.0, 4.0, 1.0], "aanname", "V5"),
    ("Energiemetering, 10 fabrieken", 2.0, [0.0, 1.0, 1.0], "aanname", "V5"),
    ("Mensen en verandering: training, ambassadeurs, programma", 3.0, [2.0, 2.5, 1.5], "aanname", "V5 + stap 5"),
    ("OT-nulmeting en assetinventaris, 10 fabrieken", 0.0, [1.0, 0.0, 0.0], "aanname", "nieuw, stap 2/3"),
    ("Nulmeting OEE en batenmeting (Finance)", 0.0, [0.5, 0.0, 0.0], "aanname", "nieuw, stap 2"),
    ("MES-groepssjabloon en data-integratie", 0.0, [0.0, 2.0, 0.0], "aanname", "nieuw, stap 3"),
    ("Legacy-integratie: isoleren, read-only gateways (18 lijnen × € 0,15 mln)", 0.0, [0.0, 0.0, 2.7], "aanname", "nieuw, stap 3"),
    ("Security- en continuïteitstests per batch, privacytoets", 0.0, [0.5, 0.8, 0.5], "aanname", "nieuw, stap 2"),
]
INV_YEAR = [round(sum(r[2][i] for r in INVEST), 2) for i in range(3)] + [0.0, 0.0]

RUN = [  # (line, [2027..2031], origin)
    ("Platform, cloud en licenties", [2.0, 3.0, 3.0, 3.0, 3.0], "V5"),
    ("Data- en AI-team, OT-securitymonitoring (SOC)", [1.5, 2.0, 2.5, 2.5, 2.5], "V5"),
    ("Beheer hardware en modellen", [0.5, 1.0, 1.5, 1.5, 1.5], "V5"),
    ("Governance: RTE, value office, register", [0.3, 0.5, 0.5, 0.5, 0.5], "nieuw, stap 2"),
    ("Digital champions (0,5 fte per fabriek)", [0.2, 0.5, 0.5, 0.5, 0.5], "nieuw, stap 5"),
    ("Doorlopend leren (na het programma)", [0.0, 0.0, 0.0, 0.5, 0.5], "nieuw, stap 5"),
]
RUN_YEAR = [round(sum(r[1][i] for r in RUN), 2) for i in range(5)]


def compute(sellable=VERKOOPBAAR, oee_cap=CAPACITEIT, delay=0, cost_factor=1.0, horizon=5):
    full = dict(LEVERS)
    full = {k: v[0] for k, v in full.items()}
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

SENS = {
    "basis": compute(),
    "verkoopbaar_25": compute(sellable=0.25),
    "oee_2pt": compute(oee_cap=0.05 * 2 / 3),      # +2 instead of +3 OEE points -> ~3.3% capacity
    "vertraging_1jr": compute(delay=1, horizon=5),
    "kosten_plus_25": compute(cost_factor=1.25),
}
DOWNSIDE = compute(sellable=0.25, delay=1, cost_factor=1.15, horizon=8)

# Stop at gate 1 (end 2027): only tranche 1 spent; batch 1 keeps running.
b1_rr = (LEVERS["output"][0] + LEVERS["onderhoud"][0]) * 0.3 * STD
stop = dict(cash_2027=r(BASE["net"][0]), batch1_runrate=r(b1_rr), batch1_run=1.5,
            note="Bij stop na poort 1 is de maximale blootstelling tranche 1 plus runkosten 2027; batch 1 blijft draaien.")

out = dict(
    years=YEARS,
    levers_full={k: r(v[0]) for k, v in LEVERS.items()}, full_runrate=r(sum(v[0] for v in LEVERS.values())),
    usecase_runrate={"Voorspellend onderhoud": r(OUTPUT_SPLIT["Voorspellend onderhoud"] + LEVERS["onderhoud"][0]),
                     "Live OEE": OUTPUT_SPLIT["Live OEE"], "AI-kwaliteitscontrole": r(LEVERS["kwaliteit"][0]),
                     "AI-energieoptimalisatie": r(LEVERS["energie"][0])},
    coverage={k: [r(x, 3) for x in v] for k, v in COVERAGE.items()},
    lever_years=lever_years,
    invest_lines=[dict(line=a, v5=b, years=c, total=r(sum(c)), label=d, origin=e) for a, b, c, d, e in INVEST],
    invest_year=INV_YEAR[:3], invest_total=r(sum(INV_YEAR)),
    run_lines=[dict(line=a, years=b, origin=c) for a, b, c in RUN], run_year=RUN_YEAR,
    base={k: ([r(x) for x in v] if isinstance(v, list) else r(v)) for k, v in BASE.items()},
    pl=PL,
    sensitivity={k: dict(payback=r(v["payback"]), npv5=r(v["npv5"])) for k, v in SENS.items()},
    downside=dict(payback=r(DOWNSIDE["payback"]), npv5=r(DOWNSIDE["npv5"]), npv7=r(DOWNSIDE["npv7"]), cum=[r(x) for x in DOWNSIDE["cum"]],
                  desc="25% verkoopbaar, uitrol 1 jaar later, kosten +15%"),
    stop_gate1=stop,
)

if __name__ == "__main__":
    print(json.dumps(out, indent=1, ensure_ascii=False))
