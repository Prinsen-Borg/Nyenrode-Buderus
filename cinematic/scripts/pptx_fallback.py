"""Assemble fallback/keynote.pptx from the screenshots made by pptx_fallback.cjs."""
import json, sys
from pptx import Presentation
from pptx.util import Emu
J = json.load(open(sys.argv[1]))
prs = Presentation()
prs.slide_width, prs.slide_height = Emu(12192000), Emu(6858000)  # 16:9
blank = prs.slide_layouts[6]
W, H = prs.slide_width, prs.slide_height
s = prs.slides.add_slide(blank)
if J["film"]:
    s.shapes.add_movie(J["film"], 0, 0, W, H, poster_frame_image=J["poster"], mime_type="video/mp4")
    s.notes_slide.notes_text_frame.text = "Film, 1:00. Click the picture to play it. Stay silent while it runs."
else:
    s.shapes.add_picture(J["poster"], 0, 0, W, H)
    s.notes_slide.notes_text_frame.text = "Title. The film is not in this small file: play fallback/film-1080p.mp4 first, or skip it."
for it in J["list"]:
    s = prs.slides.add_slide(blank)
    s.shapes.add_picture(it["img"], 0, 0, W, H)
    if it["notes"] and not it["notes"].startswith("No notes"):
        s.notes_slide.notes_text_frame.text = "Hold this during Q&A. The backups B1 to B7 follow." if it["key"] == "end" else it["notes"]
prs.save(J["out"])
print("slides", len(prs.slides), "->", J["out"])
