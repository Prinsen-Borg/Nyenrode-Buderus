# Round 4 (English, no speaker notes). Builds exports/buderus-board-deck-google.pptx: the board deck (title slide, 10 slides, appendices A1–A6)
# as native PowerPoint content (text boxes, tables, shapes; no text in images), for upload to Google Drive with conversion to Google Slides.
# Titles and subtitles come from build_deck.py and the data from common.py (same model, same decisions). Run: python3 exports/src/build_google_pptx.py
import html as htmlmod
import os
import re
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

SRC = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SRC)
# Take the slide titles and shared values from build_deck.py without rendering it.
code = open(os.path.join(SRC, "build_deck.py"), encoding="utf-8").read()
code = code[:code.index('html = f"""<!doctype html>')]
NS = {"__file__": os.path.join(SRC, "build_deck.py"), "__name__": "deck_src"}
exec(compile(code, "build_deck.py", "exec"), NS)
SL, D, B, S, m = NS["SL"], NS["D"], NS["B"], NS["S"], NS["m"]
from common import (DECISIONS, EXPOSURE, EXPOSURE_COLS, ROADMAP_CELLS, ROADMAP_YEARS, roadmap_funding, GANTT, GANTT_MILESTONES,  # noqa: E402
                    SAFE_LINE, ARCH_COMPARE, SOURCES, RISKS, AI_ROWS, BASIS, GATES, UC, GLOSSARY, EXPORTS)
SLD = {s_['n']: s_ for s_ in SL}

FONT = "IBM Plex Sans"
INK = RGBColor(0x16, 0x16, 0x16)
GRAY = RGBColor(0x52, 0x52, 0x52)
HELP = RGBColor(0x6F, 0x6F, 0x6F)
BLUE = RGBColor(0x0F, 0x62, 0xFE)
BLUE80 = RGBColor(0x00, 0x2D, 0x9C)
BLUE70 = RGBColor(0x00, 0x43, 0xCE)
BLUE20 = RGBColor(0xA6, 0xC8, 0xFF)
LAYER = RGBColor(0xF4, 0xF4, 0xF4)
LAYER2 = RGBColor(0xE8, 0xE8, 0xE8)
BLUE10 = RGBColor(0xED, 0xF5, 0xFF)
FLAGBG = RGBColor(0xFC, 0xF4, 0xD6)
FLAG = RGBColor(0x8E, 0x6A, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RISK = {"high": RGBColor(0xFF, 0xF1, 0xF1), "medium": RGBColor(0xFC, 0xF4, 0xD6), "low": RGBColor(0xDE, 0xFB, 0xE6)}
FOOT = "Buderus · CIO Point of View · Executive Board, 16 December 2026 · Case 3, Group 3"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
L, R_, W = 0.55, 0.55, 13.333 - 1.1
IY, ST, LV = D["invest_year"], D["stop_gate1"], D["levers_full"]
OEE_T, OEE_B = round(D["oee"]["target"] * 100), round(D["oee"]["base"] * 100)
INV = f"€{m(D['invest_total'])}m"
yrs = lambda x: "> 8 yrs" if x is None else f"{m(x)} yrs"
plain = lambda t: htmlmod.unescape(re.sub(r"<[^>]+>", "", t))
# Labels from the HTML deck, rendered as plain bracketed text.
TC, TG, TA = (" [case]", False, BLUE80), (" [group]", False, GRAY), (" [assumption]", False, FLAG)


def tb(sl, x, y, w, h, paras, size=16, color=INK, fill=None, line=None, anchor=MSO_ANCHOR.TOP, margin=0.08, align=None, after=4):
    """paras: list of str or list of runs [(text, bold, color)] per paragraph."""
    shp = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)) if (fill or line) else \
        sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if fill or line:
        shp.shadow.inherit = False
        if fill:
            shp.fill.solid(); shp.fill.fore_color.rgb = fill
        else:
            shp.fill.background()
        if line:
            shp.line.color.rgb = line; shp.line.width = Pt(1)
        else:
            shp.line.fill.background()
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", Inches(margin))
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align or PP_ALIGN.LEFT
        runs = [(para, False, None)] if isinstance(para, str) else para
        for t, b, c in runs:
            r = p.add_run(); r.text = t
            r.font.name, r.font.size, r.font.bold = FONT, Pt(size), b
            r.font.color.rgb = c or color
        p.space_after = Pt(after)
    return shp


