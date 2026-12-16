# Cinematic business case (Buderus, Group 3)

A presentation app for the board session on 16 December 2026. It has five states:

| State | What it is | Length |
|---|---|---|
| Lobby | Waiting screen with a slow, looping signal. Any key starts the film. | loop of 24 s |
| Film | Silent film: signal → market (scenario) → cost-to-serve pitch → tension → answer → money → gates → people → the ask | 60 s |
| Keynote | Ten slides, headlines identical to the round-4 board deck; the presenter talks | about 12 min |
| End card | The five board decisions, word for word | stays up during Q&A |
| Backups | B1 gate criteria · B2 sensitivity · B3 downside · B4 risk limits and decision 4 · B5 roadmap · B6 risk matrix · B7 risks with their COBIT 2019 objectives | on demand |

Everything runs offline from one HTML file. No network, no fonts from a CDN.

## Where things are

| What | Path |
|---|---|
| Online, to view and share | Claude artifact (public link): https://claude.ai/artifact/63pY6huQFPh9gSyHat9SMF |
| Online, share copy for Claude users | Claude artifact: https://claude.ai/artifact/4BSSP2UuDKrxT8XyiwZCww (private until the owner shares it with **Share**). Every new build is published to both artifacts. |
| Few-clicks version (one click shows a whole picture: 17 clicks for slides 1–10 instead of 42) | Claude artifact (private until shared): https://claude.ai/artifact/2d39viVxsaP1iiAUB1X1XQ · offline: `buderus-cinematic-fewclicks.html` · in any version: press **C** to switch, or add `?clicks=few` to the URL |
| One-click version (a click only changes slides; each slide plays all its pictures by itself, holding each 15 s where a picture is replaced: slides 3, 6, 7, 8, 9) | Claude artifact (private until shared): https://claude.ai/artifact/NHtFVsAzF7G4DveRhiBAKh · offline: `buderus-cinematic-oneclick.html` · in any version: **C** cycles all clicks → few clicks → one click per slide, or add `?clicks=one` (and `&hold=20` for a longer hold) to the URL |
| Offline single file (use this on the day) | `buderus-cinematic.html`: download it and open it in Chrome or Edge; it is the same file as `dist-single/index.html` |
| Normal build | `dist/` |
| PDF fallback (slides 1–10 and the end card, final builds; slides 6, 7, 8 and 9 also with their earlier views) | `fallback/keynote.pdf` |
| Presenter cheat sheet (2 pages A4: management summary, the pilot in product terms, OEE, value, innovations; keys, running order, slide lines, Q&A) | `presenter/presenter-cheatsheet.pdf` (rebuild: `python3 scripts/cheatsheet.py` then `node scripts/cheatsheet-pdf.cjs`) |
| PowerPoint fallback (25 slides: the film as a video, the 17 slide views of the PDF, the end card, backups B1–B7; full-screen images with speaker notes, no animation) | `fallback/keynote.pptx` (rebuild: `node scripts/pptx_fallback.cjs`) · small version under 5 MB, without the film: `fallback/keynote-small.pptx` (`node scripts/pptx_fallback.cjs small`) |
| Mobile presenter cheat sheet (follows `keynote-small.pptx` slide by slide: picture, one line to say, full notes, likely questions) | `presenter/presenter-cheatsheet-mobile.html` (rebuild: `python3 scripts/cheatsheet_mobile.py`) · Claude artifact (private): https://claude.ai/artifact/NQAypEN1xUY96tKT9D18nm |
| After-movie for the group (36 s, vertical 1080×1920, H.264 + AAC, 6 MB, for WhatsApp; the soundtrack is synthesised by `aftermovie/music.py`) | `fallback/aftermovie-group3.mp4` (rebuild: `node aftermovie/render.cjs`) |
| Ebook for a general reader (20 pages A4: the case, the proposed programme and why it matters, how the presentation was built and how AI agent reviews were used) | `ebook/buderus-ebook.pdf` (rebuild: `node ebook/shots.cjs <dir>`, `python3 ebook/build.py <dir>`, `node ebook/pdf.cjs`) |
| Video fallback (the film, 1080p, 25 fps, H.264) | `fallback/film-1080p.mp4` |
| Storyboard and build list | `STORYBOARD.md` |
| Every on-screen sentence, with its source | `src/content.en.json` |
| Numbers (generated, never typed) | `src/data/buca.json`, `src/data/decisions.json` |
| Checks | `review/number-check.md`, `review/review.md` |

## How to start

```bash
cd cinematic
npm install
npm run all        # data from the model, then dist/ and dist-single/
```

