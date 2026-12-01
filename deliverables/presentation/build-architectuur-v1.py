# Bouwt v1-architectuur-deck (HTML, PDF en PPTX) voor de Buderus-case.
# As-is architectuur (centraal IT + fabrieken), capabilities uit business case v5, architecture runway en doelarchitectuur.
# Run: python3 build-architectuur-v1.py   (vereist Node met Playwright + Chromium, en python-pptx)
# Kleuren en lettertype volgen design/tokens.css (DESIGN.md).
import os
import subprocess

from pptx import Presentation
from pptx.util import Emu

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, "v1-architectuur-deck")
HTML, PDF, PPTX = BASE + ".html", BASE + ".pdf", BASE + ".pptx"
PNG_DIR = os.path.join(HERE, ".build-architectuur")

# ---------------- Cijfers uit business case v5 (bedragen in € mln) ----------------
# Bron: deliverables/business-case/build-board-pdf-v5.py. Verander ze daar, en hier.
LEVERS = [("PdM", "Voorspellend onderhoud", 16.9), ("OEE", "Live OEE per lijn", 10.6),
          ("KWA", "AI-kwaliteitscontrole", 8.0), ("ENE", "AI-energiesturing", 2.4)]
INVEST = {"platform": 8, "ot": 7, "sensor": 12, "vision": 5, "energie": 2, "change": 3}
INVEST_LABEL = {"platform": "Data- en AI-platform, ERP/MES-integratie", "ot": "OT-segmentatie, security en edge",
                "sensor": "Sensoren en lijnkoppeling (120 lijnen)", "vision": "AI-camera's (≈ 60 stations)",
                "energie": "Energiemetering (10 fabrieken)", "change": "Verandering, training, programma"}
INVEST_SHORT = {"platform": "Platform", "ot": "OT en edge", "sensor": "Sensoren", "vision": "Camera's", "energie": "Energie", "change": "Verandering"}
WAVES = [("2027", 20), ("2028", 12), ("2029", 5)]
RUN = 7
BATEN = sum(v for _, _, v in LEVERS)
INV_TOT = sum(INVEST.values())
assert round(BATEN, 1) == 37.9 and INV_TOT == 37 and sum(w for _, w in WAVES) == INV_TOT


def eur(x, d=1):
    return "€ " + f"{x:.{d}f}".replace(".", ",")


# ---------------- Capabilities: wat de vier toepassingen nodig hebben ----------------
# need: 2 = noodzakelijk, 1 = gedeeltelijk, 0 = niet. Volgorde = LEVERS.
# asis/doel: volwassenheid 0–3 (aanname, op basis van werkdeck v1 dia 3). eig = eigenaar. golf = eerste golf.
CAPS = [
    ("Verbinden", "C1", "Machine- en sensorkoppeling", "OPC UA/MQTT; retrofit-sensoren; gateway voor Profibus", (2, 2, 1, 2), "sensor", 1, 3, "Fabriek OT", "2027"),
    ("Verbinden", "C2", "Edge-gateway met buffering", "Verzamelen, bufferen bij uitval, lokaal rekenen", (2, 2, 2, 2), "ot", 1, 3, "Groep std., fabriek beheert", "2027"),
    ("Verbinden", "C3", "Energiesubmetering", "Meters per lijn en per grote verbruiker", (0, 0, 0, 2), "energie", 0, 2, "Fabriek", "2028"),
    ("Verbinden", "C4", "Vision-stations met edge-AI", "Camera + rekenkracht aan de lijn, reactie < 1 s (aanname)", (0, 0, 2, 0), "vision", 0, 3, "Fabriek OT", "2028"),
    ("Beveiligen", "C5", "OT-segmentatie en IDMZ", "IEC 62443 zones en conduits; geen direct IT↔OT-verkeer", (2, 2, 2, 2), "ot", 0, 3, "Groep std. (CISO)", "2027"),
    ("Beveiligen", "C6", "Beheerde remote access en OT-monitoring", "Jump-host, MFA, sessie-opname; assetinventaris; SOC", (2, 2, 2, 2), "ot", 0, 3, "Groep (CISO)", "2027"),
    ("Data & AI", "C7", "Industrieel dataplatform", "Event-streaming, tijdreeksen, lakehouse; één groepsplatform", (2, 2, 2, 2), "platform", 1, 3, "Group IT", "2027"),
    ("Data & AI", "C8", "Gemeenschappelijk datamodel en datakwaliteit", "ISA-95 assetmodel, één OEE-definitie, catalogus, lineage", (2, 2, 2, 2), "platform", 0, 3, "Group IT + Operations", "2027"),
    ("Data & AI", "C9", "MLOps", "Trainen, modelregister, monitoren, uitrol naar edge", (2, 1, 2, 1), "platform", 1, 3, "Group IT (data/AI-team)", "2027"),
    ("Toepassen", "C10", "MES-groepssjabloon", "Eén sjabloon, lokale MES-instanties per fabriek", (1, 2, 2, 0), "platform", 1, 3, "Group IT sjabloon, fabriek instantie", "2028"),
    ("Toepassen", "C11", "IT/OT-integratie ERP ↔ MES ↔ Maximo", "Orders heen, gereedmeldingen terug; advies wordt werkorder", (2, 1, 1, 0), "platform", 1, 3, "Group IT", "2027"),
    ("Toepassen", "C12", "Advies en dashboards op de vloer", "Eén OEE-cockpit; meldingen aan operator en monteur", (2, 2, 2, 2), "platform", 1, 3, "Operations", "2027"),
]
SHARED = [c[1] for c in CAPS if all(n == 2 for n in c[4])]
CAP_INVEST = {}
for c in CAPS:
    CAP_INVEST.setdefault(c[5], []).append(c[1])
assert set(CAP_INVEST) | {"change"} == set(INVEST)

