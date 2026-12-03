"""Build v3 of the board deck from v2 with the governance changes.

Changes are described in wijzigingen-v3-governance.md. Only slides 2, 5, 6
and 9 change; everything else is copied from v2 unchanged.

Usage: python3 build-v3.py   (needs python-pptx)
"""
import copy
from pathlib import Path

from pptx import Presentation

HERE = Path(__file__).parent
SRC = HERE / "v2-board-presentation.pptx"
DST = HERE / "v3-board-presentation.pptx"


def set_para(para, text):
    """Replace the text of a paragraph, keeping the formatting of its first run."""
    runs = para.runs
    runs[0].text = text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)


def set_paras(shape, *texts):
    for para, text in zip(shape.text_frame.paragraphs, texts):
        if text is not None:
            set_para(para, text)


def shape_named(slide, name):
    return next(s for s in slide.shapes if s.name == name)


def shape_starting(slide, text):
    return next(s for s in slide.shapes if s.has_text_frame and s.text_frame.text.startswith(text))


def set_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def next_shape_id(slide):
    return max(s.shape_id for s in slide.shapes) + 1


prs = Presentation(SRC)
s2, s5, s6, s9 = (prs.slides[i] for i in (1, 4, 5, 8))

# Slide 2 · decisions 2 and 4
set_paras(shape_starting(s2, "Install a Digital Operations"),
          "Install a Digital Operations Steering Group that advises; the Board releases funding per phase. "
          "Plant managers keep a go/no-go that no central decision overrides.")
set_paras(shape_starting(s2, "Confirm that safety"),
          "Confirm that safety and continuity lead: AI advises, people decide. "
          "Writing back to machine control needs separate safety, change and security approval.")
set_notes(s2, s2.notes_slide.notes_text_frame.text
          + " The recurring funding gates carry out decision 3. They are not extra board decisions on top of the five.")

# Slide 5 · title, roles table, escalation
set_paras(shape_starting(s5, "A Steering Group decides"),
          "The Steering Group advises, the Board funds; plants keep a veto on safety")

table = next(s for s in s5.shapes if s.has_table).table
tbl = table._tbl
rows = list(tbl.tr_lst)
new_tr = copy.deepcopy(rows[2])
rows[2].addnext(new_tr)

ROLES = [
    ("Role", "Mandate"),
    ("Board", "Sets goals, risk appetite and investment frame; releases funding per phase and decides on group-wide scaling"),
    ("Digital Operations Steering Group (proposed chair: COO)",
     "Prioritises use cases, tracks value, risk and capacity; advises the Board at each gate. "
     "Cannot override a plant stop or a security block"),
    ("Architecture & Security Board",
     "Owns group standards for platform, integration, OT segmentation and remote access; rules on time-bound exceptions"),
    ("Business owner", "Accountable for the outcome, process change, adoption and realised benefits"),
    ("CFO / Finance", "Validates business case, measurement method and realised benefits before each gate"),
    ("CIO / Group IT", "Owns architecture, platform, integration standards and IT roadmap"),
    ("OT / Engineering", "Machine integration, OT safety, test and change sign-off; can pause a test"),
    ("Plant manager", "Own go/no-go before every test or roll-out with production impact; can pause at once"),
    ("CISO", "Sets security and privacy requirements; blocks a roll-out above the risk appetite"),
]
assert len(table.rows) == len(ROLES)
for row, values in zip(table.rows, ROLES):
    for cell, value in zip(row.cells, values):
        set_para(cell.text_frame.paragraphs[0], value)

ESCALATION = [
    ("Plant risk", "→ Plant manager pauses; OT investigates"),
    ("Exception to a standard", "→ No roll-out until the Architecture & Security Board rules"),
    ("Security risk above appetite", "→ CISO blocks; Steering Group, then Board"),
    ("Budget deviation", "→ Steering Group; outside mandate to the Board"),
    ("Multi-plant incident", "→ COO, CIO and CISO; Steering Group coordinates recovery"),
]
boxes = [shape_named(s5, f"Rectangle: Rounded Corners {i}") for i in (6, 7, 8, 9)]
new_sp = copy.deepcopy(boxes[1]._element)
boxes[1]._element.addnext(new_sp)
new_sp.nvSpPr.cNvPr.id = next_shape_id(s5)
new_sp.nvSpPr.cNvPr.name = "Rectangle: Rounded Corners 11"
boxes = [shape_named(s5, f"Rectangle: Rounded Corners {i}") for i in (6, 7, 11, 8, 9)]

left, total, gap = boxes[0].left, 10972800, 152400
width = (total - gap * (len(boxes) - 1)) // len(boxes)
for i, (box, texts) in enumerate(zip(boxes, ESCALATION)):
    box.left = left + i * (width + gap)
    box.width = width
    set_paras(box, *texts)

set_notes(s5, (
    "Governance between Operations, Business, Finance, IT and OT. Roles are separated on purpose: the Steering Group "
    "assesses and advises, the Board releases funding per phase, and the plant manager decides on local operational "
    "release. No central decision overrides a local stop for safety or continuity. A security exception needs the CISO "
    "to confirm that residual risk stays within the risk appetite before the Architecture & Security Board can approve "
    "it; whoever asks for the exception does not approve it. Decisions, risk owners and exceptions go into one central "
    "register. The Steering Group meets monthly. We propose the COO as chair, because the value is created in the "
    "plants, with the CIO as vice-chair. COBIT 2019 is the accountability frame behind these roles."))

# Slide 6 · MES and design principle 4
set_paras(shape_starting(s6, "L3 · Plant"), None,
          "MES runs locally or local-redundant; a central template is an option, not a final design. "
          "Edge gateways buffer data and run validated models.")
principles = shape_starting(s6, "Design principles")
set_para(principles.text_frame.paragraphs[4],
         "4  Advice flows back through Maximo and MES; write-back to control only after safety, change and security approval.")
set_notes(s6, (
    "Purdue / ISA-95 layering. The group concept placed a central MES in Amsterdam. MES runs production execution and "
    "must keep working when the network fails, so it runs locally or local-redundant. A central template can carry "
    "group standards; local instances and plant integrations stay under local OT management. The final MES design "
    "follows the requirements and supplier review."))

# Slide 9 · program structure
set_paras(shape_starting(s9, "Program structure"), None,
          "At each gate the Steering Group advises, the Board releases the next funding phase and the plant manager "
          "gives a local go/no-go per plant. One SAFe Agile Release Train 'Digital Operations' with product and "
          "platform teams. Monthly Steering Group, quarterly PI planning with the plants.")
set_notes(s9, s9.notes_slide.notes_text_frame.text + (
    " Within each phase every use case passes four gates: selection, design and investment, plant-ready and test, "
    "value proof and scaling. No gate leads automatically to a roll-out across all plants. If the criteria are not "
    "met, the use case is adjusted, limited, postponed or stopped. PI planning turns priorities into work; it does "
    "not take investment or risk decisions."))

prs.save(DST)
print(f"Saved {DST.name}")
