# Consistency check for change round 2: canonical facts and sync files against model V7 and besluiten.json.
# Run: python3 tools/checks/check_round2.py [--exports]   (--exports also checks the PoV/deck HTML, phase 3)
import json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
M = json.load(open(os.path.join(ROOT, "sync", "model-v7.json"), encoding="utf-8"))
BES = json.load(open(os.path.join(ROOT, "sync", "besluiten.json"), encoding="utf-8"))["besluiten"]
nl = lambda x: f"{x:.1f}".replace(".", ",").replace("-", "−")
read = lambda p: open(os.path.join(ROOT, p), encoding="utf-8").read()
fails = []

def need(text, s, where):
    if s not in text:
        fails.append(f"{where}: missing '{s}'")

cf = read("sync/canonical-facts.md")
b = M["base"]
for s in [nl(M["invest_total"]), *(nl(x) for x in M["invest_year"]), nl(b["payback"]), nl(b["npv5"]), nl(M["npv7"]),
          nl(M["full_runrate"]), *(nl(x) for x in b["benefits"][:3]), nl(M["stop_gate1"]["exposure"]),
          nl(M["stop_gate1"]["security_baseline"]), nl(M["downside"]["payback"]), nl(M["downside"]["npv5"])]:
    need(cf, s, "canonical-facts")
for k, v in M["sensitivity"].items():
    if k != "basis":
        need(cf, nl(v["npv5"]), f"canonical-facts sens {k}")
tr = f"{nl(M['invest_year'][0])} / {nl(M['invest_year'][1])} / {nl(M['invest_year'][2])}"
for p in ["sync/04b-buca-v6-v7-bridge.md", "sync/besluiten.json"]:
    need(read(p), tr, p)
need(read("sync/02-governance-risk.md"), nl(M["invest_year"][1]), "02 gate table tranche 2")
need(read("sync/02-governance-risk.md"), nl(M["invest_year"][2]), "02 gate table tranche 3")
# superseded round-1 values must not appear in round-2 sync files outside explicit V6/round-1 comparisons
for p in ["sync/01-roadmap.md", "sync/03-architecture.md", "sync/05-people-talent.md", "sync/canonical-facts.md"]:
    t = read(p).split("## R1.")[0]
    for bad in ["€ 48 mln", "15 / 23 / 10", "3,4 jaar", "Bewijzen & leren ·"]:
        if bad in t:
            fails.append(f"{p}: superseded value '{bad}'")
# the same AI autonomy table in 02 and 03
def rows(t, start):
    i = t.index(start); return [l.split("|")[1].strip() for l in t[i:].splitlines() if l.startswith("| ") and "AI action" not in l][:6]
if rows(read("sync/02-governance-risk.md"), "| AI action | Category now |") != rows(read("sync/03-architecture.md"), "| AI action | Category now |"):
    fails.append("AI autonomy table differs between 02 and 03")

if "--exports" in sys.argv:
    texts = {p: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", read(p))) for p in ["exports/buderus-point-of-view.html", "exports/buderus-board-deck.html",
                                                                            "deliverables/business-case/v7-business-case-board.html"]}
    for p, t in texts.items():
        for d in BES:
            need(t, d["tekst"], f"{p} decision {d['titel']}")
        for s in [nl(M["invest_total"]), tr.replace(" / ", " / "), nl(b["payback"]), nl(b["npv5"])]:
            need(t, s, p)
        for bad in ["€ 48 mln", "15 / 23 / 10", "terugverdiend in 3,4 jaar", "3,4 jaar (voorjaar 2030)", "3,9 jaar (eind 2030)", "RACI", "TBD", "{Firm}", "{date}", "open voor de groep", "Open voor de groep",
                    "bouwomgeving", "de groep overweegt", "XXX", "TODO", "lorem", "−41%", "−28%"]:
            if bad in t:
                fails.append(f"{p}: forbidden '{bad}'")
        if re.search(r"\b(EDM|APO|BAI|DSS|MEA)\d\d\b(?!\))", t):
            for mt in re.finditer(r".{40}\b(EDM|APO|BAI|DSS|MEA)\d\d\b(?!\)).{10}", t):
                fails.append(f"{p}: COBIT code without name: …{mt.group(0)}…")
                break

print("OK: all checks passed" if not fails else "\n".join(["FAIL"] + fails))
sys.exit(1 if fails else 0)