def html_runs(t, color=INK):
    """Turn a short HTML string with <b> tags into runs [(text, bold, color)]."""
    runs = []
    for k, part in enumerate(re.split(r"</?b>", t)):
        if part:
            runs.append((plain(part), k % 2 == 1, color))
    return runs


def bar(sl, x, y, w, color=BLUE, h=0.04):
    s = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = color; s.line.fill.background(); s.shadow.inherit = False


def table(sl, x, y, w, rows, widths, size=13, row_h=0.36, header=True, bold_rows=(), fills=None, num_cols=(), bold_cols=(), vmargin=0.03):
    nr, nc = len(rows), len(rows[0])
    gt = sl.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(row_h * nr)).table
    tot = sum(widths)
    for j, wd in enumerate(widths):
        gt.columns[j].width = Emu(int(Inches(w) * wd / tot))
    for i in range(nr):
        gt.rows[i].height = Inches(row_h)
        for j in range(nc):
            c = gt.cell(i, j)
            c.margin_left = c.margin_right = Inches(0.06)
            c.margin_top = c.margin_bottom = Inches(vmargin)
            c.fill.solid()
            c.fill.fore_color.rgb = LAYER2 if (header and i == 0) else (fills.get((i, j), WHITE) if fills else WHITE)
            if i in bold_rows and not (header and i == 0):
                c.fill.fore_color.rgb = BLUE10
            tf = c.text_frame; tf.word_wrap = True
            lines = str(rows[i][j]).split("\n")
            for k, ln in enumerate(lines):
                p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
                if j in num_cols:
                    p.alignment = PP_ALIGN.RIGHT
                r = p.add_run(); r.text = ln
                r.font.name, r.font.size, r.font.color.rgb = FONT, Pt(size), INK
                r.font.bold = (header and i == 0) or i in bold_rows or (j in bold_cols and not (header and i == 0) and k == 0)
    return gt


def base(n, title_size=23):
    """Eyebrow, action title and subtitle come from build_deck.py (one source for both decks). No speaker notes."""
    d = SLD[n]
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    tb(sl, L, 0.3, W, 0.3, [[(d["section"].upper(), True, BLUE)]], size=11, margin=0)
    tb(sl, L, 0.58, W, 0.85, [d["title"]], size=title_size, margin=0)
    tb(sl, L, 1.4, W, 0.3, [html_runs(d["sub"], GRAY)], size=12, color=GRAY, margin=0)
    bar(sl, L, 7.05, W, LAYER2, 0.01)
    tb(sl, L, 7.08, W - 1.6, 0.3, [FOOT], size=10, color=HELP, margin=0)
    tb(sl, 13.333 - R_ - 1.5, 7.08, 1.5, 0.3, [f"{n} / 10" if isinstance(n, int) else f"Appendix {n}"], size=10, color=HELP, margin=0, align=PP_ALIGN.RIGHT)
    return sl


def bullets(items):
    """items: list of run lists; each becomes a paragraph starting with a bullet."""
    return [[("•  ", False, INK)] + it for it in items]


# 0 title slide
T0 = NS["TITLE"]
sl = prs.slides.add_slide(prs.slide_layouts[6])
bg = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
bg.fill.solid(); bg.fill.fore_color.rgb = BLUE80; bg.line.fill.background(); bg.shadow.inherit = False
tb(sl, 0.75, 1.7, 11.5, 0.4, [[(T0["kicker"].upper(), True, BLUE20)]], size=14, margin=0)
tb(sl, 0.75, 2.15, 11.8, 1.0, [[(T0["title"], False, WHITE)]], size=44, margin=0)
tb(sl, 0.75, 3.3, 10.8, 1.3, [[(T0["sub"], False, WHITE)]], size=18, margin=0)
for i, (a, b_) in enumerate(T0["meta"]):
    tb(sl, 0.75 + i * 3.9, 4.95, 3.8, 0.8, [[(a, False, RGBColor(0xD0, 0xE2, 0xFF))], [(b_, True, WHITE)]], size=14, margin=0)
tb(sl, 0.75, 6.9, 11, 0.3, [[("Fictional case for teaching purposes; Buderus, the people and the company data in this case are fictional.", False, BLUE20)]], size=10, margin=0)

