# Builds the 8-slide review presentation (round 2): exports/review/04-review-presentation.html and .pdf (English).
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import FONTFACE, TOKENS, EXPORTS, render_pdf, screenshot_pages  # noqa: E402

OUT = os.path.join(EXPORTS, "review")
CSS = FONTFACE.replace("FONTS", "../assets/fonts") + TOKENS + """
@page{size:1280px 720px;margin:0}
html,body{margin:0;background:#fff}
body{font-family:"IBM Plex Sans",Arial,sans-serif;color:var(--text-primary);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.slide{width:1280px;height:720px;position:relative;overflow:hidden;padding:44px 56px 0;box-sizing:border-box;break-after:page}
.eyebrow{font-size:16px;letter-spacing:.08em;text-transform:uppercase;color:var(--interactive);font-weight:600}
h1{font-weight:400;font-size:34px;line-height:1.18;margin:6px 0 20px}
.foot{position:absolute;left:56px;right:56px;bottom:18px;display:flex;justify-content:space-between;font-size:14px;color:var(--text-helper);border-top:1px solid var(--border);padding-top:8px}
.b{font-size:22px;line-height:1.4}
table{border-collapse:collapse;width:100%;font-size:19px;line-height:1.28}
th{background:var(--layer-2);text-align:left;font-weight:600;padding:6px 10px}
td{padding:5px 10px;border-bottom:1px solid var(--border);vertical-align:top}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.card{background:var(--layer);padding:14px 18px;border-top:3px solid var(--interactive)}
.card h3{margin:0 0 4px;font-size:21px;font-weight:600}
.card p{margin:0;font-size:19px;line-height:1.36}
.big{font-size:44px;font-weight:300;line-height:1.1}
.key{background:var(--blue-10);border-left:4px solid var(--interactive);padding:12px 18px;font-size:21px;line-height:1.4}
.pill{display:inline-block;padding:1px 10px;font-size:16px;font-weight:600;border-radius:12px}
.met{background:#defbe6;color:#0e6027}.partly{background:#fcf4d6;color:#8e6a00}.blocks{background:#fff1f1;color:#a2191f}
.should{background:#fcf4d6;color:#8e6a00}.cosm{background:#f4f4f4;color:#525252}
.mx{display:grid;grid-template-columns:150px 1fr 1fr;grid-template-rows:30px 1fr 1fr;gap:8px;height:470px}
.mx .ax{font-size:16px;font-weight:600;color:var(--text-secondary);display:flex;align-items:center}
.mx .q{background:var(--layer);padding:10px 14px;font-size:18px;line-height:1.35}
.mx .q.hot{background:var(--blue-10);border-left:4px solid var(--interactive)}
.mx .q b{display:block;font-size:15px;letter-spacing:.05em;text-transform:uppercase;color:var(--text-secondary);margin-bottom:4px}
ol.q{margin:0;padding-left:26px;font-size:20px;line-height:1.35} ol.q li{margin-bottom:8px}
.src{font-size:15px;color:var(--text-helper)}
"""
N = 8
SL = []


def slide(n, eyebrow, title, body):
    SL.append(f'<section class="slide"><div class="eyebrow">{eyebrow}</div><h1>{title}</h1>{body}'
              f'<div class="foot"><span>Buderus case export · review round 2 of the PoV and board deck · Group 3 · 4 December 2026</span><span>{n} / {N}</span></div></section>')


slide(1, "Verdict", "Ready after fixes: the plan is now in the right order; the paper still claims a little more than the plan delivers",
      """<div class="grid3" style="margin-bottom:22px">
 <div class="card"><div class="big">7,0–7,5</div><p>out of 10 (A and C 7,5; B 7,0). Round 1: 6,0–6,5. All three: "ready after fixes".</p></div>
 <div class="card"><div class="big">7 / 16</div><p>case objectives met, 9 partly, none missing. R2 and R7 moved up; R4 and R15 moved down.</p></div>
 <div class="card"><div class="big">2 blocks</div><p>open items that block 16 December: decision 3 at € 55,3 mln (OI-R2-09) and two board decks (OI-23). Plus one high: the raised benefit assumptions (OI-R2-11).</p></div>
</div>
<div class="key"><b>Fixed since round 1:</b> 2027 security-baseline year in all ten plants, gates with numbers, runway one batch ahead for the IDMZs, Sales in governance, labels casus / groep / aanname.<br>
<b>Still weak:</b> 2,9 jaar on raised assumptions, XP risk drops without replacement, NIS2 framed as a future project, things used before they exist.</div>""")

