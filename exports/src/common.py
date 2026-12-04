# Shared pieces for the PoV and the decks: data, Carbon-style tokens, and the diagrams.
# One set of diagrams, used in both documents. All figures come from sync/model-v7.json and sync/besluiten.json (round 2).
# Round 1 used model-v6.json; the round-1 exports are kept in exports/round-1/.
import json
import os
import subprocess

SRC = os.path.dirname(os.path.abspath(__file__))
EXPORTS = os.path.dirname(SRC)
ROOT = os.path.dirname(EXPORTS)
MODEL = json.load(open(os.path.join(ROOT, "sync", "model-v7.json"), encoding="utf-8"))
BESLUITEN = json.load(open(os.path.join(ROOT, "sync", "besluiten.json"), encoding="utf-8"))["besluiten"]


def m(x, d=1):
    s = f"{abs(x):,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("−" if x < -1e-9 else "") + s


# IBM Carbon (g10 light): gray 100 / 70 / 60 / 20 / 10, blue 60 / 10, yellow 10 for flags.
FONTFACE = """
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-Light.woff2) format("woff2");font-weight:300}
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-Regular.woff2) format("woff2");font-weight:400}
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-Italic.woff2) format("woff2");font-weight:400;font-style:italic}
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-Medium.woff2) format("woff2");font-weight:500}
@font-face{font-family:"IBM Plex Sans";src:url(FONTS/IBMPlexSans-SemiBold.woff2) format("woff2");font-weight:600}
"""
TOKENS = """
:root{--text-primary:#161616;--text-secondary:#525252;--text-helper:#6f6f6f;--border:#e0e0e0;--border-strong:#8d8d8d;
--layer:#f4f4f4;--layer-2:#e8e8e8;--interactive:#0f62fe;--blue-10:#edf5ff;--blue-20:#d0e2ff;--blue-70:#0043ce;--blue-80:#002d9c;
--flag:#8e6a00;--flag-bg:#fcf4d6;--neg:#a2191f;color-scheme:light}
"""

# ----------------------------- diagrams -----------------------------
# Each diagram is plain HTML/CSS, sized with em so it scales with the container's font-size.
DIAGRAM_CSS = """
.dg{font-family:"IBM Plex Sans",Arial,sans-serif;color:var(--text-primary)}
.dg *{box-sizing:border-box}
/* architecture */
.arch{display:grid;grid-template-columns:7.2em 1fr 8.6em;gap:.35em}
.arch .lv{font-size:.78em;color:var(--text-secondary);padding:.5em .3em;border-top:1px solid var(--border)}
.arch .lv b{display:block;color:var(--text-primary);font-weight:600}
.arch .ly{background:var(--layer);padding:.45em .6em;border-left:3px solid var(--border-strong)}
.arch .ly.grp{border-left-color:var(--interactive)} .arch .ly.dmz{background:var(--blue-10);border-left-color:var(--blue-80)}
.arch .ly.plant{border-left-color:#525252} .arch .ly.line{border-left-color:#161616}
.arch .ly .t{font-weight:600;font-size:.92em} .arch .ly .d{font-size:.8em;color:var(--text-secondary);line-height:1.35}
.arch .chips{display:flex;flex-wrap:wrap;gap:.25em;margin-top:.3em}
.arch .chip{font-size:.72em;background:#fff;border:1px solid var(--border);padding:.1em .45em}
.arch .own{font-size:.75em;padding:.5em .4em;color:var(--text-secondary);border-top:1px solid var(--border)}
.arch .own b{color:var(--text-primary);display:block}
/* roadmap */
.rm{display:grid;grid-template-columns:10.5em repeat(3,1fr);gap:.3em}
.rm .yh{background:var(--blue-80);color:#fff;padding:.4em .6em;font-weight:600;display:flex;justify-content:space-between;align-items:baseline}
.rm .yh span{font-size:.72em;letter-spacing:.05em;text-transform:uppercase;font-weight:500;text-align:right}
.rm .yh.y2{background:var(--blue-70)} .rm .yh.y3{background:#161616}
.rm .tr{background:var(--layer);padding:.4em .55em;font-size:.82em;font-weight:600;line-height:1.2}
.rm .tr i{font-style:normal;color:var(--interactive);margin-right:.4em}
.rm .c{border:1px solid var(--border);padding:.35em .55em;background:#fff}
.rm .c b{display:block;font-size:.86em;font-weight:600;line-height:1.25} .rm .c span{font-size:.74em;color:var(--text-secondary)}
.rm .bt{padding:.35em .55em;font-size:.8em;border-top:2px solid var(--interactive);background:var(--blue-10)}
.rm .bt b{display:block} .rm .bt .g{color:var(--blue-80);font-weight:600;font-size:.9em}
.rm .safe{grid-column:1/-1;background:#161616;color:#fff;padding:.45em .7em;font-size:.8em;display:flex;justify-content:space-between;gap:1em}
.rm .safe b{letter-spacing:.04em}
/* gate flow */
.gate{display:grid;grid-template-columns:1.25fr .2fr 1fr .2fr 1fr;align-items:stretch;gap:.2em}
.gate .col{display:flex;flex-direction:column;gap:.3em}
.gate .bx{background:var(--layer);padding:.4em .55em;font-size:.8em;line-height:1.3;border-left:3px solid var(--border-strong)}
.gate .bx b{display:block;font-size:1.05em}
.gate .bx.adv{border-left-color:var(--interactive)} .gate .bx.dec{background:var(--blue-10);border-left-color:var(--blue-80)}
.gate .bx.veto{background:var(--flag-bg);border-left-color:var(--flag)}
.gate .ar{display:flex;align-items:center;justify-content:center;color:var(--text-helper);font-size:1.3em}
.gate .out{display:grid;grid-template-columns:1fr 1fr;gap:.25em}
.gate .out div{font-size:.75em;background:#fff;border:1px solid var(--border);padding:.25em .4em;text-align:center;font-weight:500}
/* chart */
.cf text{font-family:"IBM Plex Sans",Arial,sans-serif}
"""


