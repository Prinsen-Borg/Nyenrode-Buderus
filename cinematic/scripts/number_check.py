# Phase 5 number check: every figure on screen against the model (buca.json, from model V7),
# sync/canonical-facts.md and the round-4 board deck. Reads review/rendered-text.json (written by verify.cjs),
# writes review/number-check.md. Exit code 1 if a figure is unmatched or a mirror check fails.
import json, re, sys, pathlib, html as H

ROOT = pathlib.Path(__file__).resolve().parents[2]
APP = ROOT / "cinematic"
R = json.loads((APP / "review/rendered-text.json").read_text())
B = json.loads((APP / "src/data/buca.json").read_text())
DEC = json.loads((APP / "src/data/decisions.json").read_text())["decisions"]
BES = json.loads((ROOT / "sync/besluiten.json").read_text())["besluiten"]
DECK = json.loads((APP / "review/deck-ref.json").read_text())["titles"]
CF = (ROOT / "sync/canonical-facts.md").read_text()
deck_html = (ROOT / "exports/buderus-board-deck.html").read_text()
deck_text = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", " ", deck_html, flags=re.S))))

def nums_in(obj, acc):
    if isinstance(obj, bool): return
    if isinstance(obj, (int, float)): acc.add(round(float(obj), 1)); acc.add(round(abs(float(obj)), 1)); acc.add(round(float(obj) * 100, 1)); return
    if isinstance(obj, dict): [nums_in(v, acc) for v in obj.values()]
    if isinstance(obj, list): [nums_in(v, acc) for v in obj]
