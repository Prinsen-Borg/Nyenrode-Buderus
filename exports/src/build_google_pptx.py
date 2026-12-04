# Builds exports/buderus-board-deck-google.pptx: the 10-slide board deck as native PowerPoint content (text boxes, tables,
# shapes; no text in images) with the same speaker notes, for upload to Google Drive with conversion to Google Slides.
# Content and notes come from build_deck.py (same model, same decisions). Run: python3 exports/src/build_google_pptx.py
import os
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

SRC = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SRC)
# Take the slide notes and shared values from build_deck.py without rendering it.
code = open(os.path.join(SRC, "build_deck.py"), encoding="utf-8").read()
code = code[:code.index('html = f"""<!doctype html>')]
NS = {"__file__": os.path.join(SRC, "build_deck.py"), "__name__": "deck_src"}
exec(compile(code, "build_deck.py", "exec"), NS)
SL, D, B, S, m = NS["SL"], NS["D"], NS["B"], NS["S"], NS["m"]
from common import BESLUITEN, EXPOSURE, EXPOSURE_COLS, ROADMAP_CELLS, EXPORTS  # noqa: E402

FONT = "IBM Plex Sans"
INK = RGBColor(0x16, 0x16, 0x16)
GRAY = RGBColor(0x52, 0x52, 0x52)
HELP = RGBColor(0x6F, 0x6F, 0x6F)
BLUE = RGBColor(0x0F, 0x62, 0xFE)
BLUE80 = RGBColor(0x00, 0x2D, 0x9C)
BLUE70 = RGBColor(0x00, 0x43, 0xCE)
LAYER = RGBColor(0xF4, 0xF4, 0xF4)
LAYER2 = RGBColor(0xE8, 0xE8, 0xE8)
BLUE10 = RGBColor(0xED, 0xF5, 0xFF)
FLAGBG = RGBColor(0xFC, 0xF4, 0xD6)
FLAG = RGBColor(0x8E, 0x6A, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RISK = {"hoog": RGBColor(0xFF, 0xF1, 0xF1), "middel": RGBColor(0xFC, 0xF4, 0xD6), "laag": RGBColor(0xDE, 0xFB, 0xE6)}

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
L, R_, W = 0.55, 0.55, 13.333 - 1.1
VZ, IY, ST = S["voorzichtig"], D["invest_year"], D["stop_gate1"]
OEE_T, OEE_B = round(D["oee"]["target"] * 100), round(D["oee"]["base"] * 100)
jr = lambda x: "> 8 jr" if x is None else f"{m(x)} jr"


def tb(sl, x, y, w, h, paras, size=16, color=INK, fill=None, line=None, anchor=MSO_ANCHOR.TOP, margin=0.08, align=None):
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
        p.space_after = Pt(4)
    return shp


def bar(sl, x, y, w, color=BLUE, h=0.04):
    s = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = color; s.line.fill.background(); s.shadow.inherit = False


def table(sl, x, y, w, rows, widths, size=13, row_h=0.36, header=True, bold_rows=(), fills=None, num_cols=()):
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
            c.margin_top = c.margin_bottom = Inches(0.03)
            c.fill.solid()
            c.fill.fore_color.rgb = LAYER2 if (header and i == 0) else (fills.get((i, j), WHITE) if fills else WHITE)
            if i in bold_rows and not (header and i == 0):
                c.fill.fore_color.rgb = BLUE10
            tf = c.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]
            if j in num_cols:
                p.alignment = PP_ALIGN.RIGHT
            r = p.add_run(); r.text = str(rows[i][j])
            r.font.name, r.font.size, r.font.color.rgb = FONT, Pt(size), INK
            r.font.bold = (header and i == 0) or i in bold_rows
    return gt


def base(n, section, title, notes, title_size=28):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    tb(sl, L, 0.35, W, 0.35, [[(section.upper(), True, BLUE)]], size=12, margin=0)
    tb(sl, L, 0.7, W, 1.0, [title], size=title_size, margin=0)
    bar(sl, L, 7.05, W, LAYER2, 0.01)
    tb(sl, L, 7.08, W - 1, 0.3, ["Buderus · Point of View CIO · Raad van Bestuur, 16 december 2026 · fictieve casus, Groep 3"], size=10, color=HELP, margin=0)
    tb(sl, 13.333 - R_ - 1, 7.08, 1, 0.3, [f"{n} / 10"], size=10, color=HELP, margin=0, align=PP_ALIGN.RIGHT)
    sl.notes_slide.notes_text_frame.text = notes
    return sl


