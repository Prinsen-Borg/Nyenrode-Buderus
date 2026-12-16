"""Mobile presenter cheat sheet that follows fallback/keynote-small.pptx slide by slide.
Run: python3 scripts/cheatsheet_mobile.py  -> presenter/presenter-cheatsheet-mobile.html (one self-contained file).
Pictures and notes come from the PowerPoint; the one-liners and the Q&A come from scripts/cheatsheet.py."""
import base64, html, io, pathlib, runpy
from pptx import Presentation
from PIL import Image
APP = pathlib.Path(__file__).resolve().parents[1]
C = runpy.run_path(str(APP / "scripts/cheatsheet.py"))
SAY = {n: s for n, _, _, s in C["slides"]}
D = C["D"]
prs = Presentation(str(APP / "fallback/keynote-small.pptx"))

# pptx slide -> (deck slide or key, picture label, one-liner; None = use the line of the deck slide)
PLAN = [
    ("film", "Title", "Play film-1080p.mp4 first (1:00, stay silent), or skip it and open with the pitch."),
    (1, "", None), (2, "", None), (3, "", None), (4, "", None), (5, "", None),
    (6, "1 of 3 · the ten risks", "Ten risks in one picture; five have a high impact. Risk 1, a cyber attack across the IT/OT boundary, sits top right."),
    (6, "2 of 3 · risk 1 per batch", "Follow risk 1: high/high today. The 2027 baseline takes every plant out of high/high; low/medium by end 2029."),
    (6, "3 of 3 · bridge", "So this is what architecture and org design must solve for. The next two slides answer it."),
    (7, "1 of 2 · as-is", "First what must be fixed: flat networks, supplier tunnels, XP lines, CSV exports and a stand-alone pilot sandbox."),
    (7, "2 of 2 · target", "Machine control stays local. Only data crosses, through the OT-DMZ, to one group platform."),
    (8, "1 of 2 · build, buy, borrow", None),
    (8, "2 of 2 · org chart", "Central: the CIO with the release train, the data and AI team, platform teams and the Architecture & Security Board; the CISO can block. Local: the plant manager has go/no-go, with a champion, maintenance and operators, and an OT engineer."),
    (9, "1 of 3 · roadmap", None),
    (9, "2 of 3 · governance", "Who steers: the Board decides at each gate, the Steering Group advises monthly, the CISO and the plant manager can stop."),
    (9, "3 of 3 · SAFe", "The same in SAFe terms: portfolio, release train, teams. Planning every quarter is our assumption."),
    (10, "", None),
    ("end", "End card", "The five decisions in full. Leave this up during Q&A."),
] + [(f"B{i}", "Backup", "") for i in range(1, 8)]
assert len(PLAN) == len(prs.slides)


