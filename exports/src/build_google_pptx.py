# Builds exports/buderus-board-deck-google.pptx: the board deck (title slide, 10 slides, appendices A1–A5) as native PowerPoint content (text boxes, tables,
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
from common import (BESLUITEN, EXPOSURE, EXPOSURE_COLS, ROADMAP_CELLS, ROADMAP_YEARS, roadmap_funding, GANTT, GANTT_MILESTONES,  # noqa: E402
                    SAFE_LINE, ARCH_COMPARE, SOURCES_CHECK, RISKS, AI_ROWS, MODEL, EXPORTS)
SLD = {s_['n']: s_ for s_ in SL}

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


def base(n, *_ignored, title_size=23):
    """Eyebrow, action title and subtitle come from build_deck.py (one source for both decks)."""
    d = SLD[n]
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    tb(sl, L, 0.3, W, 0.3, [[(d["section"].upper(), True, BLUE)]], size=11, margin=0)
    tb(sl, L, 0.58, W, 0.85, [d["title"]], size=title_size, margin=0)
    tb(sl, L, 1.4, W, 0.3, [d["sub"]], size=12, color=GRAY, margin=0)
    bar(sl, L, 7.05, W, LAYER2, 0.01)
    tb(sl, L, 7.08, W - 1, 0.3, ["Buderus · Point of View CIO · Raad van Bestuur, 16 december 2026 · Casus 3, Groep 3"], size=10, color=HELP, margin=0)
    tb(sl, 13.333 - R_ - 1.5, 7.08, 1.5, 0.3, [f"{n} / 10" if isinstance(n, int) else f"Bijlage {n}"], size=10, color=HELP, margin=0, align=PP_ALIGN.RIGHT)
    sl.notes_slide.notes_text_frame.text = d["notes"]
    return sl


def decisions(sl, y, size=15.5, h=5.2):
    paras = []
    for i, b in enumerate(BESLUITEN, 1):
        paras.append([(f"{i}   ", True, BLUE), (b["titel"] + ". ", True, INK), (b["tekst"], False, INK)])
    box = tb(sl, L, y, W, h, paras, size=size, margin=0)
    for p in box.text_frame.paragraphs:
        p.space_after = Pt(9)


notes = {s["n"]: s["notes"] for s in SL}

# 0 title slide
T0 = NS["TITLE"]
sl = prs.slides.add_slide(prs.slide_layouts[6])
bg = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
bg.fill.solid(); bg.fill.fore_color.rgb = BLUE80; bg.line.fill.background(); bg.shadow.inherit = False
tb(sl, 0.75, 1.9, 11.5, 0.4, [[(T0["kicker"].upper(), True, RGBColor(0xA6, 0xC8, 0xFF))]], size=14, margin=0)
tb(sl, 0.75, 2.35, 11.5, 1.0, [[(T0["title"], False, WHITE)]], size=44, margin=0)
tb(sl, 0.75, 3.45, 10.5, 1.0, [[(T0["sub"], False, WHITE)]], size=18, margin=0)
for i, (a, b_) in enumerate(T0["meta"]):
    tb(sl, 0.75 + i * 3.9, 4.85, 3.8, 0.8, [[(a, False, RGBColor(0xD0, 0xE2, 0xFF))], [(b_, True, WHITE)]], size=14, margin=0)
tb(sl, 0.75, 6.9, 11, 0.3, [[("Fictieve casus voor onderwijsdoeleinden; Buderus, de personen en de bedrijfsgegevens in deze casus zijn fictief.", False, RGBColor(0xA6, 0xC8, 0xFF))]], size=10, margin=0)
sl.notes_slide.notes_text_frame.text = SLD[0]["notes"]