# 1 situation, complication, recommendation
sl = base(1)
tb(sl, L, 1.78, W, 0.66, [[("The CEO's question. ", True, BLUE20), ("How should Buderus govern IT and OT so that data analytics, AI and IoT become a structural part of production and maintenance, with grip on safety, continuity and scalability? ", False, WHITE),
                           ("(IT = office and business systems; OT = the systems that run the machines.)", False, RGBColor(0xC6, 0xC6, 0xC6))]],
   size=13, fill=INK, margin=0.12, anchor=MSO_ANCHOR.MIDDLE)
scr = [("Situation", LAYER, BLUE, bullets([
            [("A multinational in the energy sector with several production and assembly sites", False, INK), TC, ("; we assume 10 plants, 120 lines", False, INK), TG, (".", False, INK)],
            [("The energy transition drives demand and the pressure on efficiency, quality and cost", False, INK), TC, (".", False, INK)],
            [("A pilot at one plant", True, INK), (" used sensor data to monitor installations and products online. It showed potential for predictive maintenance, higher availability and better quality", False, INK), TC, (", but the case gives no figures.", False, INK)],
            [("The Supervisory Board has approved budget for IoT, AI/ML, data platforms and training", False, INK), TC, (".", False, INK)]])),
       ("Complication", LAYER, BLUE, bullets([
            [("The pilot does not scale by itself.", True, INK), (" It runs as a stand-alone sandbox on one plant's systems", False, INK), TG, (".", False, INK)],
            [("OT is business-critical, not all equipment is easy to connect, and plants are wary of changes that touch production", False, INK), TC, (".", False, INK)],
            [("Plant networks are flat, suppliers use their own remote tunnels and 18 lines run on Windows XP", False, INK), TG, (".", False, INK)],
            [("There is a clear gap in data, AI and OT/IT skills", False, INK), TC, ("; the EU cyber law NIS2 makes the Board accountable since August 2026.", False, INK)],
            [("The CFO wants to see cost, payback and risk", False, INK), TC, (".", False, INK)]])),
       ("Recommendation", BLUE10, BLUE80, bullets([
            [("Standardise the digital foundation at group level;", True, INK), (" plants apply it within their own OT, safety and continuity limits.", False, INK)],
            [("2027: a security baseline in all ten plants; batch 1 (the pilot plant + 2) goes live in Q3.", False, INK)],
            [("Scale per batch, and only when value, technical fit and continuity are proven at a gate.", False, INK)],
            [(f"{INV} in three tranches; payback in {m(B['payback'])} years", False, INK), TA, (".", False, INK)],
            [("Today: five board decisions (slides 2 and 10).", False, INK)]]))]
cw = (W - 0.5) / 3
for i, (h, fill, bc, paras) in enumerate(scr):
    x = L + i * (cw + 0.25)
    bar(sl, x, 2.56, cw, bc)
    tb(sl, x, 2.6, cw, 4.36, [[(h, True, INK)]] + paras, size=12.5, fill=fill, margin=0.14, after=5)

# 2 management summary
sl = base(2)
kp = [(INV, [(f"investment in 3 tranches; €{m(IY[0])}m released today", False, GRAY)]), (f"€{m(D['full_runrate'])}m", [("benefits per year from 2030", False, GRAY), TA]),
      (f"{m(B['payback'])} years", [(f"payback; NPV €{m(B['npv5'])}m at 8%", False, GRAY)]), ("120 lines", [("in 10 plants connected by end 2029", False, GRAY)])]
kw = (W - 0.6) / 4
for i, (v, l_) in enumerate(kp):
    x = L + i * (kw + 0.2)
    bar(sl, x, 1.75, kw)
    tb(sl, x, 1.79, kw, 0.98, [[(v, False, INK)], l_], size=12.5, fill=LAYER, margin=0.12, after=2)
    sl.shapes[-1].text_frame.paragraphs[0].runs[0].font.size = Pt(26)
