# Phase 6: reviews

Two fresh agents saw only the case text, 30 frames from the film (one every 3 s) and 19 screenshots (final builds, end card, backups, lobby). Below: what they marked as must-fix and what was done, then what was logged but not changed.

## Creative director: must-fix

| # | Finding | Done |
|---|---|---|
| 1 | End card is a wall of text and runs to the bottom edge | Kept word for word (requirement), but rows now flow in one column with a wider text column; bottom margin is now about 150 px, text at full contrast. Not shortened: the prompt asks for the decisions word for word. |
| 2 | Slide 10 timeline hits the footer; "go/no-go" breaks | Rows and timeline moved up 46 px; non-breaking hyphens |
| 3 | Cards look cut off (slide 2 chips and tiles, slide 5 cards) | Equal tile heights (280 px), chips 150 px, slide 5 cards taller with padding |
| 4 | Provenance chips unreadable; "group" ambiguous; tags missing on slides 2 and 3 | Chips min 20 px, brighter; "group" label replaced by "assumption"; tags on all slide 2 tiles, slide 3 chart and NPV, film value shot |
| 5 | Film value shot cluttered (shrunk chart + two tiles) | Chart stays full width; one callout: "Base case: 60% of the extra output sold · NPV €66.6m at 8%" |
| 6 | Film pacing: the turning point and the gate are too short, dead frame at 27 s | Complication holds about 1 s longer and the dead frame is shorter; value shot 6 → 5 s, governance 5 → 6 s. The ask still holds 12 s (see logged items) |
| 7 | Slide 6 colours mark the column, not the risk | Colour now by risk level: red = high/high, yellow = one high, green = no high |
| 8 | Backup B4 "Never: … for maintenance" contradicts slide 4 | Column is now "Never automatic: safety systems; maintenance actions" |

## CFO: must-fix

| # | Finding | Done |
|---|---|---|
| 1 | The case rests on a hidden 60% sellable assumption | "at 60% sold" next to payback on slide 2, the NPV on slide 3 and the film value shot. The €57.8m split (€43.4m margin on extra volume, €14.4m maintenance, quality, energy) is in the slide 3 notes; not put on screen (see logged items) |
| 2 | Stop at gate 1 (€23.2m) does not reconcile | B3 shows the build-up: tranche 1 €21.1m + running costs €5.1m − benefits €3.0m in 2027; batch 1 keeps running; the €7.6m security baseline stays |
| 3 | Downside chart has no scale, no low point, solid line | €m axis with values, "Downside low −€70.2m (2029)", dashed line kept (fades in instead of drawing) |
| 4 | Slide 3 chart has no caption, unit or tag | Caption: "Cumulative net cash flow, €m, after running costs (€9.4m a year from 2030) · bars: tranches" + assumption tag; NPV €66.6m at 60% sold |
| 5 | Running costs never stated | In the slide 3 caption (€9.4m a year from 2030) and the B3 build-up (€5.1m in 2027) |
| 6 | Tags blur fact and assumption; "pilot proved" overstates the case | Plant and line counts, XP lines and flat networks now tagged assumption; film says "The pilot showed what sensor data can do" |
| 7 | Batch 1 build starts before the March go/no-go | Slide 9 build bar now starts in Q2 2027; next batches get a "Live" bar after gate 2 |

Both reviewers also flagged the payback count-up in the film headline ("Payback in 1.8 years" mid-count). The number in the headline is now static.

## Logged, not changed

- **End card short version** (CD): conflicts with "word for word". The short version is on slide 10.
- **The ask holds 12 s** (CD): the film's total is fixed at 90 s, and the last frame is the hand-off to the presenter.
- **€57.8m split on screen** (CFO): it is said in the notes for slide 3. The slide 4 headline mirrors the deck and was not changed.
- **Downside +15% costs vs sensitivity +25% costs** (CFO): both come from model V7 as defined; for the group to align in the model.
- **Gartner top 3 without on-screen reasons** (both): the reasons are in the slide 4 notes and the paper. Adding them on the slide is a content choice for the group.
- **Supervisory Board budget size** (CFO): the case gives no amount.
- **Smaller polish** (CD): slide 4 waterfall colours; slide 7 connector ticks; B5 label placement; film t11 orphan word; t23 plant outlines; card rule colours on the film's last frame.

## CFO's three Q&A questions (prepare answers)

1. Of the €57.8m a year, how much is hard saving and how much is margin on extra volume? Who in Sales signs up to the 60%? *Answer from the model: €14.4m savings, €43.4m margin on extra volume at 47% margin; Sales sits in the Steering Group (decision 2) and confirms volume at every gate.*
2. If I stop at gate 1, what is the €23.2m and what keeps running? *Backup B3.*
3. Deepest cash exposure in the downside, and does it fit the approved budget? *−€70.2m in 2029 (B3); the case gives no budget amount.*

## After the fixes

`verify.cjs`: 147 steps, 0 console errors, 1 request (the file itself), navigation 72/72 with no mismatches. The only flags left are the three 22 px source lines on the backups (on purpose). `number_check.py`: PASS, 143 figures, 0 unmatched.

