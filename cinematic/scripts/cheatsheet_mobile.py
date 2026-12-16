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
    more = f"<details><summary>Full notes</summary><p>{html.escape(notes)}</p></details>" if notes and notes.strip() != say.strip() else ""
    cards.append(f"""<article class=card{f' id={anchor}' if anchor else ''}>
<div class=meta><span class=ppt>PPT {i}</span>{tags}</div>
<img src="{img(slide)}" alt="{html.escape(name)}" loading=lazy>
<p class=say>{html.escape(say)}</p>{more}</article>""")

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
out = APP / "presenter/presenter-cheatsheet-mobile.html"
out.write_text(page)
print("written", out, round(len(page) / 1024), "kB")
