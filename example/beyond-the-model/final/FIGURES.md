# Figure index — as built

Replaces `../initial/DIAGRAM_CONTENT.md` *(not carried into this repository)*. There is still no figure *content* in this file, on purpose —
each figure's content is specced in the block file that carries its slide. This is the lookup table and
the provenance record.

## The one thing to know first

**None of the 37 pre-rendered PNGs in `../initial/assets/` *(not carried into this repository)* are used by the delivered deck.**

Every figure was rebuilt natively in HTML and CSS inside the design project. `make_diagrams.py`, the 37
SVGs it emits and the 37 PNGs `rsvg-convert` produced from them are a **reference draft**, not a
dependency. They served their purpose — they were the content spec the build worked from — and they are
now out of date in three ways:

- they still render `stack_families` and `arbiter_loop`, both of which were deleted
- they still render `custom_layers`, which was replaced
- they render nothing for the four figures the delivered deck added

Do not regenerate them expecting to change the deck. Editing a figure means editing
`Beyond the Model.dc.html`.

Eight raster files *were* used in the delivered deck, and six of those were evidence. They are listed at the end — and omitted from this repository.

---

## Named figures

37 figures on 43 sections. Names in backticks are the names `../initial/` gave them and are kept for
continuity; four are new and are marked. Names are not printed on the slides.

| Figure | Slide | Specced in | Motif |
|---|---|---|---|
| `blackbox_vs_stack` | 2 | `01_intro.md` | |
| `roadmap` | 3 | `01_intro.md` | roadmap rail |
| `roadmap` — station 01 lit | 4a | `01_intro.md` | roadmap rail |
| `timeline_era1` | 4 | `02_history.md` | era rail |
| `timeline_era2` | 5 | `02_history.md` | era rail |
| `timeline_era3` | 6 | `02_history.md` | era rail |
| `timeline_era4` | 7 | `02_history.md` | era rail |
| `aci_interface` | 8 `[CUT]` | `02_history.md` | |
| `timeline_era5` | 9 | `02_history.md` | era rail |
| `pivot_environments` | 10 | `02_history.md` | |
| `roadmap` — station 02 lit | 11a | `01_intro.md` | roadmap rail |
| `stack_full` | 11 | `03_taxonomy.md` | nine-bar stack |
| `stack_substrate` | 12 | `03_taxonomy.md` | nine-bar stack |
| `stack_context` | 13 | `03_taxonomy.md` | nine-bar stack |
| `stack_action` | 14 | `03_taxonomy.md` | nine-bar stack |
| `stack_coordination` | 15 | `03_taxonomy.md` | nine-bar stack |
| `stack_research` | 16 | `03_taxonomy.md` | nine-bar stack |
| `stack_control` | 17 | `03_taxonomy.md` | nine-bar stack |
| `routing_rule` | 18 | `03_taxonomy.md` | |
| `roadmap` — station 03 lit | 19a | `01_intro.md` | roadmap rail |
| `two_levels` | 19 | `04_recommendations.md` | |
| `five_commands` **new** | 20 `[CUT]` | `04_recommendations.md` | |
| `permission_dial` | 21 | `04_recommendations.md` | |
| `skeletons` | 22 | `04_recommendations.md` | |
| `agents_md_annotated` | 23 `[CUT]` | `04_recommendations.md` | |
| `roadmap` — station 04 lit | 24a | `01_intro.md` | roadmap rail |
| `hub_fanout` | 24 | `05_success_stories.md` | |
| `additive_arch` | 27 | `05_success_stories.md` | |
| `pipeline_strip` | 28 | `05_success_stories.md` | |
| `spec_flow` | 30 | `05_success_stories.md` | |
| `didnt_do` | 31 `[CUT]` | `05_success_stories.md` | |
| `roadmap` — station 05 lit | 32a | `01_intro.md` | roadmap rail |
| `context_budget` | 32 | `06_limits.md` | |
| `safeguards` | 33 | `06_limits.md` | |
| `roadmap` — all five lit **new** | 34a | `01_intro.md` | roadmap rail |
| `deck_pipeline` **new** | 35 | `07_how_this_deck_was_made.md` | |
| the nine-bar stack, all nine lit **new** | 36 | `03_taxonomy.md` | nine-bar stack |
| `close_thesis` | 37 | `07_how_this_deck_was_made.md` | **pending** — see `README.md` |

Slides with no figure: 1 (title), 25, 26, 28's main body, 29, 29b (captures), 34 (one image).

## The three motifs

Almost half the deck is three components in different states. Their geometry is locked and byte-identical
across placements; only the lit state changes. Get this wrong and the pedagogy the whole deck depends on
is gone.