def arch_diagram():
    return """
<div class="dg arch">
  <div class="lv"><b>Level 5</b>Extern</div>
  <div class="ly"><div class="t">OEM's en servicepartners · clouddiensten</div><div class="d">Leveranciers alleen via de centrale jump-host, tijdelijk en gelogd. Tunnels gaan pas dicht als de jump-host met die leverancier getest is.</div></div>
  <div class="own"><b>CISO</b>toegang en contracten</div>
  <div class="lv"><b>Level 4</b>Groep</div>
  <div class="ly grp"><div class="t">Groepsplatform voor data en AI (cloud)</div>
    <div class="chips"><span class="chip">ingest MQTT</span><span class="chip">lakehouse en tijdreeksen</span><span class="chip">ISA-95-datamodel, één OEE-definitie</span><span class="chip">MLOps: modellen ondertekend</span><span class="chip">OEE-cockpit</span><span class="chip">Maximo-koppeling (2027) · ERP · MES-sjabloon</span><span class="chip">SOC</span><span class="chip">jump-host</span></div></div>
  <div class="own"><b>Group IT</b>bouwt en beheert platform en standaarden</div>
  <div class="lv"><b>Level 3.5</b>IDMZ</div>
  <div class="ly dmz"><div class="t">Industriële DMZ per fabriek: de enige brug tussen IT en OT</div><div class="d">Firewallpaar (vanaf Q2 toegangsfirewall), broker, historian-replica, staging voor modellen en patches (de edge haalt op, de cloud duwt niets). Zones en conduits volgens IEC 62443. In 2027 in alle tien fabrieken.</div></div>
  <div class="own"><b>Groepsstandaard</b>CISO keurt elke conduit</div>
  <div class="lv"><b>Level 3</b>Fabriek</div>
  <div class="ly plant"><div class="t">Lokale MES-instantie · edge-cluster · lokale historian</div><div class="d">Draait door als de verbinding wegvalt; de edge buffert data. Passieve OT-monitoring naar de SOC; offline back-ups van PLC- en SCADA-configuraties; testopstelling per lijnklasse.</div></div>
  <div class="own"><b>Fabriek</b>beheert binnen de standaard</div>
  <div class="lv"><b>Level 0–2</b>Lijn</div>
  <div class="ly line"><div class="t">PLC, SCADA en safety (SIS) blijven lokaal en autonoom</div><div class="d">Zones per processtap; de 18 XP-lijnen in 2027 in een eigen cel. AI adviseert; categorie B: vaste PLC-functie, fail-safe.</div></div>
  <div class="own"><b>Fabriek / OT</b>go/no-go plantmanager</div>
</div>"""