## After the reviews (user requests)

- Navigation pane (M / Sections button).
- Risk matrix as a backup (B6) and the COBIT 2019 objectives by name (B7).
- Risk matrix made central: slide 6 is now built on the full matrix (headline unchanged), and the film's baseline shot shows the matrix in miniature with risk 1 moving to low/medium. Colours for the lowest level changed from grey to green in slide 6, B6 and the film.
- 15 Dec, presenter cheat sheet (`presenter/`, 2 pages A4) with a management summary and the pilot explained in product terms (our interpretation; the case gives no pilot scope).
- 15 Dec, elevator pitch and drama:
  - Film: two new shots after the title. *Market* shows the heat-pump market turning and rivals moving first, labelled `scenario · fiction` (dramatised; this is a fictional case and no market figures are shown). *Pitch* shows the four innovations, each with why it matters, and the cost-to-serve argument (lower cost to build and serve → a sharper price → more heat pumps sold). The film is now 102 s.
  - Slide 1 is now the pitch: why now · what · why it matters · how. Its headline no longer mirrors the board deck, on purpose; `number_check.py` reports it as "by request".
  - Slide 4: each use case shows why it matters under its bar.
- 15 Dec, slide 6: a legend with the name of every risk in the first build.
- 15 Dec, slide 7: the first build shows the five as-is limitations (flat networks, supplier tunnels, 18 XP lines, CSV transfers, the pilot sandbox), each with what resolves it; then the target levels.
- 15 Dec, slide 9: a last build with the programme governance: Executive Board, Steering Group, who can stop (CISO, Architecture & Security Board, Finance), the release train and the plants, with rhythm and escalation line.
- The keynote PDF now also has the earlier views of slides 6, 7 and 9 (14 pages).
- 15 Dec, film condensed to 60 s with faster transitions: every shot kept, each replayed 1.3–2.4× faster (`src/film.ts`, condensed playback).
- 15 Dec, slide 6 risk-1 panel made self-explanatory: what the risk means, "each cell shows likelihood / impact", what Batch 1, Next 7 and XP lines are, and what lowers the risk.
- 15 Dec (artifact comment), live OEE made clearer: slide 4 explains it in one sentence above the chart; slide 1 says "live OEE (line efficiency in real time)".
- 15 Dec, three extra builds (deck stays at 10 slides): slide 6 ends with a bridge to section 05 (what architecture and org design must solve for, with risk numbers); slide 8 ends with an org chart, central and local; slide 9 ends with the programme governance in SAFe terms (portfolio, release train, teams, cadence).

- 2026-12-16 · User request: "a version with less clicking, so full slides emerge after a click". Added a few-clicks mode: one click plays all builds of a picture in a row (25% faster). Slides whose later builds replace the picture keep one click per picture: slide 3 (2), 6 (3), 7 (2), 8 (2), 9 (3); all others 1. Total 17 clicks instead of 42. Separate file `buderus-cinematic-fewclicks.html` and a separate artifact; key C or `?clicks=few` switches in any copy. Cheat sheet shows both click counts.
- 2026-12-16 · User request: "one click per slide and then effects just come in, so only click for slide transitions". Added a one-click mode: a click (or ←) only changes slides; the slide plays all its builds by itself and holds each picture 15 s before a later build replaces it (slides 3, 6, 7, 8, 9; `?hold=` changes the hold). Separate file `buderus-cinematic-oneclick.html` and a separate artifact; key C now cycles all → few → one.
- 2026-12-16 · User request: "deliver also a pptx version as fall back". Added `fallback/keynote.pptx` (25 slides, images plus notes, film embedded) and `scripts/pptx_fallback.cjs` / `.py`. Checked by converting it to PDF with LibreOffice: all 25 slides render.
- 2026-12-16 · User request: "cheat sheet as mobile artefact based on the pptx". Added `scripts/cheatsheet_mobile.py` and `presenter/presenter-cheatsheet-mobile.html`: 25 cards in PowerPoint order with picture, one line to say and full notes; numbers and Q&A from the A4 cheat sheet. Checked on a phone viewport, light and dark.
- 2026-12-16 · User request: "few more lines per slide, the audience is a blank sheet". Mobile cheat sheet: three to four plain lines per slide for slides 1–10 and the end card, with terms explained (IT/OT, OEE, gate, OT-DMZ, CISO, SAFe, NIS2); figures checked against the speaker notes by the script.
- 2026-12-16 · User request: "after movie for the group, cinematic, easy to share on WhatsApp". Added `aftermovie/` (page, synthesised soundtrack, renderer) and `fallback/aftermovie-group3.mp4`: 36 s, vertical, no names or photos, figures labelled as assumptions in a fictional case. Checked ten frames from the rendered file and the audio level.
- 2026-12-16 · User request: a 20-page PDF ebook for a general reader on the case, the narrative, how the presentation was built, the AI agent reviews and the programme. Added `ebook/` (builder, pictures script, PDF). Figures come from the model (asserted in the builder); review scores and findings from `exports/review/`. All 20 pages checked for overflow.
