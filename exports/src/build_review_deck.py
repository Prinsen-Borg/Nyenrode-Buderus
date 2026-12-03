# Builds the 8-slide review presentation: exports/review/04-review-presentation.html and .pdf (English).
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
              f'<div class="foot"><span>Buderus case export · review of the PoV and board deck · Group 3 · 3 December 2026</span><span>{n} / {N}</span></div></section>')


slide(1, "Verdict", "Ready for the board after three fixes: re-sequence 2027, make decision 3 decidable, label assumptions",
      """<div class="grid3" style="margin-bottom:22px">
 <div class="card"><div class="big">6,0–6,5</div><p>out of 10 from all three reviewers after two rounds. Verdict: "ready after fixes".</p></div>
 <div class="card"><div class="big">7 / 16</div><p>case objectives fully met; 9 partly met; none missing (R1–R15 + central question).</p></div>
 <div class="card"><div class="big">3 blocks</div><p>open items that block 16 December: decision 3 at € 48 mln (OI-03), the unverified Gartner list (OI-11) and two board decks (OI-23).</p></div>
</div>
<div class="key"><b>Strong:</b> clear position, one cut for the core tension, sound hybrid architecture with an IDMZ, honest CFO case that reconciles.<br>
<b>Weak:</b> the 2027 plan uses things before they exist, gates have no numbers, and facts not in the case read as case facts.</div>""")

slide(2, "Storyline sync", "One thread from roadmap to deck: three batches, two gates, € 48 mln in three tranches",
      """<table><tr><th>Thread</th><th>Sync step</th><th>PoV</th><th>Deck</th><th>Check</th></tr>
<tr><td>Central choice: standardise the foundation, plants apply it, scale after proof</td><td>01–05</td><td>Thesis, decisions</td><td>1, 2</td><td>✓</td></tr>
<tr><td>Three batches, poort 1 end 2027, poort 2 end 2028</td><td>01 roadmap</td><td>§2, §3, §8</td><td>3, 5, 9</td><td>✓</td></tr>
<tr><td>Steering Group advises, board releases each tranche, plant go/no-go, CISO block</td><td>02 governance</td><td>§3</td><td>1, 5</td><td>✓</td></tr>
<tr><td>Hybrid and federated; control and MES local; IDMZ</td><td>03 architecture</td><td>§5</td><td>7</td><td>✓</td></tr>
<tr><td>€ 48 mln (15/23/10), payback 3,4 jaar, NPV5 € 29,8 mln</td><td>04 BC V6</td><td>§2, App. G</td><td>3</td><td>✓ one model file</td></tr>
<tr><td>Central team, champion per plant, € 6 mln</td><td>05 people</td><td>§7</td><td>8</td><td>✓</td></tr>
<tr><td>Five decisions word for word</td><td>besluiten.json</td><td>Decisions box</td><td>1, 10</td><td>✓ string check</td></tr></table>
<p class="b" style="font-size:19px;margin-top:12px">11 conflicts resolved by hierarchy (e.g. € 37 → 48 mln, energy 2029, local MES, one ART). Older files keep old values by the version rule (OI-19).</p>""")

rows = [("CQ", "Central question", "met"), ("R1", "Business case", "partly"), ("R2", "Governance", "partly"), ("R3", "Mandates, escalation", "partly"),
        ("R4", "Edge/cloud/hybrid, platform", "met"), ("R5", "Roles", "met"), ("R6", "Talent management", "met"), ("R7", "Skills development", "partly"),
        ("R8", "Cyber/OT/privacy risks", "partly"), ("R9", "COBIT 2019 measures", "partly"), ("R10", "Canvases, BAM, Gartner", "partly"),
        ("R11", "PoV, process/OT impact, change", "partly"), ("R12", "Max. five decisions", "met"), ("R13", "Core tension", "met"),
        ("R14", "SAFe, chain integration", "partly"), ("R15", "CFO lens", "met")]