# Extra lines per PowerPoint slide for an audience that starts from zero. Every figure here also stands in the speaker notes (checked below).
EXTRA = {
 1: ["Play film-1080p.mp4 first (1:00, stay silent), or skip it and start here.",
     "Buderus is a fictional maker of heat pumps and boilers with ten plants. We speak as the CIO to the Executive Board.",
     "One pilot in one plant showed that sensor data can predict breakdowns. The question today: how do we scale that safely to every plant?",
     "Two words you will hear: IT is the office systems; OT is the technology that runs the machines on the factory floor."],
 2: ["Why now: the heat-pump market is turning after the dip since 2023 and competitors add capacity and cut prices. This is a dramatised scenario; the case is fictional.",
     "What: four innovations from the pilot. Predictive maintenance, live OEE (how efficiently a line runs, in real time), AI quality inspection and AI energy optimisation.",
     "Why it matters: a heat pump only gets cheaper to buy if it is cheaper to build and to serve. Fewer breakdowns, more units per line, less scrap, less energy.",
     "How: one digital foundation for the whole group; each plant applies it within its own safety limits; we scale only after proof."],
 3: ["We ask for €55.3m in three tranches. Only the first, €21.1m, is released today.",
     "In return: €57.8m of benefits a year from 2030. These are our assumptions, not pilot results.",
     "The money comes back in 2.9 years. By end 2029, 120 production lines in 10 plants are connected.",
     "The bottleneck is not the AI model. It is the boundary between office IT and the machines. That is what the five decisions are about."],
 4: ["Read the curve left to right: we invest first, so cash goes down to −€30.6m in 2028, then turns positive in 2029.",
     "Where the benefit comes from: lines run better (OEE from 65% to 70%), which gives 7.7% more capacity.",
     "We assume 60% of that extra output is actually sold. That is €43.4m of the €57.8m; the rest is lower maintenance, scrap and energy cost.",
     "So Sales decides the case: if only 25% is sold, payback is 4.5 years instead of 2.9."],
 5: ["Each bar is one innovation and what it brings per year at full rollout.",
     "Predictive maintenance: sensors warn before a machine fails, so fewer unplanned stops. Live OEE: a screen per line that shows where time is lost.",
     "These two carry the case and go live first, in Q3 2027. Quality inspection follows in 2028, energy optimisation in 2029.",
     "On the right, the three Gartner 2026 trends we use, and only these three. AI advises; it never controls a machine."],
 6: ["A gate is a checkpoint: the next tranche of money is released only if the previous step is proven.",
     "Three tests at each gate. Value: Finance and Sales confirm the benefit. Risk: the CISO and OT confirm nothing was broken. Readiness: the plant manager confirms the plant is ready.",
     "The Steering Group advises and the Board decides: continue, adjust, scale up or stop.",
     "Two people can always say no: the plant manager for the own plant, and the CISO (head of security) for risk."],
 7: ["This is a risk matrix: further right is more likely, higher up is more damage. Each dot is one of our ten programme risks.",
     "The legend names them. Five sit in the top row: high impact if they happen.",
     "Risk 1 is the one to watch: a cyber attack that crosses from the office network to the machines."],
 8: ["We follow risk 1 through time, for three groups of plants: batch 1, the next seven plants, and the 18 old lines that still run Windows XP.",
     "Today all three are high likelihood and high impact.",
     "In 2027 every plant gets the security baseline: monitoring, a guarded zone between office and machines (the OT-DMZ) and one controlled entry for suppliers.",
     "By end 2029 the risk is low likelihood and medium impact everywhere."],
 9: ["The risks tell us what the next two slides must solve.",
     "Architecture, on the left: separate office IT from the machines, one door for suppliers, isolate the XP lines, always a tested way back.",
     "Organisation, on the right: skills in every plant, enough OT engineers in 2027, a named owner for every euro of benefit.",
     "The red numbers point back to the risks in the matrix. NIS2 is the EU cyber law that makes the board accountable."],
 10: ["Before the target, the starting point: five things that block scaling today.",
      "Office and machines share one flat network. Suppliers come in through their own remote tunnels. 18 lines run on Windows XP and cannot be patched.",
      "Data moves by manual CSV exports, and the pilot runs in its own stand-alone sandbox.",
      "On the right of each row is the fix. That is the architecture on the next picture."],
 11: ["Read it bottom up. At the bottom the machines and their control systems: they stay local, so production keeps running if the link fails.",
      "In the middle the OT-DMZ: a guarded zone in every plant, the only bridge between machines and the rest.",
      "At the top one data and AI platform for the whole group. Only data goes up; nothing reaches the machines without being signed, tested and reversible.",
      "This is the hybrid choice. Cloud-only fails on continuity; every plant on its own fails on scale."],
 12: ["How we get the skills. Build ourselves what touches the machines: IT/OT integration, OT security, data engineering.",
      "Buy what is standard: the platform, cloud and edge hardware, sensors. Borrow scarce AI specialists, with mandatory knowledge transfer.",
      "A central team serves all plants, and every plant gets a digital champion who carries adoption on the floor.",
      "Training runs per year: 2027 OT engineers on the baseline, 2028 per batch, 2029 embedded in HR."],
 13: ["The org chart, top half central, bottom half in each plant.",
      "Central: the CIO leads the delivery organisation (the release train), the data and AI team, the platform teams and the Architecture & Security Board.",
      "The CISO stands apart in red: independent, and able to block.",
      "Local: the plant manager keeps the go/no-go. The champion and the OT engineer work daily with the central teams; the dotted lines show that."],
 14: ["The roadmap, 2027 to 2029. First the security baseline in all ten plants in 2027.",
      "Batch 1 is the pilot plant plus two more, live in Q3 2027.",
      "Gate 1, December 2027, releases €24.4m for the next seven plants. Gate 2, December 2028, releases €9.8m for the 18 legacy lines.",
      "At each gate the Board can continue, adjust, scale up or stop."],
 15: ["Who decides what, in five layers.",
      "The Executive Board funds and releases each tranche at a gate. The Steering Group, chaired by the COO, meets monthly and advises.",
      "The CISO, the Architecture & Security Board and Finance can stop or correct. The release train delivers.",
      "The plant manager gives a go/no-go before every change. Escalation runs plant, Steering Group, Board."],
 16: ["Management chose SAFe, a standard way to run large agile programmes. This is the same governance in those terms.",
      "Portfolio: the Board and Steering Group fund the tranches. Release train: one delivery organisation, Digital Operations. Teams: one per use case, plus platform teams.",
      "The rhythm: planning with all teams every quarter. That rhythm is our assumption."],
 17: ["The ask. Five decisions: architecture, governance, funding, risk limits and people.",
      "Today the Board releases tranche 1, €21.1m.",
      "January: the Steering Group starts, with Sales in it. February: the platform choice and the central supplier entry go live.",
      "March: the first planning round and the go/no-go for batch 1."],
 18: ["Read the five decisions out once, slowly; this is what the Board votes on.",
      "Then open for questions. The slides after this one are backups; jump to them only when asked."],
}