def decisions(sl, y, size=15.5, h=5.2):
    paras = []
    for i, b in enumerate(BESLUITEN, 1):
        paras.append([(f"{i}   ", True, BLUE), (b["titel"] + ". ", True, INK), (b["tekst"], False, INK)])
    box = tb(sl, L, y, W, h, paras, size=size, margin=0)
    for p in box.text_frame.paragraphs:
        p.space_after = Pt(9)


notes = {s["n"]: s["notes"] for s in SL}

# 1
sl = base(1, "01 · Besluiten gevraagd", "Wij vragen vandaag vijf besluiten: één digitaal fundament voor de groep, lokale regie in elke fabriek", notes[1])
decisions(sl, 1.75, 16)

# 2
sl = base(2, "02 · Management summary", "De pilot werkt, maar schaalt niet vanzelf: de bottleneck is de IT/OT-grens, niet het AI-model", notes[2])
cards = [("Situatie [casus]", "De vraag groeit door de energietransitie. Een pilot in één fabriek toont dat sensordata voorspellend onderhoud en betere kwaliteit mogelijk maakt."),
         ("Complicatie", "OT is bedrijfskritisch en per fabriek anders; er is een achterstand in data- en OT/IT-vaardigheden [casus]. Vlakke netwerken, OEM-tunnels en 18 XP-lijnen [groep]."),
         ("Antwoord", "Eerst een securitybasis in alle tien fabrieken (2027), dan opschalen per batch, alleen na bewijs. Fabrieken houden hun OT-grenzen.")]
cw = (W - 0.5) / 3
for i, (h, t) in enumerate(cards):
    x = L + i * (cw + 0.25)
    bar(sl, x, 1.8, cw)
    tb(sl, x, 1.84, cw, 2.2, [[(h, True, INK)], t], size=16, fill=LAYER, margin=0.15)
bar(sl, L, 4.3, 0.05, BLUE, 1.25)
tb(sl, L + 0.05, 4.3, W - 0.05, 1.25, [[("Kernspanning opgelost met één knip: ", True, INK), ("centraal wat gedeeld kan worden (platform, datamodel, OT-DMZ-patroon, securitystandaarden), lokaal wat moet blijven draaien (besturing, MES, edge, go/no-go van de plantmanager).", False, INK)]],
   size=17, fill=BLUE10, margin=0.15, anchor=MSO_ANCHOR.MIDDLE)
tb(sl, L, 5.75, W, 0.9, [f"Resultaat: 120 gekoppelde lijnen eind 2029; OEE van {OEE_B}% naar {OEE_T}% [aanname]; € {m(D['full_runrate'])} mln baten per jaar vanaf 2030; terugverdiend in {m(B['payback'])} jaar."], size=17, margin=0)

# 3
sl = base(3, "03 · Business case & kansen", f"€ {m(D['invest_total'])} mln in drie tranches, eerst een jaar securitybasis, terugverdiend in {m(B['payback'])} jaar", notes[3])
kp = [(f"€ {m(D['invest_total'])} mln", f"investering, 3 tranches: € {m(IY[0])} / {m(IY[1])} / {m(IY[2])} mln"), (f"€ {m(D['full_runrate'])} mln", "baten per jaar vanaf 2030 (aannames)"),
      (f"{m(B['payback'])} jaar", "terugverdientijd"), (f"€ {m(B['npv5'])} mln", "NCW 2027–2031 bij 8%")]
kw = (W - 0.6) / 4
for i, (v, l_) in enumerate(kp):
    x = L + i * (kw + 0.2)
    bar(sl, x, 1.75, kw)
    tb(sl, x, 1.79, kw, 1.05, [[(v, False, INK)], [(l_, False, GRAY)]], size=13, fill=LAYER, margin=0.12)
    sl.shapes[-1].text_frame.paragraphs[0].runs[0].font.size = Pt(28)