| Motif | Placements | Slides | Spec |
|---|---|---|---|
| the **nine-bar stack** | 8 | 11, 12, 13, 14, 15, 16, 17, 36 | `03_taxonomy.md` |
| the **roadmap rail** | 7 | 3, 4a, 11a, 19a, 24a, 32a, 34a | `01_intro.md` |
| the **era rail** | 5 | 4, 5, 6, 7, 9 | `02_history.md` |

Slide 2's right-hand panel is a fourth appearance of the stack in miniature — nine bars, 76px instead of
96px, no family rail, no glosses. It is the only place the motif is allowed to change size, because it
appears there before the audience knows it is a motif.

## Figures that no longer exist

| Figure | Was slide | What happened |
|---|---|---|
| `stack_families` | 19 (old) | Slide deleted, `cleanup/CLEANUP.md` §3.3. The four families survive as the left-hand rail on every stack slide. |
| `arbiter_loop` | 33 (old) | Slide deleted, §5.1. The idea survives in speech only: *whatever grades the work should not be able to do the work.* |
| `custom_layers` | 21 (old) | Replaced. §4.3 specified a two-dimensional `commitment_axis` plot in its place; what shipped is `five_commands` instead. See `CHANGES.md`. |
| `commitment_axis` | — | Specified in §4.3, **never built**. |

`make_diagrams.py` still contains `fig_custom_layers` and `fig_arbiter`, and has no function for
`commitment_axis`, `five_commands` or `deck_pipeline`. That is a stale renderer, not a missing figure.

---

## Images used as supplied — omitted from this repository

The delivered deck used **eight raster files**. Six were evidence and had to be placed as supplied —
never redrawn, re-rendered or restyled, because a redrawn capture is a claim, not a record. **None of
the eight is in this repository**: seven show private or unpublished work and one is a third-party
comic. The table keeps their roles and placements, because that is the method; the files are gaps, and
`assets/OMITTED.md` says so beside where they would sit.

| File (omitted) | Slide | Role | What it was | Placement |
|---|---|---|---|---|
| `title-background.png` | 1 | background field | a decorative scientific painting, used as texture | `1360 × 1360`, `object-fit: contain`, `opacity: 0.16`, `filter: saturate(0.55)`, top-right |
| `screenshot-1.png` | 25 | evidence | a capture of the speaker's 2D data viewer | `1707 × 960`, 12px radius, hairline border |
| `screenshot-2.png` | 26 | evidence | the same data in a 3D view | `1112 × 626`, 12px radius, hairline border |
| `screenshot-3.png` | 26 | evidence | a pipeline-progress dashboard | `1112 × 626`, 12px radius, hairline border |
| `screenshot-4.png` | 28 | evidence | a desktop GUI with real input loaded | `1400 × 788` full frame, **and again** scaled to `5266 × 2962` inside an 88px window offset `top: -2876px` to enlarge the status bar |
| `render.png` | 29 | evidence | a render of a real exported artefact | `2100 × 1000`, `object-position: bottom`, **no radius, no border** — transparent-backed render with a baked contact shadow |
| `photograph.jpeg` | 29b | evidence | a phone photograph of the finished physical object | `1280 × 960`, 12px radius, hairline border |
| `meme.jpg` | 34 | comic | a third-party three-panel cartoon of a cyclist putting a stick through their own front wheel | `735 × 1000`, `object-fit: contain`, no radius, no border, empty `alt` |

**No shadows.** `../initial/DESIGN.md` *(not carried into this repository)* § 5 reserved an `{elevation.capture}` shadow for the five
captures; the delivered deck uses none. See `DESIGN.md` § 8, diff item 3.

### Provenance

In the delivered package, the five renders and captures were produced on the speaker's machine on
**2026-07-29**, and a provenance file recorded the exact command, environment and parameters for each
one (a virtual-display driver for the desktop GUI, a browser DevTools driver for the three browser
captures, and a Blender Cycles setup for the render). **That file is not carried into this
repository.** The practice is the method: record how each evidence image was produced, so it can be
re-shot.

Two files had no build recipe: the phone photograph, and the third-party cartoon on slide 34. The
cartoon is not original work; if a deck is ever published rather than presented, that is worth a second
thought — and is why it is not redistributed here.

A note on rights that applies to your own deck: deriving colour values from an artwork raises no rights
question; *displaying* the artwork would. The delivered deck's palette was sampled from a painting that
it did not display; a different, lab-owned image was used as the texture on slide 1.

---

## If you need to change a figure

1. Open `Beyond the Model.dc.html` in your Claude Design project (the delivered package recorded the
   project's id here; it is not reproduced in this repository).
2. Find the slide by its `data-label`. Every label is recorded in the block files.
3. If the figure is one of the three motifs, change **every** placement or none. Geometry invariance is
   the effect.
4. Update the corresponding block file in this folder so the transcription stays true.

Do not edit `../initial/assets/src/make_diagrams.py` expecting the deck to change. It does not feed it.

---