slide(2, "What changed", "Round 2 changed the plan, the numbers and the decisions; C2 was not applied",
      """<table><tr><th>Figure</th><th>Round 1 (V6)</th><th>Round 2 (V7)</th></tr>
<tr><td>Investment, tranches</td><td>€ 48 mln (15 / 23 / 10)</td><td>€ 55,3 mln (21,1 / 24,4 / 9,8)</td></tr>
<tr><td>Benefits at full roll-out</td><td>€ 37,9 mln/yr</td><td>€ 57,8 mln/yr (OEE 65 → 70%, 60% sellable)</td></tr>
<tr><td>Payback · NPV5</td><td>3,4 jaar · € 29,8 mln</td><td>2,9 jaar · € 66,6 mln (voorzichtig: 3,9 jaar · € 14,7 mln)</td></tr>
<tr><td>Plan</td><td>Three batches from 2027</td><td>2027 foundation and security baseline; batch 1 Q3 2027; two gates</td></tr>
<tr><td>Decisions changed</td><td>–</td><td>2 (Sales), 3 (amount, baseline, gate criteria), 4 (risk appetite, NIS2, AI autonomy)</td></tr></table>
<p class="b" style="font-size:19px;margin-top:12px">16 of 17 change requests applied (C1, C3–C17). C2 (PoV proposals from an attachment) not applied: no attachment, group decision. The benefit assumptions were raised on the group's request; the earlier ones stay visible as "voorzichtig".</p>""")

rows = [("CQ", "Central question", "met", "="), ("R1", "Business case", "partly", "="), ("R2", "Governance", "met", "↑"), ("R3", "Mandates, escalation", "partly", "="),
        ("R4", "Edge/cloud/hybrid, platform", "partly", "↓"), ("R5", "Roles", "met", "="), ("R6", "Talent management", "met", "="), ("R7", "Skills development", "met", "↑"),
        ("R8", "Cyber/OT/privacy risks", "partly", "="), ("R9", "COBIT 2019 measures", "partly", "="), ("R10", "Canvases, BAM, Gartner", "partly", "="),
        ("R11", "PoV, process/OT impact, change", "partly", "="), ("R12", "Max. five decisions", "met", "="), ("R13", "Core tension", "met", "="),
        ("R14", "SAFe, chain integration", "partly", "="), ("R15", "CFO lens", "partly", "↓")]
half = (len(rows) + 1) // 2
def tbl(rs):
    return '<table><tr><th>ID</th><th>Objective</th><th>Status</th><th>vs R1</th></tr>' + "".join(
        f'<tr><td><b>{a}</b></td><td>{b}</td><td><span class="pill {c}">{c}</span></td><td style="font-weight:600">{d}</td></tr>' for a, b, c, d in rs) + "</table>"
slide(3, "Scorecard", "Same count as round 1, smaller gaps: two objectives up, two down on the CFO case and the AI write path",
      f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:28px">{tbl(rows[:half])}{tbl(rows[half:])}</div>'
      '<p class="src" style="margin-top:10px">Detail and evidence: exports/review/03-case-objectives.md.</p>')