half = (len(rows) + 1) // 2
def tbl(rs):
    return '<table><tr><th>ID</th><th>Objective</th><th>Status</th></tr>' + "".join(
        f'<tr><td><b>{a}</b></td><td>{b}</td><td><span class="pill {c}">{c}</span></td></tr>' for a, b, c in rs) + "</table>"
slide(3, "Scorecard", "Every objective is covered; nine are only partly met, mostly on gates, risk sequencing and COBIT depth",
      f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:28px">{tbl(rows[:half])}{tbl(rows[half:])}</div>'
      '<p class="src" style="margin-top:10px">Status after both review rounds. Detail and evidence: exports/review/03-case-objectives.md.</p>')

slide(4, "Reviewer verdicts", "Three lenses, one verdict: sound architecture, unsafe sequence",
      """<div class="grid3">
 <div class="card"><h3>A · IT strategy professor</h3><div class="big">6,5</div><p style="margin-top:6px">Real position paper, mature CFO case. Gates without numbers, invented facts, draft text left in, frameworks listed more than used. Lowered from 7 after B's runway finding.</p></div>
 <div class="card"><h3>B · IT/OT architect</h3><div class="big">6,0</div><p style="margin-top:6px">Textbook Purdue/IDMZ picture. Runway not one batch ahead: Maximo link, IDMZ and MES template land with the lines that need them. Effort under-costed; OEE undefined. Lowered from 6,5.</p></div>
 <div class="card"><h3>C · OT cyber lead</h3><div class="big">6,5</div><p style="margin-top:6px">Right OT mandates and no write-back. Missing incident response, recovery and NIS2; risk #1 left open in 7 plants until 2028; COBIT codes without owners.</p></div>
</div>
<p class="b" style="font-size:20px;margin-top:18px">All three signed one joint statement after a second exchange (exports/review/02-agent-review.md).</p>""")

slide(5, "Agree / disagree", "The reviewers agree on the fixes; they only differed on how much, and settled it",
      """<table><tr><th>Topic</th><th>Positions</th><th>Settled as</th></tr>
<tr><td>Non-case facts read as case facts</td><td>A, B, C found it independently</td><td>Label as working hypotheses</td></tr>
<tr><td>Runway and risk sequence</td><td>B found it; C strengthened it; A missed it, then agreed</td><td>2027 = runway + security baseline year</td></tr>
<tr><td>XP isolation in 2027</td><td>C: cheap; B: not on flat networks</td><td>OT monitoring + XP cell firewalls, budgeted</td></tr>
<tr><td>Plant veto</td><td>A: to COO; C: security to board; B: expiry dates</td><td>Security → SG → board; continuity → COO</td></tr>
<tr><td>Slide 10 repeats the decisions</td><td>B: drop; A, C: keep</td><td>Keep, one line each, add dependency view</td></tr>
<tr><td>Business case after re-phasing</td><td>A: one sensitivity; B, C: recalculate</td><td>Update tranches, timing, payback</td></tr>
<tr><td>NIS2</td><td>C: add; A: proportionate; B: wording</td><td>One risk row + clause in decision 4</td></tr>
<tr><td>Gartner on slide 4</td><td>A, B: wrong pairing; C: swap #3 only if tied to a measure</td><td><b>Open</b>: group decides</td></tr></table>""")

slide(6, "Hardest questions", "Five questions the jury is likely to ask on 16 December",
      """<ol class="q">
<li>"Your predictive-maintenance value in 2027 depends on Maximo work orders, but the Maximo integration comes in 2028. What happens to an alert in 2027?" <span class="src">(B)</span></li>
<li>"Which number must batch 1 hit at poort 1 for you to recommend stopping? If you can't name it, what is the board releasing € 23 mln against?" <span class="src">(A)</span></li>
<li>"Ransomware hits plant 4 in March 2027, before its IDMZ exists. Who isolates the plant, how long until lines run, and where are the PLC backups?" <span class="src">(C)</span></li>
<li>"Two-thirds of the value is extra output we can sell. Who in Sales committed to that, and why is Sales not at your table?" <span class="src">(A)</span></li>
<li>"Are the ten plants, the XP lines and the OEM tunnels our situation or your assumption? What changes if the January baseline shows otherwise?" <span class="src">(A, B, C)</span></li>
</ol>""")