ROADMAP_CELLS = [
    ("01", "Business & toepassingen", [("Pilottoepassingen", "Voorspellend onderhoud • live OEE in batch 1 vanaf Q3"),
                                       ("Bewezen toepassingen opschalen", "AI-kwaliteitscontrole"),
                                       ("AI-energieoptimalisatie", "Nieuwe waardegedreven toepassingen")]),
    ("02", "Architectuur & data", [("Startplatform en runway batch 2", "OEE-definitie • Maximo-koppeling"),
                                   ("Standaard platformbouwstenen", "MES- & data-integratie"),
                                   ("Platform optimaliseren", "Legacy-integratie")]),
    ("03", "IT/OT & beveiliging", [("Securitybasis in alle fabrieken", "OT-monitoring • XP-lijnen geïsoleerd • IDMZ overal • incidentrespons en getest herstel"),
                                   ("Segmentatie per lijn", "Veilige uitrol • NIS2-maatregelen"),
                                   ("Legacy-lijnen migreren", "Continue bewaking")]),
    ("04", "Governance & SAFe", [("Stuurgroep & agile teams", "Risicobereidheid • NIS2-verantwoordelijkheid Raad"),
                                 ("Sturen op de uitrol", "Poorten op waarde, risico en gereedheid"),
                                 ("Waardegedreven portfolio", "Continu verbeteren")]),
    ("05", "Mensen & verandering", [("Kennisinventarisatie & ambassadeurs", "Operators ontwerpen mee • tabletop-oefening"),
                                    ("Training & kennisdeling", "Adoptie per batch"),
                                    ("Vaardigheden borgen", "Nieuwe werkwijze verankeren")]),
]


def roadmap_diagram(compact=False):
    h = ['<div class="dg rm">', '<div></div>',
         '<div class="yh">2027<span>Fundament &amp; bewijzen</span></div>',
         '<div class="yh y2">2028<span>Opschalen &amp; standaardiseren</span></div>',
         '<div class="yh y3">2029<span>Optimaliseren &amp; uitbreiden</span></div>']
    for n, t, cells in ROADMAP_CELLS:
        h.append(f'<div class="tr"><i>{n}</i>{t}</div>')
        for a, b in cells:
            h.append(f'<div class="c"><b>{a}</b><span>{b}</span></div>')
    h.append('<div class="tr">Uitrol</div>')
    iy = MODEL["invest_year"]
    h.append(f'<div class="bt"><b>Securitybasis 10 fabrieken + batch 1 (Q3)</b>pilot + 2 fabrieken, 30 lijnen · tranche € {m(iy[0])} mln<br><span class="g">Besluit Raad 16 dec 2026</span></div>')
    h.append(f'<div class="bt"><b>Volgende batches · 7 fabrieken</b>72 standaardlijnen, Q2–Q4 · € {m(iy[1])} mln<br><span class="g">◆ Poort 1 · dec 2027 · waarde · risico · gereedheid</span></div>')
    h.append(f'<div class="bt"><b>Legacy-batch · 18 lijnen</b>geïsoleerd sinds 2027, nu migreren · € {m(iy[2])} mln<br><span class="g">◆ Poort 2 · dec 2028 · waarde · risico · gereedheid</span></div>')
    h.append('<div class="safe"><span><b>SAFe-LEVERCYCLUS</b> &nbsp; Prioriteren → PI-plan → Bouwen → Valideren → Meten → Leren → Aanpassen</span>'
             '<span>Poortuitkomst: doorgaan • aanpassen • opschalen • stoppen</span></div>')
    h.append('</div>')
    return "".join(h)