slide(4, "Reviewer verdicts", "Three lenses, one verdict: right order of work, claims to tighten",
      """<div class="grid3">
 <div class="card"><h3>A · IT strategy professor</h3><div class="big">7,5</div><p style="margin-top:6px">Real position paper; arithmetic reconciles; gates have numbers. But 2,9 jaar rests on assumptions raised without evidence, 75% of the value is extra volume, gate thresholds (+1/+2 points) do not match the plan (+5), 47% margin not derivable.</p></div>
 <div class="card"><h3>B · IT/OT architect</h3><div class="big">7,0</div><p style="margin-top:6px">IDMZs for batch 2 funded in 2027; one AI table; Maximo link in H1 2027. But the pilot plant has no Maximo, category B writes to the PLC without a conduit, OEE excludes planned downtime. Lowered from 7,5 after C's jump-host finding.</p></div>
 <div class="card"><h3>C · OT cyber lead</h3><div class="big">7,5</div><p style="margin-top:6px">No plant connected before it is protected; IT→OT chain and jump-host order are new and mostly right. But XP drops to "laag" on a gateway, no isolation authority or RPO, NIS2 already applies since 15 Aug 2026.</p></div>
</div>
<p class="b" style="font-size:20px;margin-top:18px">All three signed one joint statement after a discussion round (exports/review/02-agent-review.md).</p>""")

slide(5, "Agree / disagree", "The reviewers agree on what to fix; they differed on priority and scope, and settled it",
      """<table><tr><th>Topic</th><th>Positions</th><th>Settled as</th></tr>
<tr><td>Headline 2,9 jaar</td><td>A found it; B, C agree</td><td>Voorzichtig 3,9 jaar as base, or evidence</td></tr>
<tr><td>OEE excludes planned downtime</td><td>B found it; A: strongest CFO point</td><td>Measure benefit on good output</td></tr>
<tr><td>XP "migreren" = gateway</td><td>B and C independently</td><td>XP stays "middel / hoog" or cost replacement</td></tr>
<tr><td>Jump host before seven IDMZs</td><td>C found it; B missed it, agrees</td><td>One dependency table, interim design</td></tr>
<tr><td>NIS2 timing</td><td>C: duties now; A: after legal check</td><td>Duties now, precautionary registration</td></tr>
<tr><td>Restore tests</td><td>C: all plants; B: bottleneck lines</td><td>Backups everywhere, bottleneck lines tested</td></tr>
<tr><td>Veto escalation</td><td>A: COO; C: board for security</td><td>Continuity → COO; security → SG → board</td></tr>
<tr><td>Slide 10 / process slide</td><td>A: replace Gartner; B: replace slide 10</td><td><b>Open</b>: group decides</td></tr></table>""")

slide(6, "Hardest questions", "Five questions the jury is likely to ask on 16 December",
      """<ol class="q">
<li>"Your payback went from 3,9 to 2,9 years because two assumptions were raised. What evidence changed? If none, why should I approve against 2,9?" <span class="src">(A)</span></li>
<li>"Three quarters of the benefit is margin on extra volume. Which Sales executive has that volume in the commercial plan, and what if predictive maintenance only turns unplanned stops into planned ones?" <span class="src">(A, B)</span></li>
<li>"In February you test the jump host for all suppliers, but seven plants only get their IDMZ in H2 2027. Where does that jump host stand, and what runs until then?" <span class="src">(C, B)</span></li>
<li>"The Cyberbeveiligingswet has applied since August 2026. Are we registered today, and who may cut the link to a plant at three in the morning?" <span class="src">(C)</span></li>
<li>"Your gate-1 criterion counts Maximo work orders, but the pilot plant has no Maximo. How do you measure it there?" <span class="src">(B)</span></li>
</ol>""")

slide(7, "Improvements", "Make the CFO case and the risk claims honest first; the dependency table is the one piece of real work",
      """<div class="mx">
 <div></div><div class="ax">Low effort</div><div class="ax">Medium effort</div>
 <div class="ax">High effect</div>
 <div class="q hot"><b>Do first</b>Voorzichtig case as base or evidence for 70% / 60% · drop "op verzoek van de groep" and version residue · XP stays "middel / hoog" · NIS2 as present duty in decision 4 · isolation authority, RPO, 24/7 SOC · Sales budget owner</div>
 <div class="q hot"><b>Plan now</b>One dependency table: jump host vs IDMZ, Maximo in the pilot plant, MES template batch 2, backups, tabletop · ramp-up curve tied to gate thresholds · benefit measured on good output</div>
 <div class="ax">Medium effect</div>
 <div class="q"><b>Quick wins</b>Show the 47% margin derivation and gross stop exposure · trace the € 7,6 mln baseline · compressors out of category B · define G0–G3 · works council line · COBIT owner column</div>
 <div class="q"><b>If time allows</b>Category-B write conduit with binding approval (or drop B) · process/OT impact slide · supplier-compromise row · SAFe portfolio sentence · key custody, SL-T per zone</div>
</div>""")