MODEL = set(); nums_in(B, MODEL)
num_re = r"\d+(?:[.,]\d+)?"
CFN = {round(float(x.replace(".", "").replace(",", ".")) if re.match(r"^\d{1,3}(\.\d{3})+$", x) else float(x.replace(",", ".")), 1) for x in re.findall(num_re, CF)}
DECKN = {round(float(x.replace(",", "")), 1) for x in re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", deck_text)}

FIG = re.compile(r"(−|-)?€\s?(\d+(?:\.\d+)?)m|(\d+(?:\.\d+)?)\s?(?:years|yrs)|(\d+(?:\.\d+)?)%|(?<![\w.])(\d+(?:\.\d+)?)(?![\w.%])")
IGNORE_INT = set(range(0, 11)) | set(range(2026, 2035)) | {16, 24, 72}
HOLD = {4, 10, 16, 22, 27, 35, 44, 55, 61, 67, 72, 77, 89}   # film moments after every count-up has settled

rows, unmatched = [], []
for st in R["steps"]:
    if st["scene"] == "film" and st["step"] not in HOLD: continue
    where = f'{st["scene"]}' + (f' t={st["step"]}s' if st["scene"] == "film" else f' build {st["step"]}')
    for t in st["items"]:
        for m in FIG.finditer(t):
            g = m.groups()
            if g[1]: v, kind = float(g[1]), "€m"
            elif g[2]: v, kind = float(g[2]), "years"
            elif g[3]: v, kind = float(g[3]), "%"
            else:
                v, kind = float(g[4]), "n"
                if v in IGNORE_INT or re.search(r"\b(Q\d|Level|level|Gate|gate|Plant|tranche|batch|Batch|Decision|appendix|A\d|B\d)\s?$", t[:m.start()]): continue
                if re.search(rf"\b{re.escape(g[4])}\s?/\s?10\b", t) or re.search(rf"^\s*{re.escape(g[4])}\s*$", t): continue
            v = round(v, 1)
            src = [n for n, S in (("model", MODEL), ("canonical facts", CFN), ("deck", DECKN)) if v in S]
            rows.append((where, m.group(0).strip(), kind, ", ".join(src) or "UNMATCHED", t[:70]))
            if not src: unmatched.append(rows[-1])

# key figures: rendered = model = canonical facts (Dutch notation in the facts file)
def cf_has(x): return f"{x:.1f}".replace(".", ",") in CF
KEY = [("Investment", B["invest_total"]), ("Tranche 1", B["invest_year"][0]), ("Tranche 2", B["invest_year"][1]), ("Tranche 3", B["invest_year"][2]),
       ("Payback (years)", B["payback"]), ("NPV 5 years", B["npv5"]), ("Benefits per year from 2030", B["full_runrate"]),
       ("Deepest cumulative position", B["peak_exposure"]), ("Cumulative 2031", B["cum"][4]), ("Predictive maintenance", B["usecases"][0]["value"]),
       ("Live OEE", B["usecases"][1]["value"]), ("AI quality", B["usecases"][2]["value"]), ("AI energy", B["usecases"][3]["value"]),
       ("Downside payback", B["downside"]["payback"]), ("Stop at gate 1 exposure", B["stop_gate1"]["exposure"]), ("Security baseline", B["stop_gate1"]["security_baseline"])]
alltext = " ".join(" ".join(s["items"]) for s in R["steps"])
key_rows = []
for name, v in KEY:
    shown = (f"{abs(v):.1f}" in alltext)
    src = "canonical facts" if cf_has(abs(v)) else ("deck (derived from the V7 cash flow)" if round(abs(v), 1) in DECKN else "NO")
    key_rows.append((name, f"{v:.1f}", src, "yes" if shown else "not shown"))

# mirror checks
slides = {s["num"]: s for s in R["steps"] if s["scene"].startswith("slide")}
DELIBERATE = {1}
mirror = []
for n in range(1, 11):
    hd = (slides.get(n) or {}).get("headline", "")
    ok = hd.strip() == DECK[n].strip()
    # slide 1 was re-written on request (15 Dec 2026) as the elevator pitch; it no longer mirrors the deck on purpose
    mirror.append((n, "yes" if ok else ("by request" if n in DELIBERATE else "NO"), hd[:90]))
end_items = next(s["items"] for s in R["steps"] if s["scene"] == "end")
dec_ok = [(d["title"], d["text"] in end_items and d["title"] in end_items, d["text"] == b["text_en"] and d["title"] == b["title_en"]) for d, b in zip(DEC, BES)]

fail = bool(unmatched) or any(r[1] == "NO" for r in mirror) or not all(a and b for _, a, b in dec_ok) or any(r[2] == "NO" for r in key_rows)
md = ["# Number check", "",
      "Generated by `scripts/number_check.py` from the rendered text of every build step (`review/rendered-text.json`, written by `scripts/verify.cjs` on the single-file build).",
      "Sources: model V7 via `src/data/buca.json`, `sync/canonical-facts.md`, `exports/buderus-board-deck.html` (round 4).", "",
      f"**Result: {'FAIL' if fail else 'PASS'}.** {len(rows)} figures checked, {len(unmatched)} unmatched.", "",
      "## Key figures: model = canonical facts = on screen", "", "| Figure | Model V7 | Also in | On screen |", "|---|---|---|---|"]
md += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in key_rows]
md += ["", "## Keynote headlines = board deck titles (word for word)", "", "| Slide | Equal | Headline |", "|---|---|---|"]
md += [f"| {n} | {ok} | {h} |" for n, ok, h in mirror]
md += ["", "## Five decisions", "", "| Decision | On the end card, word for word | Equal to sync/besluiten.json |", "|---|---|---|"]
md += [f"| {t} | {'yes' if a else 'NO'} | {'yes' if b else 'NO'} |" for t, a, b in dec_ok]
md += ["", "## Unmatched figures", ""] + ([f"- {w}: `{f}` in “{t}”" for w, f, k, s, t in unmatched] or ["None."])
md += ["", "## All figures on screen", "", "| Where | Figure | Matched in | Text |", "|---|---|---|---|"]
md += [f"| {w} | {f} | {s} | {t.replace('|', '/')} |" for w, f, k, s, t in rows]
(APP / "review/number-check.md").write_text("\n".join(md) + "\n")
print("number check:", "FAIL" if fail else "PASS", len(rows), "figures,", len(unmatched), "unmatched")
for u in unmatched[:30]: print("  ", u)
for r in mirror:
    if r[1] == "NO": print("  mirror", r)
for r in key_rows:
    if r[2] == "NO" or r[3] != "yes": print("  key", r)
sys.exit(1 if fail else 0)