# ---------------- Stijl (tokens uit design/tokens.css) ----------------
CSS = """
@page { size: 1280px 720px; margin: 0; }
:root {
  --ink:#18242f; --body:#3d4b57; --muted:#6b7a86; --line:#dde3e8; --canvas:#f4f6f8; --surface:#ffffff;
  --navy:#1f3a5f; --navy-2:#2d5487; --tint:#e9eff6; --flag:#b8741a; --flag-bg:#fbf1e3; --ok:#2f7a4f; --ok-bg:#e6f3eb;
  --bad:#a63d32; --bad-bg:#f8e9e7;
  --font:"Segoe UI", Inter, system-ui, -apple-system, "Helvetica Neue", Arial, sans-serif;
  color-scheme: light;
}
* { box-sizing:border-box; }
html,body { margin:0; padding:0; background:#c9d1d9; font-family:var(--font); color:var(--body); -webkit-print-color-adjust:exact; print-color-adjust:exact; }
.slide { width:1280px; height:720px; background:var(--surface); position:relative; overflow:hidden; padding:40px 56px 0;
         page-break-after:always; margin:0 auto 24px; }
@media print { html,body { background:#fff; } .slide { margin:0; } }
.slide:last-child { page-break-after:auto; }
.eyebrow { font-size:13px; font-weight:600; letter-spacing:.08em; text-transform:uppercase; color:var(--navy-2); }
h1 { font-size:30px; font-weight:650; color:var(--navy); margin:6px 0 6px; line-height:1.18; max-width:1080px; }
.lead { font-size:15.5px; line-height:1.5; margin:0 0 18px; max-width:1060px; }
h3 { font-size:15px; font-weight:650; color:var(--ink); margin:0 0 6px; }
.card { background:var(--surface); border:1px solid var(--line); border-radius:10px; padding:12px 14px; }
.soft { background:var(--canvas); border-radius:10px; padding:12px 14px; }
.key { background:var(--tint); border-left:4px solid var(--navy); border-radius:0 10px 10px 0; padding:12px 16px; color:var(--ink); }
.flagbox { background:var(--flag-bg); border-left:4px solid var(--flag); border-radius:0 10px 10px 0; padding:10px 14px; color:var(--ink); }
.open { color:var(--flag); font-weight:650; }
.foot { position:absolute; left:56px; right:56px; bottom:16px; display:flex; justify-content:space-between; font-size:11.5px; color:var(--muted);
        border-top:1px solid var(--line); padding-top:7px; }
.tag { display:inline-block; font-size:10.5px; font-weight:600; letter-spacing:.03em; padding:1px 7px; border-radius:9px; vertical-align:1px; white-space:nowrap; }
.t-case { background:var(--tint); color:var(--navy); }
.t-wd { background:#eef0f2; color:var(--body); border:1px solid var(--line); }
.t-bron { background:var(--ok-bg); color:var(--ok); }
.t-aan { background:var(--flag-bg); color:var(--flag); }
.t-bc { background:var(--navy); color:#fff; }
table { width:100%; border-collapse:collapse; font-size:13.5px; }
th { background:var(--navy); color:#fff; text-align:left; font-weight:600; padding:7px 10px; font-size:13px; }
td { padding:6px 10px; border-bottom:1px solid var(--line); vertical-align:top; line-height:1.38; }
td.c, th.c { text-align:center; } td.n, th.n { text-align:right; font-variant-numeric:tabular-nums; white-space:nowrap; }
.grid2 { display:grid; grid-template-columns:1fr 1fr; gap:20px; }
.grid3 { display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }
.grid4 { display:grid; grid-template-columns:repeat(4,1fr); gap:14px; }
.kpi { background:var(--canvas); border-radius:10px; padding:12px 16px; border-top:3px solid var(--navy); }
.kpi .v { font-size:28px; font-weight:650; color:var(--navy); line-height:1.1; }
.kpi .l { font-size:13px; color:var(--muted); margin-top:3px; }
ul.b { margin:0; padding-left:18px; font-size:14px; line-height:1.45; } ul.b li { margin-bottom:4px; }
.small { font-size:12px; color:var(--muted); line-height:1.4; }
.num { display:inline-flex; width:24px; height:24px; border-radius:50%; background:var(--navy); color:#fff; font-size:13px; font-weight:650;
       align-items:center; justify-content:center; margin-right:8px; flex:none; }
/* diagram blocks */
.lvl { font-size:11px; font-weight:700; letter-spacing:.06em; text-transform:uppercase; color:var(--navy-2); }
.sys { background:var(--surface); border:1px solid var(--line); border-radius:8px; padding:6px 9px; font-size:12.5px; line-height:1.3; }
.sys b { display:block; color:var(--ink); font-size:12.5px; }
.sys.miss { border:1.5px dashed var(--bad); background:var(--bad-bg); color:var(--bad); }
.sys.miss b { color:var(--bad); }
.gapband { border:1.5px dashed var(--bad); background:var(--bad-bg); color:var(--bad); border-radius:8px; padding:7px 12px; font-size:13px; font-weight:600; }
.dots { letter-spacing:2px; color:var(--navy); font-size:13px; white-space:nowrap; }
.dots .e { color:#c3ccd4; }
.tight td { padding:3px 8px; line-height:1.25; } .tight th { padding:5px 8px; }
.title-slide { background:var(--navy); color:#fff; padding:0; }
"""

FOOT_TXT = "Buderus · Architectuur Digitale Fabriek · Groep 3 · fictieve casus, Advanced IT Program no. 15"
LEGEND = ('<span class="tag t-case">case</span> <span class="tag t-wd">werkdeck</span> <span class="tag t-bc">BC v5</span> '
          '<span class="tag t-bron">bron</span> <span class="tag t-aan">aanname</span>')

SLIDES = []   # (html, speaker notes)


def slide(eyebrow, title, body, notes, lead=None, legend=True):
    n = len(SLIDES) + 1
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    SLIDES.append((f"""
<section class="slide">
  <div class="eyebrow">{eyebrow}</div>
  <h1>{title}</h1>
  {lead_html}
  {body}
  <div class="foot"><span>{FOOT_TXT}</span><span>{LEGEND if legend else ''}&nbsp;&nbsp;&nbsp;{n}</span></div>
</section>""", notes))


def tag(kind, txt=None):
    cls = {"case": "t-case", "wd": "t-wd", "bc": "t-bc", "bron": "t-bron", "aan": "t-aan"}[kind]
    label = txt or {"case": "case", "wd": "werkdeck", "bc": "BC v5", "bron": "bron", "aan": "aanname"}[kind]
    return f'<span class="tag {cls}">{label}</span>'


def dots(v, maxv=3):
    return f'<span class="dots">{"●" * v}<span class="e">{"●" * (maxv - v)}</span></span>'


# ======================= 1 · Titel =======================
SLIDES.append((f"""
<section class="slide title-slide">
  <div style="position:absolute;inset:0;padding:72px 80px;">
    <div style="font-size:14px;letter-spacing:.1em;text-transform:uppercase;color:#bcd0e8;font-weight:600">Point of View CIO · onderbouwing bij besluit 1: architectuur</div>
    <div style="font-size:52px;font-weight:650;line-height:1.1;margin-top:26px;max-width:980px">Architectuur Digitale Fabriek</div>
    <div style="font-size:23px;line-height:1.4;margin-top:18px;max-width:980px;color:#dbe6f2">Van gefragmenteerde silo's naar één digitaal fundament: as-is, benodigde capabilities, architecture runway en doelarchitectuur 2029</div>
    <div style="display:flex;gap:14px;margin-top:46px">
      {''.join(f'<div style="background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.22);border-radius:10px;padding:14px 18px;width:250px"><div style="font-size:13px;color:#bcd0e8;font-weight:600;letter-spacing:.06em">{a}</div><div style="font-size:17px;margin-top:4px">{b}</div></div>' for a, b in [("A · AS-IS", "Centraal IT en fabrieken vandaag"), ("B · CAPABILITIES", "Wat de business case vraagt"), ("C · RUNWAY", "Het fundament vóór de toepassingen"), ("D · DOELARCHITECTUUR", "Hybride en federatief, 2029")])}
    </div>
    <div style="position:absolute;left:80px;bottom:78px;font-size:15px;color:#c9d7e7">Louw Fokker, CIO · Raad van Bestuur 16 december 2026 · werkt business case v5 (€ {INV_TOT} mln, vier toepassingen) technisch uit</div>
    <div style="position:absolute;left:80px;bottom:52px;font-size:12px;color:#8fa6c2">Fictieve casus · Groep 3 · Nyenrode Business University</div>
  </div>
</section>""", "Deze deck werkt besluit 1 uit de business case v5 uit: de architectuur. Opbouw: waar staan we (as-is), wat vraagt de business case (capabilities), wat bouwen we eerst (runway) en waar komen we uit (doelarchitectuur). Alle cijfers zijn gelabeld: case, werkdeck, business case v5, bron of aanname."))