# 1
sl = base(1, "01 · Besluiten gevraagd", "Wij vragen vandaag vijf besluiten: één digitaal fundament voor de groep, lokale regie in elke fabriek", notes[1])
decisions(sl, 1.8, 15.5)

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
tb(sl, 6.6, 5.35, 6.18, 1.2, [f"Geen pilotcijfers in de casus. Ambitieus OEE-doel (70%; gemiddelde ≈ 67%): de vraag stijgt (casus), dus extra output is verkoopbaar. Stoppen na poort 1: € {m(ST['exposure'])} mln blootstelling; de securitybasis blijft."],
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
tb(sl, 8.4, 4.6, 4.38, 1.6, ["Na 2027 draagt geen fabriek nog hoog/hoog. De impact daalt naar middel zodra zones per lijn, getest herstel en de XP-migratie staan (eind 2029)."], size=14, margin=0)

# 7
sl = base(7, "05 · Future state architecture & IT org design", "Besturing blijft lokaal, intelligentie centraal, met een harde grens ertussen", notes[7])
rows = [["Niveau", "Vandaag (as-is)", "Doel 2029"]] + [list(r) for r in ARCH_COMPARE]
fills = {(4, 1): RGBColor(0xFF, 0xF1, 0xF1), (4, 2): BLUE10}  # rows are 1-based after the header; IDMZ is row 3
fills = {(3, 1): RGBColor(0xFF, 0xF1, 0xF1), (3, 2): BLUE10}
gt = table(sl, L, 1.85, W, rows, [1.6, 5.1, 5.1], size=13.5, row_h=0.72, fills=fills)
for j, col in ((1, GRAY), (2, BLUE80)):
    c = gt.cell(0, j); c.fill.solid(); c.fill.fore_color.rgb = col
    for r in c.text_frame.paragraphs[0].runs:
        r.font.color.rgb = WHITE
bar(sl, L, 6.25, 0.05, BLUE, 0.6)
tb(sl, L + 0.05, 6.25, W - 0.05, 0.6, [[("Hybride en federatief. ", True, INK), ("Cloud-centraal faalt op continuïteit, lokaal per fabriek faalt op schaal. Alles van IT naar OT is ondertekend en offline getest; de edge haalt op, terugdraaien kan altijd.", False, INK)]],
   size=13, fill=BLUE10, margin=0.1, anchor=MSO_ANCHOR.MIDDLE)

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
rows = [["Werkstroom"] + [f"{y} · {t}" for y, t in ROADMAP_YEARS]]
for n_, t, cells in ROADMAP_CELLS:
    rows.append([f"{n_} {t}"] + [f"{a}\n{b}" for a, b in cells])
rows.append(["Uitrol en financiering"] + [f"{a}\n{b}" for a, b in roadmap_funding()])
gt = table(sl, L, 1.75, W, rows, [1.5, 3.47, 3.47, 3.47], size=8.5, row_h=0.36)
for j, col in enumerate([BLUE80, BLUE80, BLUE70, INK]):
    c = gt.cell(0, j); c.fill.solid(); c.fill.fore_color.rgb = col
    for r in c.text_frame.paragraphs[0].runs:
        r.font.color.rgb = WHITE
for j in range(1, 4):
    c = gt.cell(6, j); c.fill.solid(); c.fill.fore_color.rgb = BLUE10
# Gantt: label column + 12 quarters
gy, lw = 5.0, 1.5
qw = (W - lw) / 12
tb(sl, L, gy - 0.3, 4, 0.28, [[("Uitrolplanning", True, INK)]], size=11, margin=0)
tb(sl, L + 4, gy - 0.3, W - 4, 0.28, [GANTT_MILESTONES], size=9.5, color=GRAY, margin=0, align=PP_ALIGN.RIGHT)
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
        tb(sl, L + lw + st * qw + 0.02, y + 0.02, sp * qw - 0.04, 0.21, [[(txt, True, c_)]], size=8.5, fill=f_, margin=0.01, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
tb(sl, L, 6.62, W, 0.3, [[(SAFE_LINE[0], False, WHITE)]], size=9.5, fill=INK, margin=0.06, anchor=MSO_ANCHOR.MIDDLE)
tb(sl, L + W / 2, 6.62, W / 2, 0.3, [[(SAFE_LINE[1], False, WHITE)]], size=9.5, margin=0.06, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)

# 10
sl = base(10, "06 · Program structure & roadmap", "Onze vraag: neem vandaag de vijf besluiten, dan start de securitybasis in januari", notes[10])
strip = [("Verandering: ", "operators ontwerpen mee; adoptie is poortcriterium"), ("Januari: ", "Steering Group met Sales, risicobereidheid, nulmetingen"),
         ("Februari: ", "platformkeuze; centrale jump-host staat, per OEM getest, dan tunnel dicht"), ("Maart: ", "PI-planning, XP-isolatieplan, go/no-go batch 1")]
sw = (W - 0.45) / 4
for i, (h, t) in enumerate(strip):
    tb(sl, L + i * (sw + 0.15), 1.7, sw, 0.85, [[(h, True, INK), (t, False, INK)]], size=12.5, fill=LAYER, margin=0.08)
decisions(sl, 2.75, 13.5, 4.2)

# Appendices A1–A5 (round 3)
sl = base("A1")
rows = [["#", "Bron", "Gebruikt voor", "Controle 10 dec 2026"]] + [[str(i), a.replace("<i>", "").replace("</i>", "").replace("&amp;", "&"), b, c + (": " + d if d else "")]
                                                               for i, (a, b, _, c, d) in enumerate(SOURCES_CHECK, 1)]
table(sl, L, 1.8, W, rows, [0.35, 3.6, 3.2, 4.6], size=10, row_h=0.34)

sl = base("A2")
bas = MODEL["basis"]
table(sl, L, 1.8, W, [["Aanname", "Label", "Onderbouwing"]] + [list(r) for r in bas], [2.8, 0.9, 8.1], size=9, row_h=0.33)
tb(sl, L, 6.65, W, 0.32, [f"Gevoeligste aanname: het verkoopbare deel. 60% geeft {m(B['payback'])} jaar terugverdientijd, 25% {jr(S['verkoopbaar_25']['payback'])}, 0% {jr(S['verkoopbaar_0']['payback'])}."], size=11, fill=FLAGBG, margin=0.06)

sl = base("A3")
g1, g2 = MODEL["gates"]
rows = [["", f"{g1['gate']} · {g1['when']} · {g1['releases']} € {m(g1['amount'])} mln", f"{g2['gate']} · {g2['when']} · {g2['releases']} € {m(g2['amount'])} mln"]]
rows += [[k.capitalize(), "\n".join("• " + x for x in g1[k]), "\n".join("• " + x for x in g2[k])] for k in ("waarde", "risico", "gereedheid")]
table(sl, L, 1.8, W, rows, [1.3, 5.25, 5.25], size=10.5, row_h=0.4)

sl = base("A4")
table(sl, L, 1.8, W, [["#", "Risico", "Kans", "Impact", "Maatregel", "COBIT 2019"]] + [list(r) for r in RISKS], [0.35, 2.4, 0.75, 0.75, 3.6, 3.9], size=9.5, row_h=0.42)

sl = base("A5")
table(sl, L, 1.8, W, [["AI-actie", "Categorie nu", "Wie beslist en handelt", "Naar categorie B?"]] + [list(r) for r in AI_ROWS], [2.6, 1.6, 3.8, 3.8], size=10.5, row_h=0.5)
tb(sl, L, 5.9, W, 0.9, [[("Route naar B. ", True, INK), ("De AI schrijft nooit zelf in de PLC: OT bouwt een vaste PLC-functie met harde grenzen; de AI geeft alleen een vrijgavesignaal via één bewaakte schrijfverbinding. Alleen omkeerbaar, nooit aan safety-systemen, na minstens drie maanden bewijs in A. Safety, OT-change en CISO keuren bindend goed; daarna beslist de plantmanager per lijn bij G2.", False, INK)]], size=11.5, margin=0)

out = os.path.join(EXPORTS, "buderus-board-deck-google.pptx")
prs.save(out)
print("ok", out, "slides:", len(prs.slides))