def gate_diagram():
    return """
<div class="dg gate">
  <div class="col">
    <div class="bx"><b>Waarde</b>Finance valideert OEE (groepsdefinitie), juistheid van meldingen en werkorders; Sales bevestigt het verkoopbare volume</div>
    <div class="bx"><b>Risico</b>CISO en OT: geen OT-incident door het programma; securitybasis af; herstel getest; uitzonderingen met einddatum</div>
    <div class="bx"><b>Gereedheid</b>Plantmanager: OT-nulmeting, IDMZ, champion, opleiding, onderhoudsvensters</div>
  </div>
  <div class="ar">→</div>
  <div class="col">
    <div class="bx adv"><b>Steering Group adviseert</b>Operations, Sales, Finance, IT, OT, Security, fabrieken; maandelijks</div>
    <div class="bx dec"><b>Raad van Bestuur besluit</b>over de volgende tranche</div>
    <div class="out"><div>Doorgaan</div><div>Aanpassen</div><div>Opschalen</div><div>Stoppen</div></div>
  </div>
  <div class="ar">+</div>
  <div class="col">
    <div class="bx veto"><b>Plantmanager: go/no-go</b>per fabriek en per lijn; geen centraal besluit heft een lokale stop op</div>
    <div class="bx veto"><b>CISO: blokkade</b>als het restrisico boven de risicobereidheid ligt</div>
  </div>
</div>"""


def cashflow_chart(width=520, height=210, fs=11):
    """Single-series bar chart of net cash flow per year (polarity: positive blue, negative gray), direct labels,
    cumulative position shown as a text row under the axis (no second axis)."""
    yrs, net, cum = MODEL["years"], MODEL["base"]["net"], MODEL["base"]["cum"]
    top, bot, left, right = fs + 8, 3 * fs + 22, 8, 8
    lo, hi = min(min(net), 0), max(net)
    ph = height - top - bot
    sy = lambda v: top + (hi - v) / (hi - lo) * ph
    bw = (width - left - right) / len(yrs)
    out = [f'<svg class="cf" viewBox="0 0 {width} {height}" width="100%" role="img" aria-label="Netto kasstroom per jaar">']
    y0 = sy(0)
    for i, (y, v) in enumerate(zip(yrs, net)):
        x = left + i * bw + bw * 0.22
        w = bw * 0.56
        y1, y2 = (sy(v), y0) if v >= 0 else (y0, sy(v))
        col = "#0f62fe" if v >= 0 else "#8d8d8d"
        out.append(f'<rect x="{x:.1f}" y="{y1:.1f}" width="{w:.1f}" height="{max(y2-y1,1):.1f}" fill="{col}" rx="2"/>')
        ly = y1 - 4 if v >= 0 else y2 + fs + 1
        out.append(f'<text x="{x+w/2:.1f}" y="{ly:.1f}" font-size="{fs}" text-anchor="middle" fill="#161616" font-weight="600">{m(v)}</text>')
        out.append(f'<text x="{x+w/2:.1f}" y="{height-bot+2*fs+12:.1f}" font-size="{fs}" text-anchor="middle" fill="#525252">{y}</text>')
        out.append(f'<text x="{x+w/2:.1f}" y="{height-bot+3*fs+18:.1f}" font-size="{fs-1}" text-anchor="middle" fill="#525252">cum. {m(cum[i])}</text>')
    out.append(f'<line x1="{left}" x2="{width-right}" y1="{y0:.1f}" y2="{y0:.1f}" stroke="#8d8d8d" stroke-width="1"/>')
    out.append('</svg>')
    return "".join(out)


def besluiten_html(cls="dec"):
    return f'<ol class="{cls}">' + "".join(f"<li><span><b>{b['titel']}.</b> {b['tekst']}</span></li>" for b in BESLUITEN) + "</ol>"


def render_pdf(html_path, pdf_path, extra=""):
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          "await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);"
          "await p.pdf({path:process.argv[2],preferCSSPageSize:true,printBackground:true});await b.close();})();")
    env = dict(os.environ)
    env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    subprocess.run(["node", "-e", js, html_path, pdf_path], check=True, env=env)


def screenshot_pages(html_path, out_prefix, width, height, selector=".slide"):
    """Screenshot every element matching selector (one PNG per slide), at 2x for people to see."""
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
          "const p=await b.newPage({viewport:{width:+process.argv[3],height:+process.argv[4]},deviceScaleFactor:2});"
          "await p.goto('file://'+process.argv[1]);await p.evaluate(()=>document.fonts.ready);"
          "const els=await p.$$(process.argv[5]);for(let i=0;i<els.length;i++){await els[i].screenshot({path:process.argv[2]+'-'+String(i+1).padStart(2,'0')+'.png'});}"
          "await b.close();})();")
    env = dict(os.environ)
    env["NODE_PATH"] = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    subprocess.run(["node", "-e", js, html_path, out_prefix, str(width), str(height), selector], check=True, env=env)