# ======================= 2 · Samenvatting =======================
slide("Samenvatting", "Besturing blijft lokaal, intelligentie wordt centraal, met een harde grens ertussen",
      f"""
<div class="grid4" style="margin-bottom:18px">
  <div class="kpi"><div class="v">10 / 120</div><div class="l">fabrieken / lijnen, waarvan 18 legacy {tag('bc')}</div></div>
  <div class="kpi"><div class="v">0</div><div class="l">fabrieken met een standaard OT-DMZ vandaag {tag('wd')}</div></div>
  <div class="kpi"><div class="v">{eur(BATEN)} mln</div><div class="l">baten per jaar vanaf 2029, vier toepassingen {tag('bc')}</div></div>
  <div class="kpi"><div class="v">€ {INV_TOT - INVEST['change']} mln</div><div class="l">van de € {INV_TOT} mln investering is technologie {tag('bc')}</div></div>
</div>
<div class="grid3">
  <div class="soft"><h3>A · Waar staan we</h3><ul class="b">
    <li>Centraal IT en de fabrieken zijn twee werelden, gekoppeld via nachtelijke batches en CSV-bestanden.</li>
    <li>Geen OT-DMZ; leveranciers loggen in via eigen tunnels.</li>
    <li>De pilot werkt, maar als losse sandbox die niet opschaalt.</li></ul></div>
  <div class="soft"><h3>B · Wat is nodig</h3><ul class="b">
    <li>De vier toepassingen vragen {len(CAPS)} capabilities in vier domeinen.</li>
    <li>{len(SHARED)} daarvan delen ze alle vier: dat is het fundament.</li>
    <li>De grootste gaten zitten in beveiligen en data, niet in de AI zelf.</li></ul></div>
  <div class="soft" style="background:var(--tint)"><h3>C/D · Waar gaan we heen</h3><ul class="b">
    <li>Hybride en federatief: één groepsplatform, lokale besturing en edge.</li>
    <li>Per fabriek een IDMZ als enige brug tussen IT en OT.</li>
    <li>De runway loopt één golf voor op de toepassingen; legacy als laatste.</li></ul></div>
</div>
<div class="key" style="margin-top:18px;font-size:15.5px"><b>Besluit 1.</b> Eén centraal data- en AI-platform voor de groep; besturing van machines (PLC/SCADA) blijft lokaal in elke fabriek. {tag('bc')}</div>
""", "Antwoord eerst. De architectuurkeuze volgt rechtstreeks uit de business case: het fundament is een vaste kost die pas renderend wordt als meerdere toepassingen en fabrieken erop draaien. Daarom één groepsplatform. Tegelijk mag een fabriek nooit stilvallen door een netwerk- of cloudstoring: daarom blijven besturing en edge lokaal.")

# ======================= 3 · As-is diagram =======================
def col(title, color, bg, rows):
    items = "".join(f'<div class="sys" style="border-color:{color}33"><span class="lvl" style="color:{color}">{l}</span><b style="font-weight:600">{s}</b>{d}</div>' for l, s, d in rows)
    return (f'<div style="border:2px solid {color};background:{bg};border-radius:10px;padding:9px 10px;display:flex;flex-direction:column;gap:7px">'
            f'<div class="lvl" style="color:{color}">{title}</div>{items}</div>')


slide("A · As-is · centraal IT en fabrieken (ISA-95 / Purdue)", "Vandaag: drie werelden en geen veilige brug tussen IT en OT",
      f"""
<div style="display:grid;grid-template-columns:92px 1fr;gap:10px">
  <div style="display:flex;flex-direction:column;gap:10px;font-size:12px;color:var(--muted);font-weight:600">
    <div style="height:118px;display:flex;align-items:center">Level 4<br>Enterprise</div>
    <div style="height:38px;display:flex;align-items:center;color:var(--bad)">Level 3.5<br>ontbreekt</div>
    <div style="height:64px;display:flex;align-items:center">Level 3<br>Operations</div>
    <div style="height:64px;display:flex;align-items:center">Level 2<br>Supervisie</div>
    <div style="height:64px;display:flex;align-items:center">Level 0–1<br>Besturing</div>
  </div>
  <div style="display:flex;flex-direction:column;gap:10px">
    <div style="border:2px solid var(--navy);background:var(--tint);border-radius:10px;padding:9px 12px;height:118px">
      <div style="display:flex;justify-content:space-between"><span class="lvl">Centraal Group IT (enterprise en data)</span><span class="lvl" style="color:var(--muted)">alleen nachtelijke batch-sync</span></div>
      <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:9px;margin-top:8px">
        <div class="sys"><b>SAP ECC 6.0 (ERP)</b>Finance en orders in batches</div>
        <div class="sys"><b>Siemens Teamcenter</b>Centraal PLM en CAD-specs</div>
        <div class="sys"><b>SQL Server 2016 DWH</b>Financiële BI-kubus, silo</div>
        <div class="sys"><b>Power BI + Excel OEE</b>Handmatige CSV-imports per fabriek</div>
        <div class="sys miss"><b>Centraal AI / MLOps</b>Ontbreekt</div>
      </div>
    </div>
    <div class="gapband" style="height:38px;display:flex;justify-content:space-between;align-items:center"><span>IT/OT-gat: geen standaard OT-DMZ · directe OEM-tunnels (TeamViewer/VPN) · handmatige CSV/SFTP-overdracht</span><span>geen edge-buffering</span></div>
    <div style="display:grid;grid-template-columns:1fr 1.15fr 1fr;gap:10px">
      {col("Pilotfabriek · 1 lijn", "#2f7a4f", "#f3faf6", [("L3 MES en historian", "Hydra MES + InfluxDB (PoC)", ""), ("L2 Edge en cloud-sandbox", "Node-RED-gateway → Azure ML", ""), ("L0–L1 Besturing en IoT", "Siemens S7-1500 + OPC UA", "")])}
      {col("Standaardlijnen · 102", "#1f3a5f", "#f7f9fb", [("L3 Lokale operations", "Wonderware MES + IBM Maximo", ""), ("L2 Lokale SCADA", "Siemens WinCC en Ignition HMI", ""), ("L0–L1 Realtime besturing", "S7-1500 en ControlLogix PLC's", "")])}
      {col("Legacy-lijnen · 18 (≈ € 300 mln omzet)", "#b8741a", "#fdf8f0", [("L3 Registratie vloer", "Papieren logs en Access-databases", ""), ("L2 Operatorpanelen", "WinCC v6.0 op Windows XP/7", ""), ("L0–L1 Eigen veldbussen", "Siemens S7-300 (Profibus/RS-485)", "")])}
    </div>
  </div>
</div>
<p class="small" style="margin-top:10px">Bron: groepswerkdeck v1, dia 3 (Albert + Daniel) {tag('wd')}. Systeemnamen zijn een groepsaanname binnen de fictieve casus; de casus noemt alleen "legacy, industriële systemen, sensoren en lokale OT-oplossingen" {tag('case')}. Aantal lijnen: zie dia 6.</p>
""", "Dit is het werkdeck van Albert en Daniel, overgezet in onze huisstijl. Lees van boven naar beneden: centraal staan ERP, PLM en een financieel datawarehouse; in de fabrieken drie generaties techniek. Ertussen zit geen gecontroleerde laag: geen OT-DMZ, en leveranciers komen via hun eigen tunnels binnen. De pilot draait als een losse sandbox naast de rest.")