lw2 = 6.35
answer = [("Why.", " The bottleneck is not the AI model but the boundary between IT and OT: segmentation, integration and ownership."),
          ("What.", " Central what can be shared (platform, data model, OT-DMZ pattern, security standards); local what must keep running (machine control, the plant's production system, the plant manager's go/no-go)."),
          ("How.", " A security baseline in all ten plants in 2027, then two batches behind gates in December 2027 and December 2028."),
          ("Why not the alternatives.", " Rolling the pilot out everywhere now turns one pilot into 120 risks on flat networks; letting each plant choose gives ten platforms and no reusable models.")]
tb(sl, L, 2.92, lw2, 3.5, [[("Our answer in four points", True, INK)]] + [[(f"{i}.  ", False, INK), (a, True, INK), (b, False, INK)] for i, (a, b) in enumerate(answer, 1)],
   size=13, margin=0, after=6)
short = NS["short"]
rx = L + lw2 + 0.35
tb(sl, rx, 2.92, W - lw2 - 0.35, 3.5, [[("Five decisions we ask today", True, INK)]] + [[(f"{i}   ", True, BLUE), (f"{a}: ", True, INK), (b, False, INK)] for i, (a, b) in enumerate(short, 1)],
   size=13, margin=0, after=6)
tb(sl, L, 6.58, W, 0.36, [[("Next steps: ", True, INK), ("January, Steering Group and baselines in all ten plants · March, plant managers' go/no-go for batch 1 · Q3 2027, batch 1 live · December 2027, gate 1", False, INK)]],
   size=11, fill=LAYER, margin=0.1, anchor=MSO_ANCHOR.MIDDLE)

# 3 business case
sl = base(3)
kp = [(INV, f"investment, 3 tranches: €{m(IY[0])}m / {m(IY[1])}m / {m(IY[2])}m"), (f"€{m(D['full_runrate'])}m", "benefits per year from 2030 (assumptions)"),
      (f"{m(B['payback'])} years", "payback"), (f"€{m(B['npv5'])}m", "NPV 2027–2031 at 8%")]
for i, (v, l_) in enumerate(kp):
    x = L + i * (kw + 0.2)
    bar(sl, x, 1.75, kw)
    tb(sl, x, 1.79, kw, 1.05, [[(v, False, INK)], [(l_, False, GRAY)]], size=13, fill=LAYER, margin=0.12)
    sl.shapes[-1].text_frame.paragraphs[0].runs[0].font.size = Pt(28)
# native bar chart from shapes
tb(sl, L, 3.0, 5.6, 0.3, [[("Net cash flow per year, €m", True, INK)]], size=13, margin=0)
net, cum, years = B["net"], B["cum"], D["years"]
top, bot, x0, cwid = 3.45, 6.25, L, 5.6
hi, lo = max(net), min(min(net), 0)
scale = (bot - 1.0 - top) / (hi - lo)
y0 = top + 0.3 + hi * scale
bw = cwid / len(net)
for i, v in enumerate(net):
    x = x0 + i * bw + bw * 0.2
    h = abs(v) * scale
    y = y0 - h if v >= 0 else y0
    bar(sl, x, y, bw * 0.6, BLUE if v >= 0 else RGBColor(0x8D, 0x8D, 0x8D), max(h, 0.02))
    tb(sl, x - 0.15, (y - 0.3) if v >= 0 else (y + h + 0.02), bw * 0.6 + 0.3, 0.28, [[(m(v), True, INK)]], size=12, margin=0, align=PP_ALIGN.CENTER)
    tb(sl, x - 0.2, bot - 0.32, bw * 0.6 + 0.4, 0.5, [str(years[i]), [(f"cum. {m(cum[i])}", False, GRAY)]], size=11, margin=0, align=PP_ALIGN.CENTER)
bar(sl, x0, y0, cwid, RGBColor(0x8D, 0x8D, 0x8D), 0.01)
sens = NS["sens"]
rows = [["Sensitivity", "Payback", "NPV 5 yrs"]] + [[a, yrs(S[k]["payback"]), m(S[k]["npv5"])] for a, k in sens]
table(sl, 6.6, 3.0, 6.18, rows, [3.6, 1.2, 1.2], size=13, row_h=0.36, bold_rows=(1,), num_cols=(1, 2))
tb(sl, 6.6, 5.3, 6.18, 1.62, [[(f"How the €{m(D['full_runrate'])}m is built (assumptions; the case gives no pilot figures): ", True, INK),
                                (f"OEE from {OEE_B}% to {OEE_T}% adds {D['oee']['capacity']*100:.1f}% capacity; 60% of it sold at 47% margin = €{m(LV['output'])}m. Plus maintenance €{m(LV['onderhoud'])}m, scrap €{m(LV['kwaliteit'])}m, energy €{m(LV['energie'])}m. Net cash out if we stop at gate 1: €{m(ST['exposure'])}m; the security baseline stays.", False, INK)]],
   size=12, fill=FLAGBG, margin=0.1)