# ----------------------------- shared tables (round 2) -----------------------------
# C8: one AI-autonomy table, identical in paper and deck (Dutch rendering of sync/02-governance-risk.md §2.8).
AI_ROWS = [
    ("Voorspellend onderhoud: storingsrisico per machine", "A · adviseert", "Onderhoudsplanner bevestigt of wijst af; een bevestigde melding wordt een werkorder in Maximo; de monteur voert uit in een gepland venster", "Nee: onderhoud doen altijd mensen"),
    ("Live OEE per lijn", "A · informeert", "Ploegleider en plantmanagement handelen erop", "Nee: geen eigen actie"),
    ("AI-kwaliteitscontrole: product afkeuren", "A · adviseert (2028)", "Operator keurt af, herstelt of geeft vrij", "Ja, op zijn vroegst in 2029: automatische afkeurpoort via de PLC, per lijn bij G2"),
    ("AI-energieoptimalisatie: stand-by en pieken schakelen", "A · adviseert (2029)", "Ploegleider kiest de schakelmomenten", "Ja, alleen voor klimaat, verlichting en stand-by van niet-productie-apparatuur; perslucht is productie en blijft A; per lijn bij G2"),
    ("Onderhoudsassistent (taalmodel op handleidingen en historie)", "A · informeert", "Monteur", "Nee: nooit voor besturing"),
    ("Nieuwe toepassingen (roadmap 2029)", "A · adviseert standaard", "Per toepassing", "Alleen via de route hieronder"),
]
AI_RULE = ("<b>Regel.</b> AI adviseert, een mens beslist en handelt (categorie A). In categorie B schrijft de AI nooit zelf in de PLC: OT/Engineering bouwt de actie "
           "als vaste PLC-functie met harde grenzen, en de AI geeft alleen een vrijgavesignaal via één bewaakte schrijfverbinding per lijn (edge, celfirewall, "
           "enkele vaste tags, dubbel ondertekende modellen). Bij uitval of een waarde buiten de grenzen negeert de PLC het signaal en draait op de lokale instelling. "
           "Alleen voor omkeerbare acties, nooit aan safety-systemen (SIS), na minstens drie maanden bewijs in categorie A. De business owner vraagt aan; de "
           "safety-officer, de OT-changeboard en de CISO keuren elk bindend goed (besluit 4); daarna beslist de plantmanager per lijn bij G2, de poort waarop "
           "een toepassing op die lijn in productie gaat. Plantmanager of CISO kan altijd terug naar A; de PLC-functie gaat dan uit.")


def ai_table(cls=""):
    rows = "".join(f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in AI_ROWS)
    return (f'<table class="{cls}"><tr><th>AI-actie</th><th>Categorie nu</th><th>Wie beslist en handelt</th><th>Naar B?</th></tr>{rows}</table>')


# C16: exposure windows for risk #1 (cyber attack via the OT/IT boundary), likelihood / impact at the end of each period.
EXPOSURE = [
    ("Batch 1 (pilot + 2)", ["hoog / hoog", "middel / hoog", "laag / hoog", "laag / hoog", "laag / hoog"]),
    ("Volgende batches (7)", ["hoog / hoog", "middel / hoog", "middel / hoog", "laag / hoog", "laag / hoog"]),
    ("18 XP-lijnen", ["hoog / hoog", "middel / hoog", "middel / hoog", "middel / hoog", "laag / hoog"]),
]
EXPOSURE_COLS = ["dec 2026", "eind Q3 2027", "eind 2027", "eind 2028", "eind 2029"]


def exposure_table(cls=""):
    def c(v):
        k = v.split(" /")[0]
        col = {"hoog": "#fff1f1", "middel": "#fcf4d6", "laag": "#defbe6"}[k]
        return f'<td style="background:{col}">{v}</td>'
    head = "".join(f"<th>{x}</th>" for x in EXPOSURE_COLS)
    rows = "".join(f"<tr><td>{n}</td>{''.join(c(v) for v in vs)}</tr>" for n, vs in EXPOSURE)
    return f'<table class="{cls}"><tr><th>Kans / impact risico 1</th>{head}</tr>{rows}</table>'