# ======================= 4 · As-is centraal vs fabriek =======================
ASIS = [
    ("Applicaties", "SAP ECC 6.0, Teamcenter; standaardonderhoud ECC loopt eind 2027 af " + tag("bron"),
     "Wonderware MES + Maximo, per fabriek eigen configuratie; pilot op Hydra MES", "Papieren logs, Access",
     "Geen gedeeld procesmodel; tweede MES-product door de pilot"),
    ("Data en analytics", "SQL Server 2016 DWH: financiële kubus; extended support eindigde juli 2026 " + tag("bron"),
     "Lokale historians, eigen OEE-definities", "Geen digitale data",
     "Geen groepsbrede OEE; geen trainingsdata voor AI"),
    ("Integratie", "Nachtelijke batch-sync met de fabrieken", "Punt-tot-punt; CSV/SFTP met de hand", "Geen",
     "Data is ≥ 24 uur oud; geen live sturing"),
    ("Netwerk en security", "Kantoornetwerk met eigen firewall", "Vlakke fabrieksnetwerken; OEM-tunnels (TeamViewer/VPN)",
     "Windows XP/7 zonder patches " + tag("bron"), "Ransomware kan van kantoor naar lijn; geen zicht op leveranciers"),
    ("AI", "Geen centraal AI-team of MLOps", "Azure ML-sandbox alleen in de pilot", "Geen",
     "Pilotmodel is niet herhaalbaar naar andere lijnen"),
    ("Organisatie", "Group IT beheert alleen IT", "OT bij lokale engineering; geen OT-security-eigenaar " + tag("aan"), "Kennis bij enkele monteurs " + tag("aan"),
     "Niemand is eigenaar van de IT/OT-grens"),
]
slide("A · As-is · per domein", "Centraal IT en de fabrieken werken langs elkaar heen; niemand is eigenaar van de grens",
      f"""
<table>
  <tr><th style="width:13%">Domein</th><th style="width:23%">Centraal Group IT</th><th style="width:23%">Fabrieken: pilot en standaardlijnen</th><th style="width:16%">Legacy-lijnen (18)</th><th>Gevolg voor de business case</th></tr>
  {''.join(f'<tr><td><b style="color:var(--ink)">{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td style="color:var(--ink)">{e}</td></tr>' for a, b, c, d, e in ASIS)}
</table>
<p class="small" style="margin-top:10px">Systemen: werkdeck v1 {tag('wd')}. Ondersteuningsdata: openbare lifecycle-pagina's van SAP en Microsoft {tag('bron')}, zie context/sources.md. Rij "Organisatie": onze inschatting {tag('aan')}, te toetsen met de plantmanagers.</p>
""", "Dezelfde as-is, nu per domein. Twee dingen springen eruit. Eén: delen van het centrale landschap lopen zelf uit onderhoud (SQL Server 2016 is sinds juli 2026 uit extended support; SAP ECC standaardonderhoud stopt eind 2027). Dat is een kans: het datawarehouse vervangen we toch, dus doe het meteen goed. Twee: niemand is eigenaar van de grens tussen IT en OT. Dat lossen we op met architectuur én governance.")

# ======================= 5 · Knelpunten -> business case =======================
lv = {k: v for k, _, v in LEVERS}
KNEL = [
    ("Geen OT-DMZ, vlakke netwerken", "Geen enkele lijn mag veilig gekoppeld worden", f"Alle vier: {eur(BATEN)} mln", "C5, C6"),
    ("Handmatige CSV, nachtelijke batch", "Geen live OEE; verliezen pas de volgende dag zichtbaar", f"Live OEE: {eur(lv['OEE'])} mln", "C2, C7, C8, C12"),
    ("Pilot als losse sandbox, geen MLOps", "Het model is niet over te zetten naar 120 lijnen", f"Voorspellend onderhoud: {eur(lv['PdM'])} mln", "C7, C9, C11"),
    ("Geen rekenkracht en buffer aan de lijn", "Geen AI-controle per station; data weg bij uitval", f"AI-kwaliteit: {eur(lv['KWA'])} mln", "C2, C4"),
    ("Geen meting van energie per lijn", "Geen basis om verbruik te sturen", f"AI-energie: {eur(lv['ENE'])} mln", "C3"),
    ("Legacy: XP/7 en Profibus op 18 lijnen", "Alleen via gateway te ontsluiten; hoog cyberrisico", "Golf 3; ≈ € 300 mln omzet in het geding " + tag("wd"), "C1, C5"),
    ("OEM-tunnels zonder toezicht", "Leveranciersafhankelijkheid, geen logging", "Risico, geen baat (R7)", "C6"),
]
slide("A · As-is · knelpunten", f"Zeven knelpunten blokkeren samen {eur(BATEN)} mln aan jaarlijkse baten",
      f"""
<table>
  <tr><th style="width:4%">#</th><th style="width:28%">Knelpunt vandaag</th><th style="width:31%">Wat het blokkeert</th><th style="width:24%">Toepassing en waarde per jaar {tag('bc')}</th><th>Opgelost door</th></tr>
  {''.join(f'<tr><td><span class="num">{i+1}</span></td><td><b style="color:var(--ink)">{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for i, (a, b, c, d) in enumerate(KNEL))}
</table>
<div class="key" style="margin-top:14px">De bottleneck is niet het AI-model maar de IT/OT-grens: segmentatie, integratie en eigenaarschap. Zonder knelpunt 1 is er geen business case, hoe goed de pilot ook werkt.</div>
""", "Hier koppelen we de as-is aan het geld. Elk knelpunt blokkeert een concrete toepassing uit de business case. Knelpunt 1 blokkeert ze allemaal: zonder gecontroleerde IT/OT-grens mag geen lijn aan het platform. De codes C1–C12 verwijzen naar de capabilities op de volgende dia's.")

# ======================= 6 · Kalibratie =======================
KAL = [
    ("Aantal lijnen", "102 standaardlijnen (72 batterij / 48 assemblage) + 18 legacy", "120 lijnen: 102 standaard + 18 legacy. Verdeling per type is open.", "72 + 48 = 120, niet 102. BC v5 rekent met 120 (18 legacy)."),
    ("Productmix", "Batterijproductie en assemblage", "Assemblage plus componenten: warmtewisselaars, lektest, end-of-line test", "Buderus maakt ketels, warmtepompen en boilers (bedrijfsreferentie)."),
    ("MES", "Centraal MES in Amsterdam (concept-docx)", "Groepssjabloon; lokale MES-instantie per fabriek", "De fabriek moet doordraaien als de verbinding wegvalt."),
    ("Pilotstack", "Hydra MES + InfluxDB + Node-RED → Azure ML", "Leerbron, geen standaard; herbouwen op het groepsplatform", "Een PoC heeft geen beveiliging, beheer of MLOps."),
    ("Cloudplatform", "Azure ML (uit de pilot)", "Platformkeuze na eisen- en leveranciersreview", "Lock-in vermijden; open punt 11."),
    ("Remote access", "OEM's via TeamViewer/VPN direct op de lijn", "Alleen via jump-host in de IDMZ, met MFA en sessie-opname", "IEC 62443 conduit; verplichte groepsstandaard."),
]
slide("A · As-is · kalibratie", "We hebben het werkdeck getoetst aan de casus en de business case, zoals bij de business case zelf",
      f"""
<table>
  <tr><th style="width:12%">Onderwerp</th><th style="width:27%">Werkdeck / concept {tag('wd')}</th><th style="width:31%">Gekalibreerd uitgangspunt</th><th>Waarom</th></tr>
  {''.join(f'<tr><td><b style="color:var(--ink)">{a}</b></td><td>{b}</td><td style="color:var(--ink)">{c}</td><td>{d}</td></tr>' for a, b, c, d in KAL)}
</table>
<div class="flagbox" style="margin-top:14px"><span class="open">Open:</span> de groep bevestigt het aantal lijnen per type en kiest welk MES-product het groepssjabloon wordt (Wonderware of Hydra). Beide veranderen de architectuur niet, wel de kosten per lijn.</div>
""", "Net als bij de business case hebben we het concept niet blind overgenomen. Het werkdeck is een goede basis, maar bevat een rekenfout in de lijnen, een productmix die niet bij Buderus past, en een centraal MES dat botst met continuïteit. Deze kalibratie houdt de architectuur verdedigbaar tegenover de jury.")