oi = [("OI-R2-09", "Decision 3 is € 55,3 mln", "Group + CFO role", "blocks"),
      ("OI-23", "Two board decks: v3 (English, BC v2) vs export (Dutch, V7)", "Group / v3 owner", "blocks"),
      ("OI-R2-11", "Raised benefit assumptions: defend 2,9 and 3,9 jaar", "Group", "blocks"),
      ("Review", "Dependency table; XP rating; NIS2 present duty; isolation authority", "Group", "should"),
      ("OI-R2-02", "Poort 1 on 3–5 months of batch-1 data", "Group", "should"),
      ("OI-R2-03", "Delivery capacity in 2027", "Group", "should"),
      ("OI-R2-04", "NIS2 scope and category", "Group / legal", "should"),
      ("OI-12", "Gartner top 3 confirmation", "Group", "should"),
      ("OI-14", "Works council (OR)", "Group", "should"),
      ("OI-19", "Older files still show old values", "Eric, Albert, group", "should")]
slide(8, "Open items", "Two items block 16 December, one high item needs a CFO-proof answer; the rest weaken the PoV if left",
      '<table><tr><th>#</th><th>Item</th><th>Owner</th><th>Severity</th></tr>' + "".join(
          f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td><span class="pill {d}">{ {"blocks":"blocks","should":"should fix"}[d] if a!="OI-R2-11" else "high"}</span></td></tr>' for a, b, c, d in oi) +
      '</table><p class="src" style="margin-top:8px">Full list: exports/review/01-sync-review.md §5–6. Cosmetic items not shown.</p>')

html = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Buderus review round 2</title><style>{CSS}</style></head><body>{"".join(SL)}</body></html>'
p = os.path.join(OUT, "04-review-presentation.html")
open(p, "w", encoding="utf-8").write(html)
render_pdf(p, os.path.join(OUT, "04-review-presentation.pdf"))
os.makedirs(os.path.join(EXPORTS, "build", "review"), exist_ok=True)
screenshot_pages(p, os.path.join(EXPORTS, "build", "review", "r"), 1280, 720)
import pypdf  # noqa: E402
print("slides:", len(pypdf.PdfReader(os.path.join(OUT, "04-review-presentation.pdf")).pages))

# PPTX: one full-slide image per slide plus short speaker notes (for PowerPoint and Google Slides import).
from pptx import Presentation  # noqa: E402
from pptx.util import Emu  # noqa: E402
NOTES = [
    "Verdict of all three reviewers after round 2 and the discussion round. Scores 7,0–7,5, up from 6,0–6,5.",
    "What round 2 changed. Figures from model V7 (sync/model-v7.json). C2 was not applied on the group's decision.",
    "Case objectives scorecard against round 1. Detail in 03-case-objectives.md.",
    "One card per reviewer. B lowered from 7,5 to 7,0 after reading C's jump-host finding.",
    "Where the reviewers differed and how the joint statement settled it.",
    "Five questions the reviewers expect from the jury.",
    "Improvements ranked by effect and effort, from the three ranked lists and the joint statement.",
    "Open items for the group. Full list in 01-sync-review.md.",
]
prs = Presentation()
prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)
for i in range(1, N + 1):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.shapes.add_picture(os.path.join(EXPORTS, "build", "review", f"r-{i:02d}.png"), 0, 0, prs.slide_width, prs.slide_height)
    s.notes_slide.notes_text_frame.text = NOTES[i - 1]
prs.save(os.path.join(OUT, "04-review-presentation.pptx"))
print("pptx slides:", len(prs.slides))