# native bar chart from shapes
tb(sl, L, 3.0, 5.6, 0.3, [[("Netto kasstroom per jaar, € mln", True, INK)]], size=13, margin=0)
net, cum, yrs = B["net"], B["cum"], D["years"]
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
    tb(sl, x - 0.2, bot - 0.32, bw * 0.6 + 0.4, 0.5, [str(yrs[i]), [(f"cum. {m(cum[i])}", False, GRAY)]], size=11, margin=0, align=PP_ALIGN.CENTER)
bar(sl, x0, y0, cwid, RGBColor(0x8D, 0x8D, 0x8D), 0.01)
sens = [("Basis", "basis"), ("Voorzichtig (OEE +3, 50%)", "voorzichtig"), ("25% i.p.v. 60% verkoopbaar", "verkoopbaar_25"),
        ("0% verkoopbaar", "verkoopbaar_0"), ("Uitrol 1 jaar later", "vertraging_1jr")]
rows = [["Gevoeligheid", "Terugv.", "NCW 5 jr"]] + [[a, jr(S[k]["payback"]), m(S[k]["npv5"])] for a, k in sens]
table(sl, 6.6, 3.0, 6.18, rows, [3.6, 1.2, 1.2], size=13, row_h=0.36, bold_rows=(1,), num_cols=(1, 2))
tb(sl, 6.6, 5.35, 6.18, 1.2, [f"Geen pilotcijfers in de casus. Ambitieus OEE-doel (70%, benchmark 60–67%): de vraag stijgt (casus), dus extra output is verkoopbaar. Stoppen na poort 1: € {m(ST['exposure'])} mln blootstelling; de securitybasis blijft."],
   size=13, fill=FLAGBG, margin=0.12)

# 4
uc = D["usecase_runrate"]
sl = base(4, "03 · Business case & kansen", "Vier toepassingen op één platform; de waarde ontstaat bij onderhoud en productie, niet in IT", notes[4])
rows = [["Toepassing", "Live", "€ mln/jaar"], ["Voorspellend onderhoud", "Q3 2027", m(uc["Voorspellend onderhoud"])], ["Live OEE per lijn", "Q3 2027", m(uc["Live OEE"])],
        ["AI-kwaliteitscontrole", "2028", m(uc["AI-kwaliteitscontrole"])], ["AI-energieoptimalisatie", "2029", m(uc["AI-energieoptimalisatie"])],
        ["Totaal bij volledige uitrol", "", m(D["full_runrate"])]]
table(sl, L, 1.8, 6.4, rows, [3.4, 1.4, 1.6], size=15, row_h=0.44, bold_rows=(5,), num_cols=(2,))
tb(sl, L, 4.7, 6.4, 1.6, [[("Eén OEE-definitie: ", True, INK), ("beschikbaarheid × prestatie × kwaliteit over de geplande tijd. ", False, INK),
                          ("AI Canvas: ", True, INK), ("de AI voorspelt, de planner bevestigt, Maximo maakt de werkorder.", False, INK)]], size=15, margin=0)
tb(sl, 7.4, 1.8, 5.38, 4.5, [[("Gartner-trends 2026: onze top 3", True, INK)],
                             [("Physical AI: ", True, INK), ("conditiebewaking nu; automatisch handelen alleen volgens de AI-tabel", False, INK)],
                             [("AI Security Platforms: ", True, INK), ("modellen op 120 lijnen beveiligen; vult OT-segmentatie aan", False, INK)],
                             [("Domain-Specific Language Models: ", True, INK), ("onderhoudskennis voor monteurs, nooit voor besturing", False, INK)],
                             [("Selectie uit tien trends (Gartner, 2025); motivering per trend in bijlage C van de PoV.", False, HELP)]], size=15, margin=0)

# 5
sl = base(5, "04 · IT governance, risk & compliance", "De Steering Group adviseert, de Raad geeft vrij, de fabriek houdt een veto", notes[5])
crit = [("Waarde", "Finance valideert OEE (groepsdefinitie), juistheid van meldingen en werkorders; Sales bevestigt het verkoopbare volume"),
        ("Risico", "CISO en OT: geen OT-incident door het programma; securitybasis af; herstel getest; uitzonderingen met einddatum"),
        ("Gereedheid", "Plantmanager: OT-nulmeting, IDMZ, champion, opleiding, onderhoudsvensters")]