# ======================= 7 · Capabilities matrix =======================
def mark(n):
    return {2: '<span style="display:inline-block;width:13px;height:13px;border-radius:50%;background:var(--navy);vertical-align:-1px"></span>', 1: '<span style="display:inline-block;width:13px;height:13px;border-radius:50%;border:2px solid var(--navy);background:linear-gradient(90deg,var(--navy) 50%,transparent 50%);vertical-align:-1px"></span>', 0: '<span style="color:#c3ccd4">·</span>'}[n]


rows7 = ""
prev = None
for dom, code, name, desc, need, inv, *_ in CAPS:
    if dom != prev:
        rows7 += f'<tr><td colspan="7" style="background:var(--canvas);font-weight:650;color:var(--navy-2);font-size:12px;letter-spacing:.06em;text-transform:uppercase;padding:4px 10px">{dom}</td></tr>'
        prev = dom
    shared = code in SHARED
    rows7 += (f'<tr{" style=\"background:#f7fafd\"" if shared else ""}><td style="white-space:nowrap"><b style="color:var(--ink)">{code}</b></td><td><b style="color:var(--ink)">{name}</b> <span class="small">· {desc}</span></td>'
              + "".join(f'<td class="c">{mark(n)}</td>' for n in need) + f'<td class="small" style="white-space:nowrap">{INVEST_SHORT[inv]} · € {INVEST[inv]} mln</td></tr>')
slide("B · Capabilities · afgeleid uit de business case", f"Vier toepassingen vragen {len(CAPS)} capabilities; {len(SHARED)} daarvan delen ze alle vier",
      f"""
<table class="tight" style="font-size:12.5px">
  <tr><th style="width:5%">Code</th><th style="width:50%">Capability</th>
  {''.join(f'<th class="c" style="width:8%">{n}<br><span style="font-weight:400;font-size:11px">{eur(v)} mln/jr</span></th>' for _, n, v in LEVERS)}
  <th>Investeringspost {tag('bc')}</th></tr>
  {rows7}
</table>
<p class="small" style="margin-top:6px">● noodzakelijk &nbsp; ◐ gedeeltelijk &nbsp; · niet nodig. Lichtblauwe rijen: gedeeld door alle vier ({', '.join(SHARED)}). Toewijzing aan toepassingen: onze analyse {tag('aan')}; bedragen uit business case v5 {tag('bc')}. Verandering en training (€ {INVEST['change']} mln) staat los van deze tabel.</p>
""", "Zo leiden we de capabilities af: per toepassing uit de business case vragen we wat er technisch nodig is. Het patroon is duidelijk: de gedeelde capabilities (edge, segmentatie, remote access, dataplatform, datamodel, advies op de vloer) zijn het fundament. Dat is ook het financiële argument uit de business case: het fundament is een vaste kost die pas loont als meerdere toepassingen erop draaien.", legend=True)

# ======================= 8 · Capability gap =======================
rows8 = "".join(
    f'<tr><td><b style="color:var(--ink)">{code}</b></td><td><b style="color:var(--ink)">{name}</b></td><td>{dom}</td><td class="c">{dots(a)}</td><td class="c">{dots(d)}</td>'
    f'<td class="c"><b style="color:{"var(--bad)" if d - a >= 3 else ("var(--flag)" if d - a == 2 else "var(--body)")}">{d - a}</b></td><td>{own}</td><td class="c">{w}</td></tr>'
    for dom, code, name, desc, need, inv, a, d, own, w in CAPS)
big = [c[1] for c in CAPS if c[7] - c[6] >= 3]
slide("B · Capabilities · gap", "De grootste gaten zitten in beveiligen en data, niet in de AI zelf",
      f"""
<div style="display:grid;grid-template-columns:1fr 300px;gap:20px">
<table style="font-size:12.8px">
  <tr><th>Code</th><th>Capability</th><th>Domein</th><th class="c">Vandaag</th><th class="c">Doel 2029</th><th class="c">Gat</th><th>Eigenaar</th><th class="c">Vanaf</th></tr>
  {rows8}
</table>
<div style="display:flex;flex-direction:column;gap:12px">
  <div class="key"><b>Gat van 3 niveaus:</b> {', '.join(big)}. Het gaat om segmentatie, remote access en een gemeenschappelijk datamodel: precies het deel dat de pilot oversloeg.</div>
  <div class="soft"><h3>Schaal</h3><p class="small" style="margin:0;color:var(--body);font-size:13px">0 = afwezig · 1 = lokaal of als PoC · 2 = gestandaardiseerd in een deel van de fabrieken · 3 = groepsstandaard, beheerd en gemeten.</p></div>
  <div class="flagbox" style="font-size:13px"><span class="open">Open:</span> scores zijn een eerste inschatting {tag('aan')} op basis van het werkdeck. Toetsen in een assessment per fabriek in golf 1.</div>
</div>
</div>
""", "De gap-analyse laat zien waar het werk zit. De AI-capabilities (MLOps) hebben in de pilot al een begin; de grootste gaten zitten in segmentatie, remote access en het datamodel. Dat bepaalt de volgorde van de runway: eerst beveiligen en verbinden, dan opschalen.")

# ======================= 9 · Doelarchitectuur =======================
def blk(t, d, style=""):
    return f'<div class="sys" style="{style}"><b>{t}</b>{d}</div>'