# 4 use cases
sl = base(4)
rows = [["Use case", "Live", "€m/year"], ["Predictive maintenance", "Q3 2027", m(UC["Predictive maintenance"])], ["Live OEE per line", "Q3 2027", m(UC["Live OEE per line"])],
        ["AI quality inspection", "2028", m(UC["AI quality inspection"])], ["AI energy optimisation", "2029", m(UC["AI energy optimisation"])],
        ["Total at full rollout", "", m(D["full_runrate"])]]
table(sl, L, 1.8, 6.4, rows, [3.4, 1.4, 1.6], size=15, row_h=0.44, bold_rows=(5,), num_cols=(2,))
tb(sl, L, 4.5, 6.4, 0.55, [f"Predictive maintenance = €{m(LV['onderhoud'])}m lower maintenance + €{m(UC['Predictive maintenance'] - LV['onderhoud'])}m margin on extra output (higher availability); live OEE is all margin on extra output (higher performance)."],
   size=10.5, color=HELP, margin=0)
tb(sl, L, 5.2, 6.4, 1.6, [[("One OEE definition: ", True, INK), ("availability × performance × quality over planned time. ", False, INK),
                          ("AI Canvas: ", True, INK), ("the AI predicts, the planner confirms, Maximo creates the work order.", False, INK)]], size=15, margin=0)
tb(sl, 7.4, 1.8, 5.38, 4.5, [[("Gartner trends 2026: our top 3", True, INK)]] + bullets([
                             [("Physical AI", True, INK), (": condition monitoring now; automatic action only along the AI table", False, INK)],
                             [("AI Security Platforms", True, INK), (": secure the models on 120 lines; adds to OT segmentation", False, INK)],
                             [("Domain-Specific Language Models", True, INK), (": maintenance knowledge for technicians, never for machine control", False, INK)]]) +
   [[("Selected from ten trends (Gartner, 2025); the reasoning per trend is in appendix C of the paper.", False, HELP)]], size=15, margin=0, after=6)

# 5 governance
sl = base(5)
crit = [("Value", "Finance validates OEE (group definition), accuracy of alerts and work orders; Sales confirms the sellable volume"),
        ("Risk", "CISO and OT: no OT incident caused by the programme; security baseline done; recovery tested; exceptions with an end date"),
        ("Readiness", "Plant manager: OT baseline, OT-DMZ, champion, training, maintenance windows")]
for i, (h, t) in enumerate(crit):
    tb(sl, L, 1.75 + i * 0.98, 4.3, 0.92, [[(h, True, INK)], t], size=11.5, fill=LAYER, margin=0.07, after=2)