for i, (h, t) in enumerate(crit):
    tb(sl, L, 1.7 + i * 1.0, 4.3, 0.95, [[(h, True, INK)], t], size=11.5, fill=LAYER, margin=0.07)
tb(sl, 4.95, 2.6, 0.4, 0.4, ["→"], size=20, color=HELP, margin=0)
tb(sl, 5.35, 1.75, 3.6, 0.88, [[("Steering Group adviseert", True, INK)], "Operations, Sales, Finance, IT, OT, Security, fabrieken; maandelijks"], size=12, fill=LAYER, margin=0.08)
tb(sl, 5.35, 2.7, 3.6, 0.7, [[("Raad van Bestuur besluit", True, INK)], "over de volgende tranche"], size=12, fill=BLUE10, margin=0.08)
for i, o in enumerate(["Doorgaan", "Aanpassen", "Opschalen", "Stoppen"]):
    tb(sl, 5.35 + (i % 2) * 1.82, 3.5 + (i // 2) * 0.4, 1.76, 0.34, [o], size=11, line=LAYER2, fill=WHITE, margin=0.03, align=PP_ALIGN.CENTER)
tb(sl, 9.1, 2.6, 0.4, 0.4, ["+"], size=20, color=HELP, margin=0)
tb(sl, 9.45, 1.75, 3.33, 1.0, [[("Plantmanager: go/no-go", True, INK)], "per fabriek en per lijn; geen centraal besluit heft een lokale stop op"], size=12, fill=FLAGBG, margin=0.08)
tb(sl, 9.45, 2.85, 3.33, 0.85, [[("CISO: blokkade", True, INK)], "als het restrisico boven de risicobereidheid ligt"], size=12, fill=FLAGBG, margin=0.08)
tb(sl, L, 4.75, 5.2, 2.2, [[("Mandaten. ", True, INK), ("De Raad stelt de risicobereidheid vast en aanvaardt nu de NIS2-plichten. Sales is eigenaar van het extra volume, de business owner van de kostenbaten; Finance valideert. De A&SB beslist over uitzonderingen, na akkoord van de CISO.", False, INK)]], size=14, margin=0)
rows = [["Escalatie", "Route"], ["Risico in fabriek", "plantmanager pauzeert, OT onderzoekt"], ["Security > bereidheid", "CISO blokkeert → SG → Raad"],
        ["Baten of budget", "SG; buiten tranche → Raad"], ["OT-incident", "fabriek isoleert; CISO leidt; NIS2-melding 24 u / 72 u"]]
table(sl, 6.0, 4.75, 6.78, rows, [2.3, 4.5], size=13, row_h=0.4)

# 6
sl = base(6, "04 · IT governance, risk & compliance", "Eerst de basis, dan koppelen: na 2027 draagt geen fabriek nog het hoogste cyberrisico", notes[6])
rk = [("Segmentatie", "Monitoring en OT-DMZ in alle 10 fabrieken (2027); zones per lijn", "Managed Security (APO13)"),
      ("Remote access", "Centrale jump-host, firewall per fabriek; OEM getest, dan tunnel dicht", "Managed Vendors (APO10)"),
      ("Patch, change, XP", "XP-lijnen in 2027 in een eigen cel; migratie 2029", "Managed IT Changes (BAI06)"),
      ("Van IT naar OT", "Ondertekend, offline getest, de edge haalt op, altijd terug te draaien", "Managed IT Change Acceptance and Transitioning (BAI07)"),
      ("Incident en herstel", "Offline back-ups, hersteltest, tabletop met de Raad (Q3 2027)", "Managed Service Requests and Incidents (DSS02), Managed Continuity (DSS04)"),
      ("NIS2", "Geldt nu: registratie uit voorzorg; melden 24 u / 72 u", "Managed Compliance With External Requirements (MEA03)")]
table(sl, L, 1.75, 7.6, [["Risico", "Maatregel", "COBIT 2019"]] + [list(r) for r in rk], [1.5, 3.2, 2.9], size=11.5, row_h=0.6)
ec = [0, 2, 4]
rows = [["Fabrieken"] + [EXPOSURE_COLS[i] for i in ec]] + [[n] + [vs[i] for i in ec] for n, vs in EXPOSURE]
fills = {(r + 1, j + 1): RISK[EXPOSURE[r][1][ec[j]].split(" /")[0]] for r in range(3) for j in range(3)}
tb(sl, 8.4, 1.75, 4.38, 0.6, [[("Kans / impact cyberaanval via de IT/OT-grens", True, INK)]], size=13, margin=0)
table(sl, 8.4, 2.35, 4.38, rows, [1.5, 1, 1, 1], size=11.5, row_h=0.5, fills=fills)
tb(sl, 8.4, 4.6, 4.38, 1.6, ["Na 2027 draagt geen fabriek nog hoog/hoog. De impact blijft hoog: daarom horen incidentrespons en herstel bij de basis."], size=14, margin=0)

# 7
sl = base(7, "05 · Future state architecture & IT org design", "Besturing blijft lokaal, intelligentie centraal, met een harde grens ertussen", notes[7])
arch = [("Level 5 · Extern", "OEM's en servicepartners · clouddiensten. Alleen via de centrale jump-host, tijdelijk en gelogd; tunnels dicht na test met die leverancier.", "CISO"),
        ("Level 4 · Groep", "Groepsplatform data en AI (cloud): MQTT · lakehouse · ISA-95-datamodel met één OEE-definitie · MLOps met ondertekende modellen · OEE-cockpit · Maximo-koppeling (2027) · SOC · centrale jump-host", "Group IT"),
        ("Level 3.5 · IDMZ", "Industriële DMZ per fabriek, de enige brug tussen IT en OT: firewallpaar (al in Q1–Q2 als toegangsfirewall), broker, staging (de edge haalt op, de cloud duwt niets). In 2027 in alle tien fabrieken.", "Groepsstandaard; CISO keurt conduits"),
        ("Level 3 · Fabriek", "Lokale MES · edge · historian. Draait door bij uitval; passieve OT-monitoring naar de SOC; offline back-ups; testopstelling per lijnklasse.", "Fabriek"),
        ("Level 0–2 · Lijn", "PLC, SCADA en safety (SIS) blijven lokaal en autonoom. 18 XP-lijnen in 2027 in een eigen cel geïsoleerd. Categorie B: vaste PLC-functie, één schrijfverbinding, fail-safe.", "Fabriek / OT, go/no-go")]
table(sl, L, 1.75, 7.2, [["Niveau", "Laag", "Eigenaar"]] + [list(a) for a in arch], [1.35, 4.5, 1.35], size=10.5, row_h=0.8)
tb(sl, 7.95, 1.75, 4.83, 0.75, [[("Hybride en federatief. ", True, INK), ("Cloud-centraal faalt op continuïteit; lokaal per fabriek faalt op schaal.", False, INK)]], size=13, fill=BLUE10, margin=0.1)
tb(sl, 7.95, 2.6, 4.83, 0.35, [[("Hoe ver AI gaat", True, INK)]], size=13, margin=0)
ai = [["AI-actie", "Nu", "Naar B?"], ["Voorspellend onderhoud", "A · adviseert", "Nee"], ["Live OEE", "A · informeert", "Nee"],
      ["AI-kwaliteit: afkeuren", "A · adviseert", "Ja, vanaf 2029, per lijn bij G2"], ["AI-energie: schakelen", "A · adviseert", "Alleen klimaat, licht, stand-by"],
      ["Onderhoudsassistent", "A · informeert", "Nee, nooit besturing"]]
table(sl, 7.95, 2.95, 4.83, ai, [1.8, 1.3, 1.73], size=11.5, row_h=0.45)
tb(sl, 7.95, 5.85, 4.83, 1.0, ["A: AI adviseert, mens beslist. B: vaste PLC-functie met harde grenzen; AI geeft alleen een vrijgavesignaal via één schrijfverbinding; bij uitval draait de PLC lokaal. Safety, OT-change en CISO keuren bindend goed, dan de plantmanager per lijn."], size=11.5, color=GRAY, margin=0)

# 8
sl = base(8, "05 · Future state architecture & IT org design", "Een centraal team plus een champion in elke fabriek; wat de machines raakt, bouwen we zelf", notes[8])
cards = [("Zelf bouwen", "OT/IT-integratie, OT-security, data-engineering en productownership vanuit Operations."),
         ("Kopen", "Platform, cloud en edge, sensoren en camera's, standaardtraining."),
         ("Lenen", "AI-specialisten en een implementatiepartner, met verplichte kennisoverdracht.")]
for i, (h, t) in enumerate(cards):
    x = L + i * (cw + 0.25)
    bar(sl, x, 1.8, cw)
    tb(sl, x, 1.84, cw, 1.7, [[(h, True, INK)], t], size=17, fill=LAYER, margin=0.15)
tb(sl, L, 3.9, W / 2 - 0.2, 2.8, [[("Centraal: ", True, INK), ("één release train \"Digital Operations\" met productteams per toepassing en platformteams; een centraal data- en AI-team.", False, INK)],
                                 [("Per fabriek: ", True, INK), ("een digital champion en een vaste OT-engineer; de plantmanager is eigenaar van adoptie.", False, INK)]], size=17, margin=0)
tb(sl, L + W / 2 + 0.2, 3.9, W / 2 - 0.2, 2.8, [[("Leerpad: ", True, INK), ("2027 meten, OT-engineers trainen op de securitybasis, meeontwerpen, NIS2-training Raad; 2028 training per batch; 2029 borgen in HR.", False, INK)],
                                               [("Talent: ", True, INK), ("loopbaanpad monteur → OT/IT-integrator, rotatie fabriek ↔ Group IT.", False, INK)]], size=17, margin=0)

# 9
sl = base(9, "06 · Program structure & roadmap", "Eerst een fundamentjaar, dan twee batches achter poorten", notes[9])
rows = [["", "2027 · Fundament & bewijzen", "2028 · Opschalen & standaardiseren", "2029 · Optimaliseren & uitbreiden"]]
for n, t, cells in ROADMAP_CELLS:
    rows.append([f"{n} {t}"] + [f"{a}\n{b}" for a, b in cells])
rows.append(["Uitrol", f"Securitybasis 10 fabrieken + batch 1 (Q3): pilot + 2 fabrieken, 30 lijnen · tranche € {m(IY[0])} mln · besluit Raad 16 dec 2026",
             f"Volgende batches · 7 fabrieken, 72 lijnen, Q2–Q4 · € {m(IY[1])} mln · ◆ Poort 1 dec 2027",
             f"Legacy-batch · 18 lijnen, geïsoleerd sinds 2027, nu migreren · € {m(IY[2])} mln · ◆ Poort 2 dec 2028"])
gt = table(sl, L, 1.35, W, rows, [1.7, 3.4, 3.4, 3.4], size=11, row_h=0.6)
for j, col in enumerate([BLUE80, BLUE80, BLUE70, INK]):
    if j:
        c = gt.cell(0, j); c.fill.solid(); c.fill.fore_color.rgb = col
        for r in c.text_frame.paragraphs[0].runs:
            r.font.color.rgb = WHITE
for j in range(1, 4):
    c = gt.cell(6, j); c.fill.solid(); c.fill.fore_color.rgb = BLUE10
tb(sl, L, 6.45, W, 0.45, [[("SAFe-LEVERCYCLUS  ", True, WHITE), ("Prioriteren → PI-plan → Bouwen → Valideren → Meten → Leren → Aanpassen · Poortuitkomst: doorgaan • aanpassen • opschalen • stoppen", False, WHITE)]],
   size=12, fill=INK, margin=0.08, anchor=MSO_ANCHOR.MIDDLE)

# 10
sl = base(10, "06 · Program structure & roadmap", "Onze vraag: neem vandaag de vijf besluiten, dan start de securitybasis in januari", notes[10])
strip = [("Verandering: ", "operators ontwerpen mee; adoptie is poortcriterium"), ("Januari: ", "Steering Group met Sales, risicobereidheid, nulmetingen"),
         ("Februari: ", "platformkeuze; centrale jump-host staat, per OEM getest, dan tunnel dicht"), ("Maart: ", "PI-planning, XP-isolatieplan, go/no-go batch 1")]
sw = (W - 0.45) / 4
for i, (h, t) in enumerate(strip):
    tb(sl, L + i * (sw + 0.15), 1.7, sw, 0.85, [[(h, True, INK), (t, False, INK)]], size=12.5, fill=LAYER, margin=0.08)
decisions(sl, 2.75, 13.5, 4.2)

out = os.path.join(EXPORTS, "buderus-board-deck-google.pptx")
prs.save(out)
print("ok", out, "slides:", len(prs.slides))
