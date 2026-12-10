# Phase 0: export the figures the film and keynote need.
# Runs the business case model (deliverables/business-case/model_v7.py, BC V7) and copies the five decisions
# (sync/besluiten.json, English text) and the round-4 board deck titles (exports/buderus-board-deck.html).
# Nothing in sync/, exports/ or deliverables/ is written. Output:
#   cinematic/src/data/buca.json       series and figures from the model (the app reads only this for numbers)
#   cinematic/src/data/decisions.json  the five decisions, word for word (title_en, text_en)
#   cinematic/review/deck-ref.json     slide titles of the board deck, used by the mirror check in phase 5
# Run: python3 cinematic/scripts/export_data.py
import json, runpy, pathlib, re, html

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "cinematic"
MODEL = ROOT / "deliverables/business-case/model_v7.py"

m = runpy.run_path(str(MODEL))          # executes the model; __name__ != "__main__", so nothing is printed
d = m["out"]
assert d["version"] == "V7"

# cross-check against the stored model output in sync/ (read-only): the export must equal it
stored = json.loads((ROOT / "sync/model-v7.json").read_text())
for k in ("invest_year", "invest_total", "full_runrate", "usecase_runrate", "base", "sensitivity", "downside", "stop_gate1"):
    assert json.dumps(d[k], sort_keys=True) == json.dumps(stored[k], sort_keys=True), f"model output differs from sync/model-v7.json: {k}"

SEG, SEG_UNIT = m["SEG"], m["SEG_UNIT"]
std, xp, plants = SEG["line_std"]["n"], SEG["line_xp"]["n"], SEG["idmz_plant"]["n"]
b1_lines = round(m["seg_lines"][0] / SEG_UNIT["line_std"])
b2_lines = round(m["seg_lines"][1] / SEG_UNIT["line_std"])
b1_plants = round(m["seg_edge"][0] / SEG_UNIT["edge_plant"])
b2_plants = round(m["seg_edge"][1] / SEG_UNIT["edge_plant"])
UC_EN = {"Voorspellend onderhoud": "Predictive maintenance", "Live OEE": "Live OEE per line",
         "AI-kwaliteitscontrole": "AI quality inspection", "AI-energieoptimalisatie": "AI energy optimisation"}
SENS_EN = {"basis": "Base case", "voorzichtig": "Cautious (OEE +3, 50%)", "verkoopbaar_25": "25% instead of 60% sellable",
           "verkoopbaar_0": "0% sellable", "vertraging_1jr": "Rollout 1 year later", "oee_3pt": "OEE +3 instead of +5 points",
           "kosten_plus_25": "Costs +25%"}

buca = dict(
    _source="deliverables/business-case/model_v7.py (BC V7), run by cinematic/scripts/export_data.py; equal to sync/model-v7.json",
    version=d["version"], years=d["years"], wacc=m["WACC"],
    structure=dict(plants=plants, lines=std + xp, std_lines=std, legacy_lines=xp,
                   batch1=dict(plants=b1_plants, lines=b1_lines, live="Q3 2027"),
                   next=dict(plants=b2_plants, lines=b2_lines, live="Q2–Q4 2028"),
                   legacy=dict(lines=xp, live="Q2–Q4 2029")),
    invest_year=d["invest_year"], invest_total=d["invest_total"],
    run_year=d["run_year"], benefits=d["base"]["benefits"], net=d["base"]["net"], cum=d["base"]["cum"],
    payback=d["base"]["payback"], npv3=d["base"]["npv3"], npv5=d["base"]["npv5"], npv7=d["npv7"],
    full_runrate=d["full_runrate"], levers_full=d["levers_full"],
    usecases=[dict(name=UC_EN[k], value=v) for k, v in d["usecase_runrate"].items()],
    oee=dict(base=d["oee"]["base"], target=d["oee"]["target"], capacity=d["oee"]["capacity"]),
    sellable=m["VERKOOPBAAR"], margin=m["MARGE"],
    pdm_split=dict(maintenance=d["levers_full"]["onderhoud"], margin=round(d["usecase_runrate"]["Voorspellend onderhoud"] - d["levers_full"]["onderhoud"], 1)),
    sensitivity=[dict(key=k, name=SENS_EN[k], payback=v["payback"], npv5=v["npv5"]) for k, v in d["sensitivity"].items()],
    downside=dict(payback=d["downside"]["payback"], npv5=d["downside"]["npv5"], cum=d["downside"]["cum"],
                  name="25% sellable, rollout 1 year later, costs +15%"),
    base8=dict(cum=[round(x, 1) for x in m["SENS"]["basis"]["cum"]]),
    stop_gate1=d["stop_gate1"],
    gates=[dict(gate=g["gate"].replace("Poort", "Gate"), amount=g["amount"]) for g in d["gates"]],
    peak_exposure=min(d["base"]["cum"]),
)
(OUT / "src/data").mkdir(parents=True, exist_ok=True)
(OUT / "src/data/buca.json").write_text(json.dumps(buca, indent=1, ensure_ascii=False) + "\n")

dec = json.loads((ROOT / "sync/besluiten.json").read_text())["besluiten"]
(OUT / "src/data/decisions.json").write_text(json.dumps(
    dict(_source="sync/besluiten.json (title_en, text_en), word for word",
         decisions=[dict(title=b["title_en"], text=b["text_en"]) for b in dec]), indent=1, ensure_ascii=False) + "\n")

# board deck titles (round 4, English) for the mirror check
deck = (ROOT / "exports/buderus-board-deck.html").read_text()
titles = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t))).strip() for t in re.findall(r"<h1[^>]*>(.*?)</h1>", deck, re.S)]
(OUT / "review").mkdir(exist_ok=True)
(OUT / "review/deck-ref.json").write_text(json.dumps(dict(_source="exports/buderus-board-deck.html (round 4)", titles=titles), indent=1, ensure_ascii=False) + "\n")
print("buca.json, decisions.json, deck-ref.json written;", len(titles), "deck titles")

# risk matrix (deck appendix A4 = PoV appendix F), read as a literal from exports/src/common.py without running it
import ast
src = (ROOT / "exports/src/common.py").read_text()
node = next(n for n in ast.parse(src).body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "RISKS")
risks = [dict(n=a, name=b, likelihood=c, impact=d, measure=e, cobit=f, codes=re.findall(r"\(([A-Z]{3}\d{2})\)", f), objectives=[x.strip() for x in re.findall(r"([^,(]+)\s\([A-Z]{3}\d{2}\)", f)])
         for a, b, c, d, e, f in ast.literal_eval(node.value)]
(OUT / "src/data/risks.json").write_text(json.dumps(
    dict(_source="exports/src/common.py RISKS (deck appendix A4, PoV appendix F); likelihood and impact are the group's assessment before measures",
         risks=risks), indent=1, ensure_ascii=False) + "\n")
print("risks.json written;", len(risks), "risks")