slide("D · Doelarchitectuur 2029", "Doel 2029: één groepsplatform, een IDMZ per fabriek, lokale besturing",
      f"""
<div style="display:grid;grid-template-columns:92px 1fr 150px;gap:10px">
  <div style="display:flex;flex-direction:column;gap:8px;font-size:12px;color:var(--muted);font-weight:600">
    <div style="height:44px;display:flex;align-items:center">Level 5<br>Extern</div>
    <div style="height:172px;display:flex;align-items:center">Level 4<br>Groep</div>
    <div style="height:62px;display:flex;align-items:center;color:var(--flag)">Level 3.5<br>IDMZ</div>
    <div style="height:62px;display:flex;align-items:center">Level 3<br>Fabriek</div>
    <div style="height:76px;display:flex;align-items:center">Level 0–2<br>Lijn</div>
  </div>
  <div style="display:flex;flex-direction:column;gap:8px">
    <div style="height:44px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px">
      {blk("OEM's en servicepartners", "alleen via jump-host, tijdelijk", "padding:4px 9px")}{blk("Cloud-diensten", "rekenkracht en opslag platform", "padding:4px 9px")}{blk("Klant- en productdata", "buiten scope (CRA apart)", "padding:4px 9px;color:var(--muted)")}
    </div>
    <div style="height:172px;border:2px solid var(--navy);background:var(--tint);border-radius:10px;padding:8px 10px">
      <div class="lvl">Groepsplatform · data en AI (centraal, cloud of hybride)</div>
      <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:7px;margin-top:6px">
        {blk("Ingest en streaming", "MQTT/Kafka vanuit alle edges · C7")}{blk("Lakehouse en tijdreeksen", "één opslag, vervangt DWH 2016 · C7")}{blk("Datamodel en catalogus", "ISA-95, één OEE-definitie · C8")}{blk("MLOps", "trainen, register, monitoren, uitrol · C9")}{blk("OEE-cockpit en advies", "groep en fabriek · C12")}
      </div>
      <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:7px;margin-top:6px">
        {blk("ERP", "SAP; S/4 apart besluit")}{blk("PLM", "Teamcenter")}{blk("Maximo (groep)", "werkorders · C11")}{blk("Identity en SOC", "IT + OT · C6")}{blk("MES-sjabloon", "standaard · C10")}
      </div>
    </div>
    <div style="height:62px;border:2px solid var(--flag);background:var(--flag-bg);border-radius:10px;padding:6px 10px">
      <div class="lvl" style="color:var(--flag)">Industrial DMZ per fabriek · groepsstandaard (IEC 62443) · C5, C6</div>
      <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin-top:4px;font-size:12px">
        <div>Firewallpaar, alleen toegestane conduits</div><div>Broker en historian-replica</div><div>Jump-host + MFA + sessie-opname</div><div>Patch- en antivirusserver</div>
      </div>
    </div>
    <div style="height:62px;display:grid;grid-template-columns:repeat(4,1fr);gap:8px">
      {blk("Lokale MES-instantie", "uit groepssjabloon; draait door bij uitval · C10")}{blk("Edge-cluster", "verzamelen, bufferen, lokaal AI · C2")}{blk("Lokale historian", "bron voor replica in IDMZ")}{blk("Energiemeters", "per lijn en grootverbruiker · C3")}
    </div>
    <div style="height:76px;display:grid;grid-template-columns:repeat(5,1fr);gap:8px">
      {blk("Zone A · assemblage", "PLC's, robots; sensoren · C1")}{blk("Zone B · lektest en vullen", "OPC UA naar edge")}{blk("Zone C · end-of-line test", "hoogspanning; vision · C4")}{blk("Zone D · firmware", "provisioning, geïsoleerd")}
      {blk("Safety (SIS)", "gasdetectie R290; volledig gescheiden", "border:1.5px solid var(--bad);background:var(--bad-bg)")}
    </div>
  </div>
  <div style="display:flex;flex-direction:column;gap:8px;font-size:12px">
    <div style="height:44px"></div>
    <div style="height:172px" class="soft"><b style="color:var(--navy)">Group IT</b><br>bouwt en beheert het platform en de standaarden</div>
    <div style="height:62px" class="soft"><b style="color:var(--flag)">Groepsstandaard</b><br>CISO keurt elke conduit</div>
    <div style="height:62px" class="soft"><b style="color:var(--navy)">Fabriek</b><br>beheert binnen de standaard</div>
    <div style="height:76px" class="soft"><b style="color:var(--navy)">Fabriek / OT</b><br>besturing blijft lokaal en autonoom</div>
  </div>
</div>
<p class="small" style="margin-top:8px">↑ Data stroomt omhoog via de IDMZ. ↓ Modellen gaan naar de edge, advies naar MES en Maximo. <b>Nooit</b> automatisch terugschrijven naar PLC of SIS zonder apart besluit {tag('bc', 'besluit 4')}. Zones: groepsdocument zones-en-conduits {tag('wd')}. Productnamen boven L3 zijn voorbeelden; de keuze volgt na een leveranciersreview.</p>
""", "Dit is de doelarchitectuur. Bovenaan het groepsplatform: één plek voor data, modellen en de OEE-cockpit. Daaronder per fabriek een IDMZ als enige brug tussen IT en OT. In de fabriek draaien MES en edge lokaal, zodat de fabriek doordraait als de verbinding wegvalt. Op de lijn deelt IEC 62443 de vloer op in zones; safety blijft volledig gescheiden. Data gaat omhoog, advies gaat omlaag naar mensen, nooit automatisch naar de besturing.")

# ======================= 10 · Architectuurkeuze =======================
OPT = ["Cloud-centraal", "Edge-lokaal per fabriek", "Hybride federatief"]
CRIT = [
    ("Fabriek draait door bij uitval verbinding", (0, 3, 3)),
    ("Snelle reactie AI-camera's aan de lijn", (0, 3, 3)),
    ("Eén model herbruikbaar over 120 lijnen", (3, 0, 3)),
    ("Eén OEE-definitie en groepsrapportage", (3, 1, 3)),
    ("Klein aanvalsoppervlak OT", (1, 2, 3)),
    ("Beheerlast en kosten", (2, 0, 2)),
    ("Leveranciersafhankelijkheid beperkt", (1, 1, 2)),
]
tot = [sum(c[1][i] for c in CRIT) for i in range(3)]
slide("D · Architectuurkeuze edge / cloud / hybride (eis R4)", "Alleen hybride en federatief levert continuïteit én schaal",
      f"""
<div style="display:grid;grid-template-columns:1fr 330px;gap:22px">
<table>
  <tr><th style="width:40%">Criterium</th>{''.join(f'<th class="c">{o}</th>' for o in OPT)}</tr>
  {''.join(f'<tr><td>{c}</td>' + ''.join(f'<td class="c"{" style=background:var(--tint)" if i == 2 else ""}>{dots(s)}</td>' for i, s in enumerate(sc)) + '</tr>' for c, sc in CRIT)}
  <tr><td><b style="color:var(--ink)">Totaal (max. {3 * len(CRIT)})</b></td>{''.join(f'<td class="c"{" style=background:var(--tint)" if i == 2 else ""}><b style="color:var(--navy);font-size:16px">{t}</b></td>' for i, t in enumerate(tot))}</tr>
</table>
<div style="display:flex;flex-direction:column;gap:12px">
  <div class="key"><b>Keuze: hybride federatief.</b> Centraal wat gedeeld kan worden (data, modellen, standaarden), lokaal wat moet blijven draaien (besturing, MES, edge).</div>
  <div class="soft" style="font-size:13.5px"><b style="color:var(--ink)">Cloud-centraal</b> faalt op continuïteit: een storing in de verbinding raakt dan de productie.</div>
  <div class="soft" style="font-size:13.5px"><b style="color:var(--ink)">Edge-lokaal</b> faalt op schaal: tien keer bouwen, tien OEE-definities, geen gedeelde modellen. Zo werkt de pilot nu.</div>
  <p class="small" style="margin:0">Scores 0–3 zijn een kwalitatieve afweging van de groep {tag('aan')}, geen meting.</p>
</div>
</div>
""", "Eis R4 vraagt een expliciete keuze. We hebben drie opties gewogen. Cloud-centraal is goedkoop en schaalbaar, maar een fabriek mag niet stilvallen door een internetstoring, en camera's aan de lijn hebben lokale rekenkracht nodig. Alleen lokaal is precies de pilot: werkt, maar schaalt niet. Hybride federatief combineert beide.")