def img(slide):
    pic = [sh for sh in slide.shapes if hasattr(sh, "image")][0]
    im = Image.open(io.BytesIO(pic.image.blob)).convert("RGB").resize((800, 450), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=62, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

def clock(sec): return f"{sec // 60}:{sec % 60:02d}"
cards, seen = [], set()
for i, (slide, (key, lab, say)) in enumerate(zip(prs.slides, PLAN), 1):
    notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
    if isinstance(key, int):
        name, t = f"Slide {key}", clock(60 + (key - 1) * 72)
        first = key not in seen; seen.add(key)
        say = say or SAY[key]
        anchor = f"s{key}" if first else ""
        tags = f"<span class=tag>{name}{' · ' + lab if lab else ''}</span>" + (f"<span class=time>from {t}</span>" if first else "")
    elif key == "film":
        name, anchor, tags = "Title", "s0", "<span class=tag>Title · film</span><span class=time>0:00</span>"
    elif key == "end":
        name, anchor, tags = "End card", "end", "<span class=tag>End card · five decisions</span><span class=time>13:00</span>"
    else:
        name, anchor = key, ("bk" if key == "B1" else "")
        say = notes.split(". ")[0].rstrip(".") + "." if len(notes) < 260 else "Use the picture; the detail per risk is in the notes below."
        tags = f"<span class=tag>Backup {key}</span>"
    ex = EXTRA.get(i, [])
    if ex: say = ex[0]; ex = ex[1:]
    lines = "".join(f"<li>{html.escape(x)}</li>" for x in ex)
    lines = f"<ul class=lines>{lines}</ul>" if lines else ""
    more = f"<details><summary>Full notes</summary><p>{html.escape(notes)}</p></details>" if notes and notes.strip() != say.strip() else ""
    cards.append(f"""<article class=card{f' id={anchor}' if anchor else ''}>
<div class=meta><span class=ppt>PPT {i}</span>{tags}</div>
<img src="{img(slide)}" alt="{html.escape(name)}" loading=lazy>
<p class=say>{html.escape(say)}</p>{lines}{more}</article>""")

qa = "".join(f"<details class=q><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in C["qa"])
m = C["m"]
nums = [(m(D["invest_total"]), "investment, three tranches"), (m(D["invest_year"][0]), "tranche 1, today"), (m(D["full_runrate"]), "benefits a year from 2030"),
        (f"{D['payback']:.1f} yrs", f"payback at {round(D['sellable'] * 100)}% sold"), (m(D["npv5"]) if "npv5" in D else "", "NPV, five years")]
nums = "".join(f"<div><b>{v}</b><span>{l}</span></div>" for v, l in nums if v)
nav = "".join(f"<a href=#s{n}>{n}</a>" for n in range(1, 11)) + "<a href=#end>End</a><a href=#qa>Q&amp;A</a><a href=#bk>Backup</a>"

page = f"""<!doctype html><html lang=en><head><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Buderus PoV · presenter cheat sheet (mobile)</title>
<style>
:root {{ --bg:#f4f4f4; --card:#fff; --ink:#161616; --mut:#525252; --line:#e0e0e0; --acc:#0f62fe; --chip:#e8e8e8; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#0b0b0b; --card:#1c1c1c; --ink:#f4f4f4; --mut:#a8a8a8; --line:#393939; --acc:#78a9ff; --chip:#2a2a2a; }} }}
* {{ box-sizing:border-box; }}
html {{ scroll-behavior:smooth; scroll-padding-top:64px; -webkit-text-size-adjust:100%; }}
body {{ margin:0; background:var(--bg); color:var(--ink); font:17px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }}
main {{ max-width:560px; margin:0 auto; padding:12px 14px calc(40px + env(safe-area-inset-bottom)); }}
nav {{ position:sticky; top:0; z-index:5; background:var(--bg); border-bottom:1px solid var(--line); display:flex; gap:6px; overflow-x:auto; padding:10px 14px; scrollbar-width:none; }}
nav::-webkit-scrollbar {{ display:none; }}
nav a {{ flex:none; min-width:40px; height:40px; padding:0 12px; display:grid; place-items:center; border-radius:20px; background:var(--chip); color:var(--ink); text-decoration:none; font-weight:600; font-size:15px; }}
h1 {{ font-size:22px; line-height:1.2; margin:10px 0 4px; text-wrap:balance; }}
h2 {{ font-size:13px; letter-spacing:.06em; text-transform:uppercase; color:var(--mut); margin:26px 0 10px; }}
.sub {{ color:var(--mut); font-size:14px; margin:0 0 14px; }}
.nums {{ display:grid; grid-template-columns:1fr 1fr; gap:8px; }}
.nums div {{ background:var(--card); border:1px solid var(--line); border-radius:10px; padding:10px 12px; }}
.nums b {{ display:block; font-size:21px; font-variant-numeric:tabular-nums; }}
.nums span {{ display:block; font-size:13px; line-height:1.3; color:var(--mut); }}
.note {{ font-size:13px; color:var(--mut); margin:8px 2px 0; }}
.card {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:12px; margin:0 0 14px; }}
.meta {{ display:flex; flex-wrap:wrap; align-items:center; gap:6px 8px; margin-bottom:8px; font-size:13px; }}
.ppt {{ background:var(--acc); color:var(--bg); font-weight:700; border-radius:6px; padding:2px 8px; font-variant-numeric:tabular-nums; }}
.tag {{ font-weight:600; }}
.time {{ margin-left:auto; color:var(--mut); font-variant-numeric:tabular-nums; }}
img {{ display:block; width:100%; height:auto; aspect-ratio:16/9; border-radius:6px; background:#000; }}
.say {{ font-size:18px; line-height:1.4; margin:10px 2px 4px; }}
.lines {{ margin:6px 2px 4px; padding-left:20px; font-size:16px; line-height:1.45; }}
.lines li {{ margin:0 0 7px; }}
details {{ margin-top:6px; border-top:1px solid var(--line); }}
summary {{ cursor:pointer; padding:10px 2px; min-height:44px; color:var(--acc); font-size:15px; font-weight:600; }}
details p {{ margin:0 2px 8px; font-size:15px; color:var(--ink); white-space:pre-line; }}
.q {{ background:var(--card); border:1px solid var(--line); border-radius:10px; margin:0 0 8px; padding:0 12px; }}
.q summary {{ color:var(--ink); }}
</style></head><body>
<nav aria-label="Jump to slide">{nav}</nav>
<main>
<h1>Buderus PoV · presenter cheat sheet</h1>
<p class=sub>Follows the PowerPoint fallback (keynote-small.pptx), slide by slide. 15 minutes: about 70 seconds per deck slide, end card at 13:00.</p>
<h2>Numbers to remember</h2>
<div class=nums>{nums}</div>
<p class=note>All figures are assumptions from the model, not pilot results. The case gives no pilot figures.</p>
<h2>Slide by slide</h2>
{"".join(cards[:18])}
<h2 id=qa>Likely questions</h2>
{qa}
<h2>Backups for Q&amp;A</h2>
{"".join(cards[18:])}
</main></body></html>"""
import re
ALLNOTES = " ".join(sl.notes_slide.notes_text_frame.text for sl in prs.slides if sl.has_notes_slide) + " " + " ".join(x[3] for x in C["slides"])
for k, ls in EXTRA.items():
    for f in re.findall(r"−?€[\d.]+m|\d+(?:\.\d+)?%|\d\.\d years", " ".join(ls)):
        assert f in ALLNOTES, (k, f)
out = APP / "presenter/presenter-cheatsheet-mobile.html"
out.write_text(page)
print("written", out, round(len(page) / 1024), "kB")