tb(sl, 4.95, 2.6, 0.4, 0.4, ["→"], size=20, color=HELP, margin=0)
tb(sl, 5.35, 1.75, 3.6, 0.88, [[("Steering Group advises", True, INK)], "Operations, Sales, Finance, IT, OT, Security, plants; monthly"], size=12, fill=LAYER, margin=0.08)
tb(sl, 5.35, 2.7, 3.6, 0.7, [[("Executive Board decides", True, INK)], "on the next tranche"], size=12, fill=BLUE10, margin=0.08)
for i, o in enumerate(["Continue", "Adjust", "Scale up", "Stop"]):
    tb(sl, 5.35 + (i % 2) * 1.82, 3.5 + (i // 2) * 0.4, 1.76, 0.34, [o], size=11, line=LAYER2, fill=WHITE, margin=0.03, align=PP_ALIGN.CENTER)
tb(sl, 9.1, 2.6, 0.4, 0.4, ["+"], size=20, color=HELP, margin=0)
tb(sl, 9.45, 1.75, 3.33, 1.0, [[("Plant manager: go/no-go", True, INK)], "per plant and per line; no central decision overrides a local stop"], size=12, fill=FLAGBG, margin=0.08)
tb(sl, 9.45, 2.85, 3.33, 0.85, [[("CISO: block", True, INK)], "if the residual risk exceeds the risk appetite"], size=12, fill=FLAGBG, margin=0.08)
tb(sl, L, 4.85, 5.2, 2.1, [[("Mandates. ", True, INK), ("The Board sets the risk appetite and accepts the NIS2 duties now. Sales owns the extra volume, the business owner owns the cost benefits; Finance validates. The Architecture & Security Board (A&SB) decides on exceptions, after the Chief Information Security Officer (CISO) agrees.", False, INK)]], size=14, margin=0)
rows = [["Escalation", "Route"], ["Risk in a plant", "plant manager pauses, OT investigates"], ["Security > appetite", "CISO blocks → Steering Group → Board"],
        ["Benefits or budget", "Steering Group; outside the tranche → Board"], ["OT incident", "plant isolates; CISO leads; NIS2 report 24 h / 72 h / 1 month"]]
table(sl, 5.95, 4.85, 6.83, rows, [1.7, 5.13], size=12, row_h=0.4)

# 6 risk
sl = base(6)
rk = NS["rk"]
table(sl, L, 1.8, 7.6, [["Risk", "Measure", "COBIT 2019"]] + [list(r) for r in rk], [1.5, 3.2, 2.9], size=11.5, row_h=0.6, bold_cols=(0,))
ec = NS["exp_cols"]
rows = [["Plants"] + [EXPOSURE_COLS[i] for i in ec]] + [[n] + [vs[i] for i in ec] for n, vs in EXPOSURE]
fills = {(r + 1, j + 1): RISK[EXPOSURE[r][1][ec[j]].split(" /")[0]] for r in range(len(EXPOSURE)) for j in range(len(ec))}
tb(sl, 8.4, 1.8, 4.38, 0.6, [[("Likelihood / impact of a cyber attack via the IT/OT boundary", True, INK)]], size=13, margin=0)
table(sl, 8.4, 2.4, 4.38, rows, [1.5, 1, 1, 1], size=11.5, row_h=0.5, fills=fills)
tb(sl, 8.4, 4.75, 4.38, 1.6, ["After 2027 no plant is still high/high. Impact drops to medium once zones per line, tested recovery and the XP migration are in place (end 2029)."], size=14, margin=0)

# 7 architecture
sl = base(7)
rows = [["Level", "Today (as-is)", "Target 2029"]] + [[lv.replace(" · ", "\n"), a, d] for lv, a, d in ARCH_COMPARE]
fills = {(3, 1): RGBColor(0xFF, 0xF1, 0xF1), (3, 2): BLUE10}  # OT-DMZ is the third data row
gt = table(sl, L, 1.85, W, rows, [1.6, 5.1, 5.1], size=13, row_h=0.72, fills=fills, bold_cols=(0,))
for j, col in ((1, GRAY), (2, BLUE80)):
    c = gt.cell(0, j); c.fill.solid(); c.fill.fore_color.rgb = col
    for r in c.text_frame.paragraphs[0].runs:
        r.font.color.rgb = WHITE
bar(sl, L, 6.2, 0.05, BLUE, 0.7)
tb(sl, L + 0.05, 6.2, W - 0.05, 0.7, [[("Hybrid and federated. ", True, INK), ("Cloud-only fails on continuity; each plant on its own fails on scale. Everything from IT to OT is signed and tested offline; the edge pulls, and every change can be rolled back.", False, INK)]],
   size=13, fill=BLUE10, margin=0.1, anchor=MSO_ANCHOR.MIDDLE)

# 8 people
sl = base(8)
cards = [("Build", "OT/IT integration, OT security, data engineering and product ownership from Operations."),
         ("Buy", "Platform, cloud and edge, sensors and cameras, standard training."),
         ("Borrow", "AI specialists and an implementation partner, with mandatory knowledge transfer.")]
for i, (h, t) in enumerate(cards):
    x = L + i * (cw + 0.25)
    bar(sl, x, 1.8, cw)
    tb(sl, x, 1.84, cw, 1.7, [[(h, True, INK)], t], size=17, fill=LAYER, margin=0.15)
tb(sl, L, 3.9, W / 2 - 0.2, 2.9, bullets([[("Central:", True, INK), (" one release train \"Digital Operations\" with product teams per use case and platform teams; a central data and AI team.", False, INK)],
                                         [("Per plant:", True, INK), (" a digital champion and a dedicated OT engineer; the plant manager owns adoption.", False, INK)]]), size=17, margin=0, after=8)
tb(sl, L + W / 2 + 0.2, 3.9, W / 2 - 0.2, 2.9, bullets([[("Learning path:", True, INK), (" 2027 assess, train OT engineers on the security baseline, co-design, NIS2 training for the Board; 2028 training per batch; 2029 embed in HR.", False, INK)],
                                                       [("Talent:", True, INK), (" a career path from technician to OT/IT integrator, rotation between plant and Group IT.", False, INK)]]), size=17, margin=0, after=8)

# 9 roadmap
sl = base(9)
rows = [["Workstream"] + [f"{y} · {t}" for y, t in ROADMAP_YEARS]]
for n_, t, cells in ROADMAP_CELLS:
    rows.append([f"{n_} {t}"] + [f"{a}\n{b}" for a, b in cells])
rows.append(["Rollout and funding"] + [f"{a}\n{b}" for a, b in roadmap_funding()])
gt = table(sl, L, 1.75, W, rows, [1.5, 3.47, 3.47, 3.47], size=8.5, row_h=0.36, bold_cols=(1, 2, 3))
for j, col in enumerate([BLUE80, BLUE80, BLUE70, INK]):
    c = gt.cell(0, j); c.fill.solid(); c.fill.fore_color.rgb = col
    for r in c.text_frame.paragraphs[0].runs:
        r.font.color.rgb = WHITE
for j in range(1, 4):
    c = gt.cell(6, j); c.fill.solid(); c.fill.fore_color.rgb = BLUE10
# Gantt: label column + 12 quarters
gy, lw = 5.0, 1.5
qw = (W - lw) / 12
tb(sl, L, gy - 0.3, 4, 0.28, [[("Rollout plan", True, INK)]], size=11, margin=0)
tb(sl, L + 4, gy - 0.3, W - 4, 0.28, [GANTT_MILESTONES], size=9.5, color=GRAY, margin=0, align=PP_ALIGN.RIGHT)
tb(sl, L, gy, lw - 0.03, 0.44, [[("Rollout phase", True, INK)]], size=9.5, fill=LAYER2, margin=0.04, anchor=MSO_ANCHOR.MIDDLE)
for i, (y, _) in enumerate(ROADMAP_YEARS):
    tb(sl, L + lw + i * 4 * qw, gy, 4 * qw - 0.02, 0.22, [[(y, True, WHITE)]], size=9.5, fill=[BLUE80, BLUE70, INK][i], margin=0.02, align=PP_ALIGN.CENTER)
for k in range(12):
    tb(sl, L + lw + k * qw, gy + 0.24, qw - 0.02, 0.2, [f"Q{k % 4 + 1}"], size=8, color=GRAY, fill=LAYER2, margin=0.01, align=PP_ALIGN.CENTER)
STY = {"f": (RGBColor(0xD0, 0xE2, 0xFF), BLUE80), "b": (BLUE, WHITE), "w": (FLAGBG, FLAG), "l": (LAYER2, INK)}
for r_, (label, bars) in enumerate(GANTT):
    y = gy + 0.46 + r_ * 0.26
    tb(sl, L, y, lw - 0.03, 0.25, [[(label, True, INK)]], size=9.5, fill=LAYER, margin=0.04, anchor=MSO_ANCHOR.MIDDLE)
    bar(sl, L + lw, y + 0.25, W - lw, LAYER2, 0.005)
    for st, sp, txt, sty in bars:
        f_, c_ = STY[sty]
        bw_ = sp * qw - 0.04
        fs = min(8.5, max(7, 8.5 * bw_ / (len(txt) * 0.068 + 0.05)))  # shrink long labels to one line
        tb(sl, L + lw + st * qw + 0.02, y + 0.02, bw_, 0.21, [[(txt, True, c_)]], size=fs, fill=f_, margin=0.01, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
tb(sl, L, 6.62, W, 0.3, [[(SAFE_LINE[0], False, WHITE)]], size=9.5, fill=INK, margin=0.06, anchor=MSO_ANCHOR.MIDDLE)
tb(sl, L + W / 2, 6.62, W / 2, 0.3, [[(SAFE_LINE[1], False, WHITE)]], size=9.5, margin=0.06, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)

# 10 board decisions and next steps
sl = base(10)
strip = [("Change: ", "operators co-design; adoption is a gate criterion"), ("January: ", "Steering Group with Sales, risk appetite, baselines"),
         ("February: ", "platform choice; central jump host live; supplier tunnels close one by one after a test, all by end Q3"), ("March: ", "PI planning, XP isolation plan, go/no-go batch 1")]
sw = (W - 0.45) / 4
for i, (h, t) in enumerate(strip):
    tb(sl, L + i * (sw + 0.15), 1.75, sw, 1.0, [[(h, True, INK), (t, False, INK)]], size=12, fill=LAYER, margin=0.08)
paras = [[(f"{i}   ", True, BLUE), (b["title"] + ". ", True, INK), (b["text"], False, INK)] for i, b in enumerate(DECISIONS, 1)]
tb(sl, L, 2.9, W, 4.1, paras, size=14, margin=0, after=8)

# Appendices A1–A6
sl = base("A1")
rows = [["#", "Source", "Used for", "Where"]] + [[str(i), plain(a), plain(b), c] for i, (a, b, c) in enumerate(SOURCES, 1)]
table(sl, L, 1.75, W, rows, [0.35, 4.0, 5.9, 2.0], size=9.5, row_h=0.28)

sl = base("A2")
table(sl, L, 1.8, W, [["Assumption", "Label", "Basis"]] + [[a, f"[{b}]", c] for a, b, c in BASIS], [2.8, 1.0, 8.0], size=9, row_h=0.33, bold_cols=(0,))
tb(sl, L, 6.65, W, 0.32, [f"Most sensitive assumption: the sellable share. 60% gives a payback of {m(B['payback'])} years, 25% {yrs(S['verkoopbaar_25']['payback'])}, 0% {yrs(S['verkoopbaar_0']['payback'])}."], size=11, fill=FLAGBG, margin=0.06)

sl = base("A3")
g1, g2 = GATES
rows = [["", f"{g1['gate']} · {g1['when']} · {g1['releases']} €{m(g1['amount'])}m", f"{g2['gate']} · {g2['when']} · {g2['releases']} €{m(g2['amount'])}m"]]
rows += [[k.capitalize(), "\n".join("• " + plain(x) for x in g1[k]), "\n".join("• " + plain(x) for x in g2[k])] for k in ("value", "risk", "readiness")]
table(sl, L, 1.8, W, rows, [1.3, 5.25, 5.25], size=11.5, row_h=0.4, bold_cols=(0,))

sl = base("A4")
table(sl, L, 1.8, W, [["#", "Risk", "Likelihood", "Impact", "Measure", "COBIT 2019"]] + [list(r) for r in RISKS], [0.35, 2.4, 0.95, 0.75, 3.5, 3.85], size=9.5, row_h=0.42, bold_cols=(1,))

sl = base("A5")
table(sl, L, 1.8, W, [["AI action", "Category now", "Who decides and acts", "To category B?"]] + [list(r) for r in AI_ROWS], [2.6, 1.6, 3.8, 3.8], size=10.5, row_h=0.5, bold_cols=(1,))
tb(sl, L, 5.95, W, 0.95, [[("Route to B. ", True, INK), ("The AI never writes to the PLC itself: OT builds a fixed PLC function with hard limits; the AI only gives a release signal through one monitored write connection. "
                           "Only reversible actions, never on safety systems, after at least three months of evidence in A. Safety, OT change and the CISO give binding approval; the plant manager then decides per line at go-live.", False, INK)]], size=11.5, margin=0)

sl = base("A6")
half = (len(GLOSSARY) + 1) // 2
gw = (W - 0.2) / 2
for i, part in enumerate((GLOSSARY[:half], GLOSSARY[half:])):
    table(sl, L + i * (gw + 0.2), 1.75, gw, [["Term", "Meaning"]] + [[plain(a), plain(b)] for a, b in part], [1.05, 4.85], size=8, row_h=0.25, bold_cols=(0,), vmargin=0.015)

out = os.path.join(EXPORTS, "buderus-board-deck-google.pptx")
prs.save(out)
print("ok", out, "slides:", len(prs.slides))