# ======================= 11 · Standaard vs lokaal + datastromen =======================
FLOWS = [
    ("Voorspellend onderhoud", ["Sensor", "Edge", "IDMZ", "Model", "Advies", "Werkorder"]),
    ("Live OEE", ["PLC", "Edge", "MES", "IDMZ", "Platform", "Cockpit"]),
    ("AI-kwaliteit", ["Camera", "Edge-AI", "Afkeur", "MES", "Hertrainen"]),
]


def chain(steps):
    return '<div style="display:flex;flex-wrap:wrap;align-items:center;gap:5px;margin-top:5px">' + ' <span style="color:var(--muted)">→</span> '.join(
        f'<span style="background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:2px 7px;font-size:12.5px">{s}</span>' for s in steps) + '</div>'


slide("D · Doelarchitectuur · spelregels", "Strak waar het moet, vrij waar het kan",
      f"""
<div class="grid2">
  <div>
    <div class="grid2" style="gap:12px">
      <div class="card" style="border-top:3px solid var(--navy)"><h3>Groepsstandaard (verplicht)</h3><ul class="b" style="font-size:13.5px">
        <li>Eén data- en AI-platform en datamodel</li><li>IDMZ-patroon en conduits (IEC 62443)</li><li>Edge-referentiestack</li>
        <li>OPC UA en MQTT als protocollen</li><li>MES-groepssjabloon</li><li>Remote access via jump-host</li><li>MLOps en modelregister</li></ul></div>
      <div class="card" style="border-top:3px solid var(--ok)"><h3>Fabriek kiest (binnen de standaard)</h3><ul class="b" style="font-size:13.5px">
        <li>PLC- en SCADA-merk</li><li>Welke sensoren per lijn</li><li>Onderhoudsvensters voor uitrol</li><li>Lokale MES-configuratie</li>
        <li>Go/no-go bij risico voor veiligheid of continuïteit</li><li>Volgorde van lijnen binnen de golf</li></ul></div>
    </div>
    <div class="soft" style="margin-top:12px"><h3>Ontwerpprincipes</h3><ul class="b" style="font-size:13.5px">
      <li><b>Doordraaien:</b> de fabriek werkt door als platform of verbinding uitvalt; de edge buffert.</li>
      <li><b>AI adviseert, mensen beslissen:</b> geen automatische terugkoppeling naar besturing.</li>
      <li><b>Exit by design:</b> open protocollen en datamodel, zodat het platform vervangbaar blijft.</li></ul></div>
  </div>
  <div>
    <h3>Drie datastromen door de doelarchitectuur</h3>
    {''.join(f'<div class="soft" style="margin-bottom:10px"><b style="color:var(--ink)">{n}</b>{chain(s)}</div>' for n, s in FLOWS)}
    <div class="key" style="font-size:13.5px">Uitzonderingen op de standaard gaan langs de Architecture &amp; Security Board, met eigenaar, einddatum en compenserende maatregel. De indiener beslist niet mee. {tag('wd', 'governance-voorstel')}</div>
  </div>
</div>
""", "Federatief betekent niet dat alles vrij is. Links wat de groep vastlegt en wat de fabriek zelf kiest. Rechts drie datastromen: steeds gaat data via de edge en de IDMZ omhoog, en komt het resultaat terug als advies of werkorder. Alleen bij AI-kwaliteit gebeurt de beslissing lokaal, omdat de camera binnen een seconde moet reageren; ook daar keurt het systeem af en niet de besturing.")

# ======================= 12 · Architecture runway =======================
RW = [
    ("2027 · golf 1", "Pilotfabriek + 2 fabrieken", WAVES[0][1],
     ["IDMZ-standaard en eerste 3 IDMZ's (C5)", "Jump-host, OEM-tunnels dicht (C6)", "Groepsplatform en datamodel v1 (C7, C8)", "MLOps; pilotmodel herbouwd (C9)", "Edge-referentiestack (C2)"],
     ["Voorspellend onderhoud", "Live OEE"],
     "OEE gemeten met één definitie; juistheid AI-meldingen; nul OT-incidenten door het programma"),
    ("2028 · golf 2", "Standaardlijnen in alle fabrieken", WAVES[1][1],
     ["IDMZ in alle 10 fabrieken", "MES-groepssjabloon uitgerold (C10)", "Maximo-koppeling: advies → werkorder (C11)", "Vision-edge en submetering (C3, C4)"],
     ["AI-kwaliteitscontrole", "AI-energiesturing", "PdM + OEE op 102 lijnen"],
     "Golf 1 haalt waarde-, veiligheids- en continuïteitscriteria; Finance valideert baten"),
    ("2029 · golf 3", "Legacy-lijnen en laatste toepassingen", WAVES[2][1],
     ["Legacy isoleren in eigen zone", "Read-only gateway Profibus → OPC UA (C1)", "Vervangen bij einde levensduur, niet eerder"],
     ["Alle vier op 120 lijnen", "Baten op 100%"],
     "Plantmanager geeft go/no-go per legacy-lijn"),
]
slide("C · Architecture runway (SAFe)", "Eerst het fundament: de runway loopt steeds één golf voor op de toepassingen",
      f"""
<div class="grid3">
  {''.join(f'''<div class="card" style="border-top:3px solid var(--navy);padding:12px 14px">
    <div style="display:flex;justify-content:space-between;align-items:baseline"><span class="lvl">{t}</span><span style="font-weight:650;color:var(--navy);font-size:18px">€ {inv} mln</span></div>
    <div style="font-size:15px;font-weight:650;color:var(--ink);margin:2px 0 8px">{s}</div>
    <div class="small" style="font-weight:600;color:var(--navy-2)">RUNWAY (ENABLERS)</div>
    <ul class="b" style="font-size:13px;margin:3px 0 8px">{''.join(f"<li>{e}</li>" for e in en)}</ul>
    <div class="small" style="font-weight:600;color:var(--navy-2)">TOEPASSINGEN (FEATURES)</div>
    <div style="display:flex;flex-wrap:wrap;gap:5px;margin:4px 0 8px">{''.join(f'<span class="tag t-case" style="font-size:11.5px">{f}</span>' for f in fe)}</div>
    <div class="small" style="font-weight:600;color:var(--flag)">POORT NAAR VOLGENDE GOLF</div>
    <div style="font-size:12.5px;margin-top:2px">{g}</div></div>''' for t, s, inv, en, fe, g in RW)}
</div>
<div class="grid2" style="margin-top:14px;grid-template-columns:1.3fr 1fr">
  <div class="key" style="font-size:13.5px">In SAFe is de <b>architecture runway</b> het technische fundament dat klaar moet staan vóór de features erop gebouwd worden. Het platformteam in de ART "Digital Operations" levert de enablers minstens één PI eerder dan de productteams ze nodig hebben.</div>
  <div class="soft" style="font-size:13px">Investering per golf {WAVES[0][1]} / {WAVES[1][1]} / {WAVES[2][1]} mln en poorten volgen business case v5 {tag('bc')}. Geen poort leidt automatisch tot uitrol naar alle fabrieken.</div>
</div>
""", "De architecture runway is de brug tussen as-is en doel. In 2027 gaat het meeste geld naar het fundament: IDMZ, platform, datamodel en MLOps, plus de eerste twee toepassingen in drie fabrieken. Pas als golf 1 de criteria haalt, volgen de standaardlijnen. Legacy komt als laatste en wordt eerst geïsoleerd, dan alleen-lezen ontsloten, en pas vervangen bij einde levensduur.")