Open `dist-single/index.html` in Chrome or Edge, press **F** for full screen. Any key starts the film.

During development: `npm run dev`.

### Where the numbers come from

`npm run data` runs `deliverables/business-case/model_v7.py`, checks that the result equals `sync/model-v7.json`, and writes `src/data/buca.json`. The five decisions come from `sync/besluiten.json`. Sentences in `src/content.en.json` hold tokens such as `{{m:invest_total}}`; the app fills them from the model, so no figure is typed into the slides. `python3 scripts/number_check.py` reads every figure that was rendered on screen and checks it against the model, the canonical facts and the deck.

## Presenter cheat sheet

| Key | Does |
|---|---|
| → · Space · PageDown · ↓ · click | Next build (in the film: next shot) |
| ← · PageUp · ↑ · Backspace | Previous build |
| any key in the lobby | Start the film |
| F | Full screen on/off |
| B or . | Black screen on/off (clicker "blank" button) |
| M or the **Sections** button (top left, shows when the mouse moves) | Navigation pane: jump to any section, film chapter, slide or backup; back and next buttons; Esc closes |
| G | Overview of all scenes; arrows + Enter to jump, Esc to close |
| 1–9, 0 then Enter | Jump to slide number (11 = end card, 12–18 = backups B1–B7) |
| R | Replay the current slide's animation |
| N | Speaker notes on/off (shows on the same screen; use only when you mirror to a laptop you alone see) |
| S | Safe mode: no background drift, for a slow laptop |
| H | Rehearse mode: timer and scene/build counter |

A clicker that sends PageUp/PageDown and "." works as is.

From the end card, **next** walks through the backups B1 → B7; **back** from any backup returns to the end card.

### URL options

`index.html?scene=3&step=2` opens slide 3 at build 2. `scene` takes a number (0 = film, 1–10 slides, 11 end card, 12–18 backups) or a key (`lobby`, `film`, `end`). `t=45` opens the film at 45 s. `still=1` skips animations (screenshots), `safe=1` starts in safe mode, `play` starts the film playing.

### Running order on the day

1. Open the file, press F, lobby on screen while the jury settles.
2. Any key: the film plays 60 s by itself. Do not talk.
3. Keynote: one key press per build; the builds are listed in `STORYBOARD.md`.
4. End card stays up for Q&A. Backups are one press away.
5. If the laptop fails: `fallback/film-1080p.mp4` and `fallback/keynote.pdf` from a USB stick.

## Stack

Vite 5, TypeScript, GSAP 3.15 (SplitText, DrawSVG, CustomEase; all free under the standard GSAP licence), d3-scale and d3-shape for the charts, the IBM Carbon packages for colours, motion and type, and the IBM Plex fonts bundled as woff2. `vite-plugin-singlefile` inlines everything into one file.

**No React.** Every scene is one deterministic GSAP timeline with a fixed start and end time per build. The app only needs to seek those timelines forward and backward, which is simpler and more reliable without a component framework and its re-renders. It also keeps the single file small (about 0.7 MB including all fonts).

## Source versions

| Source | Version |
|---|---|
| Business case model | `deliverables/business-case/model_v7.py` = `sync/model-v7.json` (V7) |
| Canonical facts | `sync/canonical-facts.md` (round 2) |
| Five decisions | `sync/besluiten.json` |
| Board deck (headlines and notes) | round 4, English (`exports/buderus-board-deck.*`) |
| Point of View paper | round 4, English |
| Case | `CASE.md` |

## Decisions taken without asking

| Decision | Why |
|---|---|
| English on screen, English number format (€55.3m), content in `content.en.json` | LANGUAGE = English |
| Keynote paced for 12 minutes | KEYNOTE_MINUTES was left open; 15-minute slot minus the 60 s film and buffer |
| REVIEW_STOP treated as "no" | Left unfilled; reviews ran and their must-fixes were applied |
| Speaker notes written in English from the round-4 deck | The round-4 deck has no notes |
| End card text at 30 px instead of 32 px | The five decisions word for word must fit on one screen |
| Source lines on backups at 22 px | They are references, not content |
| "group" input tagged as "assumption" | AGENTS.md allows case / public source / assumption; reviewers found "group" ambiguous |
| Carbon data-viz order from memory, hex values from `@carbon/colors` | The package exports colours, not the palette order |
| Payback number static in the film headline | A count-up showed wrong values mid-count |
| Branch `cinematic/2026-12-10` | The branch pattern in the prompt |

Reviews and what was changed: `review/review.md`.
