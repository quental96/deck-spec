# Beyond the Model — the deck as delivered

This folder is the talk that was actually given, in markdown. It was transcribed from
`Beyond the Model.dc.html` in the Claude Design project after the fact, not written before it.

`../initial/` is the first version's source and specced a 36-slide deck. `../cleanup/CLEANUP.md` is the
revision brief that reworked it toward 37. **Neither describes what was presented.** The delivered deck
diverges from both, and `CHANGES.md` says exactly where.

- **Delivered:** 2026-07-30, Research AI Enablement Meetup, Scripps Research
- **Deck:** `Beyond the Model.dc.html`, in a Claude Design project (its id is not reproduced here; the deck file is not in this repository)
- **The deck is the source of truth.** This folder is a faithful transcription. If they ever disagree,
  the deck is right.

---

## What is in here

```
00_MASTER_PROMPT.md             the brief for the deck that exists
01_intro.md                     slides 1, 2, 3
02_history.md                   slides 4a, 4, 5, 6, 7, 8*, 9, 10
03_taxonomy.md                  slides 11a, 11–18
04_recommendations.md           slides 19a, 19, 20*, 21, 22, 23*
05_success_stories.md           slides 24a, 24–31, plus 29b
06_limits.md                    slides 32a, 32, 33
07_how_this_deck_was_made.md    slides 34a, 34, 35, 36, 37
SPEAKER_NOTES.md                every slide's notes, verbatim, with the timing table
DESIGN.md                       the design system as built, plus an 8-item diff against version 1.0
FIGURES.md                      all 37 figures, where each is specced, and the 8 omitted images
SOURCES.md                      every external claim on a delivered slide
CHANGES.md                      initial → cleanup → delivered
assets/OMITTED.md               the 8 images the deck used, none of them in this repository
```

`*` = marked `data-deck-skip` in the deck — in the file, not shown on the day.

Each block file has the same two-part shape as the `../initial/` files: slide copy first, then
`# Figure specs as built`. Every slide entry carries its `data-label`, its layout, its copy, its
verbatim strings, its structural properties, and its speaker notes.

`06_limits_and_close.md` became `06_limits.md` because the close moved into block 7.

---

## Slide map

44 sections. 37 numbered slides, six dividers, one insert.

| # | Section | Block | Notes |
|---|---|---|---|
| 1 | Title | 1 | |
| 2 | Two mental models | 1 | never cut |
| 3 | Where we are going | 1 | |
| 4a | *divider — How we got here* | 2 | station 01 |
| 4 | 2017–2020 | 2 | |
| 5 | 2022 | 2 | |
| 6 | 2023 | 2 | |
| 7 | 2024 | 2 | |
| 8 | Agent-Computer Interface | 2 | **cut** |
| 9 | 2025–2026 | 2 | |
| 10 | The shift | 2 | |
| 11a | *divider — The nine layers* | 3 | station 02 |
| 11 | Nine layers | 3 | |
| 12 | Substrate | 3 | |
| 13 | Context | 3 | |
| 14 | Action | 3 | |
| 15 | Coordination | 3 | |
| 16 | Research | 3 | |
| 17 | Where the leverage is | 3 | never cut |
| 18 | The routing rule | 3 | never cut · worth overrunning |
| 19a | *divider — How to set it up* | 4 | station 03 |
| 19 | Two levels | 4 | |
| 20 | Five commands | 4 | **cut** |
| 21 | Permission modes | 4 | |
| 22 | Minimal skeletons | 4 | |
| 23 | AGENTS.md rules | 4 | **cut** |
| 24a | *divider — What it actually did* | 5 | station 04 |
| 24 | [project 1: the control layer] | 5 | placeholder content |
| 25 | [project 2] | 5 | screenshot (omitted) |
| 26 | [project 2, more views] | 5 | screenshots (omitted) |
| 27 | Additive by construction | 5 | |
| 28 | [project 3] | 5 | screenshot (omitted) |
| 29 | [project 3: the output] | 5 | render (omitted) |
| 29b | [project 3: the final object] | 5 | photo (omitted) · added after `CLEANUP.md` |
| 30 | The workflow underneath | 5 | |
| 31 | What it did not do | 5 | **cut** · was never-cut · worth overrunning |
| 32a | *divider — Where it breaks* | 6 | station 05 |
| 32 | Cost and context | 6 | |
| 33 | Safeguards | 6 | never cut · worth overrunning |
| 34a | *divider — and one more thing* | 7 | all five stations lit |
| 34 | The accident | 7 | |
| 35 | The rebuild | 7 | |
| 36 | All nine | 7 | partially retrieved — see below |
| 37 | Close | 7 | **not retrieved** — see below |

---

## The one gap in this package

`DesignSync.get_file` returns at most **256 KiB** and `Beyond the Model.dc.html` is larger than that.
The response was truncated at exactly 262,144 bytes, and the cut lands **inside slide 36**. So two
things in this folder are not verbatim:

| What | Status |
|---|---|
| Slide 36, bars 1–3 (Research, Orchestration, Interface) | **verbatim** from the deck |
| Slide 36, bars 4–9 (Skill, Tool, Governance, Knowledge, Token, Runtime) and its bottom line | **reconstructed** from the slide's own speaker notes, which enumerate all nine roles. Marked `UNVERIFIED` in `07_how_this_deck_was_made.md`. |
| Slide 37 (Close), including its speaker notes | **not retrieved.** Marked `PENDING`. The entry carries the `close_thesis` spec from `../initial/06_limits_and_close.md` *(not carried into this repository)* (not carried into this repository) as the intent, clearly labelled as unconfirmed. |

Expect small wording differences in the reconstructed bars. The one measurable case: the Orchestration
bar reads *"seven blocks, **built** one message at a time"* on the slide where the notes say *"seven
blocks, one message at a time"*. The notes are close but not identical.

**To close the gap**, do any one of these:

1. Open the project in a browser, copy the tail of `Beyond the Model.dc.html` from
   `<section data-label="36 All nine"` to the end, and replace the two marked blocks in
   `07_how_this_deck_was_made.md`. A few hundred lines.
2. Connect the Chrome extension and read it from the design project directly.
3. Split the deck in the project so no single file exceeds 256 KiB, then re-fetch.

Everything else in this folder — 42 of 43 retrieved sections, all speaker notes except slide 37's, every
figure spec, every verbatim string — is transcribed from the deck and machine-checked against it. See
"How this was verified" below.

---

## Assets

The delivered deck used eight images. **None is in this repository**: seven show private or
unpublished work and one (`meme.jpg`) is a third-party comic. `assets/OMITTED.md` lists them and
`FIGURES.md` records each one's role and placement.

| File (omitted) | Slide | What it was |
|---|---|---|
| `title-background.png` | 1 | decorative painting, used as texture |
| `screenshot-1.png` | 25 | capture of a 2D data viewer |
| `screenshot-2.png` | 26 | the same data in 3D |
| `screenshot-3.png` | 26 | pipeline-progress dashboard |
| `screenshot-4.png` | 28 | desktop GUI with real input loaded |
| `render.png` | 29 | render of a real exported artefact |
| `photograph.jpeg` | 29b | phone photograph of the finished physical object (also missing from the delivered package: a 256 KiB retrieval cap truncated it) |
| `meme.jpg` | 34 | third-party comic of a cyclist and a stick |

**The 37 pre-rendered PNGs the first version produced are not used by the delivered deck**, and are not
in this repository either. Every figure was rebuilt natively in HTML and CSS. `make_diagrams.py`
(in `../initial/assets/src/`, scrubbed) is a stale renderer: it still emits two deleted figures and none
of the four new ones. `FIGURES.md` explains this in full.

**What `../initial/` holds here:** only the first version's brief and README, and the generator script.
Its draft slide files, 37 SVGs, 37 PNGs and provenance file are not in this repository.

---

## How to use this

**Giving the talk again** — start with `SPEAKER_NOTES.md`, then `00_MASTER_PROMPT.md` → "If you are
giving this talk again". Decide the cuts before you start.

**Rebuilding the deck** — paste `00_MASTER_PROMPT.md` and `DESIGN.md` together, then the seven block
files one at a time. That is how the delivered deck was built, and slide 35 is a diagram of exactly that
process.

**Editing a figure** — edit `Beyond the Model.dc.html` in the design project, then update the block
file here so the transcription stays true. See `FIGURES.md` → "If you need to change a figure".

**Reusing one part** — the four most portable things, in order: slide 18's routing rule, slide 23's
eight `AGENTS.md` rules, slide 22's two directory skeletons, and slide 30's six-stage spec flow. All
four are text and none of them depend on the rest of the talk.

---

## How this was verified

*(This section describes the check run on the delivered package, before the private content was removed
from this copy; the scrubbed block 5 and the omitted images are no longer covered by it.)*

Every claim of fidelity in this folder was machine-checked against the retrieved deck HTML rather than
eyeballed. A script walked every text node in all 43 sections — unescaping entities, splitting on `<br>`,
normalising only whitespace — and asserted that each one appears verbatim somewhere in the seven block
files. It then did the same for every `data-speaker-notes` paragraph, against both the block files and
`SPEAKER_NOTES.md`.

```
TEXT NODES        803 checked, 0 missing
SPEAKER NOTES     0 missing paragraphs (checked in both places)
COVERAGE          44 "## Slide" entries; deck order matched exactly, no gaps, no duplicates
CUT MARKERS       deck {8, 20, 23, 31} == marked **CUT** {8, 20, 23, 31}
ASSETS            8 referenced, 7 present, 1 missing (a phone photograph) — in the delivered package
```

Two things are deliberately outside that check: the `sc-if` blocks, which hold the slide-number and
guide-frame overlays rather than slide content, and the two marked blocks on slides 36 and 37, which
could not be retrieved. Everything else in the deck is in this folder, character for character.

To re-run the check after editing anything here, walk the deck's text nodes and grep each one — the
whole test is "does this string appear in `final/`", and it should stay at zero misses.

---