# ======================= 13 · Risico's en COBIT =======================
RISK = [
    ("Netwerksegmentatie", "Vlakke netwerken; malware van kantoor naar lijn", "IDMZ per fabriek, zones en conduits (C5)", "DSS05 Managed security services"),
    ("Remote access", "OEM-tunnels zonder toezicht", "Jump-host, MFA, sessie-opname, tijdelijk (C6)", "DSS05 · APO10 Managed vendors"),
    ("Machine- en sensorkoppeling", "Koppeling verstoort besturing", "Alleen-lezen via edge; test per zone (C1, C2)", "BAI03 Managed solutions build"),
    ("Patch- en changebeheer", "XP/7 en PLC's zonder patches", "Patchserver in IDMZ; changes in onderhoudsvensters", "BAI06 Managed IT changes"),
    ("Leveranciersafhankelijkheid", "Lock-in op één cloud of OEM", "Open protocollen, eigen datamodel, exitplan", "APO10 Managed vendors"),
    ("Data-integriteit", "Verkeerde data → verkeerd advies", "Datamodel, kwaliteitsregels, lineage (C8)", "APO14 Managed data"),
    ("Productiecontinuïteit", "Uitval platform raakt productie", "Lokale MES en edge-buffer; geen write-back", "DSS04 Managed continuity"),
    ("Architectuursamenhang", "Tien fabrieken, tien oplossingen", "Groepsstandaarden; Architecture & Security Board", "APO03 Managed enterprise architecture"),
]
slide("D · Risico's en beheersing (eis R7)", "Elk OT-risico uit de casus heeft een architectuurmaatregel en een COBIT-eigenaar",
      f"""
<table>
  <tr><th style="width:18%">Risico uit de casus {tag('case')}</th><th style="width:25%">Zonder maatregel</th><th style="width:31%">Maatregel in de doelarchitectuur</th><th>COBIT 2019-doelstelling</th></tr>
  {''.join(f'<tr><td><b style="color:var(--ink)">{a}</b></td><td>{b}</td><td style="color:var(--ink)">{c}</td><td>{d}</td></tr>' for a, b, c, d in RISK)}
</table>
<p class="small" style="margin-top:8px">COBIT-koppeling volgt context/frameworks.md (F1). Het volledige risicoregister staat in het groepsdocument risicoanalyse-it-ot-governance.md {tag('wd')}.</p>
""", "Eis R7 noemt zeven risico's; elk heeft een maatregel in de architectuur en een COBIT-doelstelling die het eigenaarschap regelt. De architectuur is daarmee niet alleen een technische tekening, maar ook de onderbouwing van besluit 4, de risicogrenzen.")

# ======================= 14 · Besluit en open punten =======================
slide("Besluit en vervolg", "Wat we vragen: één platform, lokale besturing, en de runway eerst",
      f"""
<div class="grid2" style="grid-template-columns:1.15fr 1fr">
  <div>
    <div class="key" style="font-size:16px;padding:16px 18px"><b>Besluit 1 · Architectuur.</b> Eén centraal data- en AI-platform voor de groep; besturing van machines (PLC/SCADA) blijft lokaal in elke fabriek. {tag('bc')}</div>
    <h3 style="margin-top:18px">Wat het bestuur daarmee vastlegt</h3>
    <ul class="b">
      <li>Hybride en federatief: centraal wat gedeeld kan worden, lokaal wat moet blijven draaien.</li>
      <li>Een IDMZ per fabriek als enige brug tussen IT en OT; OEM-tunnels gaan dicht.</li>
      <li>De runway (€ {WAVES[0][1]} mln in 2027) gaat vóór opschaling; legacy als laatste.</li>
      <li>AI adviseert, mensen beslissen: terugschrijven naar besturing vraagt een apart besluit.</li>
    </ul>
  </div>
  <div style="display:flex;flex-direction:column;gap:10px">
    <h3 style="margin:0">Open punten voor de groep</h3>
    {''.join(f'<div class="flagbox" style="font-size:13.5px"><span class="open">Open:</span> {t}</div>' for t in [
        "Platformkeuze: openhouden tot een eisen- en leveranciersreview, of een voorkeur noemen (open punt 11).",
        "MES-groepssjabloon: Wonderware (standaardlijnen) of Hydra (pilot).",
        "Aantal lijnen per type bevestigen (102 standaard, 18 legacy; werkdeck telt 72 + 48).",
        "Wie wordt eigenaar van OT-security: CISO centraal of een OT-securityrol per fabriek?",
        "Volwassenheidsscores (dia 8) toetsen met de plantmanagers."])}
  </div>
</div>
""", "We sluiten met het besluit dat we vragen en wat de groep nog moet beslissen. De open punten veranderen de architectuurkeuze niet, wel de details en de kosten per lijn.")


# ---------------- Bouwen ----------------
html = ("<!doctype html><html lang='nl'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'>"
        f"<title>Architectuur Digitale Fabriek</title><style>{CSS}</style></head><body>"
        + "".join(s for s, _ in SLIDES) + "</body></html>")
open(HTML, "w", encoding="utf-8").write(html)

os.makedirs(PNG_DIR, exist_ok=True)
JS = r"""
const {chromium}=require('playwright');
(async()=>{
  const [html,pdf,dir]=process.argv.slice(1);
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:2});
  await p.goto('file://'+html);
  await p.pdf({path:pdf,preferCSSPageSize:true,printBackground:true});
  await p.emulateMedia({media:'print'});
  const slides=await p.$$('section.slide');
  const over=[];
  for(let i=0;i<slides.length;i++){
    await slides[i].screenshot({path:`${dir}/slide-${String(i+1).padStart(2,'0')}.png`});
    const o=await slides[i].evaluate(el=>{const r=el.getBoundingClientRect();const f=el.querySelector('.foot');
      const fr=f?f.getBoundingClientRect().top:r.bottom;let bad=[];
      el.querySelectorAll('*').forEach(c=>{if(c.closest('.foot'))return;const cr=c.getBoundingClientRect();
        if(cr.height>0&&cr.bottom>fr+1&&!el.classList.contains('title-slide'))bad.push(c.tagName+'.'+c.className+':'+Math.round(cr.bottom-fr));
        if(cr.right>r.right+1)bad.push('W '+c.tagName+'.'+c.className);});
      return bad.slice(0,4);});
    if(o.length)over.push([i+1,o]);
  }
  console.log(JSON.stringify(over));
  await b.close();
})();"""
res = subprocess.run(["node", "-e", JS, HTML, PDF, PNG_DIR], check=True, capture_output=True, text=True)
print("overflow:", res.stdout.strip())

# PPTX: één afbeelding per dia plus sprekersnotities, zodat de groep dia's in Google Slides kan importeren.
prs = Presentation()
prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)
for i, (_, notes) in enumerate(SLIDES, 1):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.shapes.add_picture(os.path.join(PNG_DIR, f"slide-{i:02d}.png"), 0, 0, prs.slide_width, prs.slide_height)
    s.notes_slide.notes_text_frame.text = notes
prs.save(PPTX)
print(f"{len(SLIDES)} dia's · baten {BATEN:.1f} · gedeelde capabilities {SHARED} · keuze-scores {tot}")
print("saved", HTML, PDF, PPTX, sep="\n")