slide(7, "Improvements", "Do the three high-effect, low-effort fixes first; re-sequencing 2027 is the one that costs real work",
      """<div class="mx">
 <div></div><div class="ax">Low effort</div><div class="ax">Medium effort</div>
 <div class="ax">High effect</div>
 <div class="q hot"><b>Do first</b>Label non-case facts as hypotheses · quantitative gate criteria + harmonised OEE definition · bounded veto with expiry dates · Sales owns sellable output · remove draft text · NIS2 clause in decision 4 · IR and recovery block</div>
 <div class="q hot"><b>Plan now</b>Re-sequence 2027: OT monitoring and XP cell firewalls in all plants, batch-2 runway and minimal Maximo link in tranche 1, tunnels closed after a redundant jump-host · update tranches, timing and payback</div>
 <div class="ax">Medium effect</div>
 <div class="q"><b>Quick wins</b>Signed model/patch flows with rollback · state which AI actions are human vs PLC-integrated · lock-in exit criteria · one SAFe sentence (tranche = guardrail) · condense slide 10 · works council step</div>
 <div class="q"><b>If time allows</b>COBIT owner + practice + metric per objective (add DSS02, EDM01) · process/OT impact slide · re-motivate Gartner #3 · position-paper shape (three arguments + conclusion)</div>
</div>""")

oi = [("OI-03", "Decision 3 at € 48 mln, not € 37 mln", "Group + CFO role", "blocks"),
      ("OI-23", "Two board decks: v3 (BC v2, 4 phases) vs export (V6); governance now aligned", "Group / v3 owner", "blocks"),
      ("OI-11", "Verify Gartner 2026 list at the source", "Anyone with browser", "blocks"),
      ("Review", "Re-sequence 2027 and update the business case", "Group (BC owner)", "should"),
      ("Review", "Gate thresholds, OEE definition, bounded veto", "Group", "should"),
      ("Review", "Label non-case facts; remove draft text", "Group", "should"),
      ("OI-04", "RvC-approved amount unknown", "Group", "should"),
      ("OI-07", "Escalation threshold (chair now shown as proposed: COO)", "Group", "should"),
      ("OI-18", "APA details for some sources", "Eric / group", "should"),
      ("OI-19", "Older files still show old values", "Eric, Albert, group", "should")]
slide(8, "Open items", "Three items block 16 December; the rest weaken the PoV if left",
      '<table><tr><th>#</th><th>Item</th><th>Owner</th><th>Severity</th></tr>' + "".join(
          f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td><span class="pill {d}">{ {"blocks":"blocks","should":"should fix"}[d] }</span></td></tr>' for a, b, c, d in oi) +
      '</table><p class="src" style="margin-top:8px">Full list of 23 items with decisions needed: exports/review/01-sync-review.md §6–7. Cosmetic items not shown.</p>')

html = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Buderus export review</title><style>{CSS}</style></head><body>{"".join(SL)}</body></html>'
p = os.path.join(OUT, "04-review-presentation.html")
open(p, "w", encoding="utf-8").write(html)
render_pdf(p, os.path.join(OUT, "04-review-presentation.pdf"))
os.makedirs(os.path.join(EXPORTS, "build", "review"), exist_ok=True)
screenshot_pages(p, os.path.join(EXPORTS, "build", "review", "r"), 1280, 720)
import pypdf  # noqa: E402
print("slides:", len(pypdf.PdfReader(os.path.join(OUT, "04-review-presentation.pdf")).pages))
