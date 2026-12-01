# THE DECK BRIEF — as delivered

The brief for the deck that exists. `../initial/00_MASTER_PROMPT.md` is the brief for the deck that was
planned; this one is rewritten against the delivered file so that anyone rebuilding, re-giving or
extending the talk starts from the truth rather than from the plan.

**Read `DESIGN.md` alongside this file.** It is the visual system, transcribed from the build. This file
is the deck: its argument, its structure, and what is fixed versus what is open.

If you are handing this package to a design tool to rebuild the deck, paste this file and `DESIGN.md`
together, then paste the seven block files one at a time. That is exactly how the delivered deck was
built, and slide 35 is a picture of it.

---

## The talk

**Title:** Beyond the Model: What Really Makes AI Systems Powerful
**Subtitle:** How agentic systems actually work, and why the model is the least interesting part

**Venue:** Research AI Enablement Meetup, 2026-07-30 — **delivered**
**Speaker:** Quentin Tallon — computational biology / cryo-electron tomography, Scripps Research
**Slot:** 30–45 minutes. The deck's own slide timings span **0:00 → 41:45**, and four slides were cut
live to fit.

**Audience:** research scientists and research-software people. Technically strong, mostly
non-specialists in AI. Many think of LLMs either as a black box or as "the model" and have not thought
about the scaffolding around it. Several will be skeptical that any of this produces real scientific
work. Assume they will fact-check the timeline and will type the commands into a terminal within
minutes.

**The abstract submitted:**

> Large language models have evolved from simple chatbots into powerful agentic systems, but
> many researchers still see them as mysterious black boxes or focus exclusively on the
> underlying models. In this talk, I will present a practical framework for understanding
> modern AI systems, covering their evolution, the architectural layers that make them
> effective, and why context engineering, tools, and orchestration have become more important
> than the model itself. Drawing from my own work applying these systems to computational
> biology and AI research, I will showcase how agentic workflows have accelerated scientific
> software development, literature exploration, and research planning.

## The one argument

Every slide serves this: **the model is one layer of nine. The other eight are yours to design, and
they are why two people get very different results from the same model.**

The delivered deck earns that claim four times, not three:

1. **Historically** — the field itself pivoted from "better prompts" to "better environments" in 2024
   (block 2, landing on slide 10).
2. **Structurally** — a nine-layer taxonomy, each layer grounded in a real config file (block 3,
   landing on slide 17: one rented, eight yours).
3. **Empirically** — four projects on the speaker's own machine, with every number re-derived
   (block 5), and an honest slide about what went wrong (slide 31).
4. **Reflexively** — the deck itself. It was destroyed and rebuilt in an afternoon because it was
   markdown in a project folder, and slide 36 lists all nine layers against what each one did to make
   it (block 7).

The fourth was not planned. It exists because the first draft was destroyed two days before the talk,
and it turned out to be the best demonstration available. If you are ever tempted to cut the coda for
time: don't. It is the argument, not an aside.

## Structure — 37 numbered slides, 44 sections, seven blocks

The deck presents as five sections on a roadmap rail, plus framing before them and a coda after.

| Block | Sections | Slot | Job in the argument |
|---|---|---|---|
| 1 — Framing | 1, 2, 3 | 0:00 → 4:45 | Name the wrong mental model, state the thesis |
| 2 — How we got here | 4a, 4–10 | 4:45 → 12:45 | The field's own pivot from prompts to environments |
| 3 — The nine layers | 11a, 11–18 | 12:45 → 22:45 | The core framework, grounded in real files |
| 4 — How to set it up | 19a, 19–23 | 22:45 → 28:45 | What to actually do on Monday |
| 5 — What it actually did | 24a, 24–31 (+29b) | 28:45 → 37:45 | Receipts from four real projects |
| 6 — Where it breaks | 32a, 32, 33 | 37:45 → 41:45 | Honest limits |
| 7 — How this deck was made | 34a, 34, 35, 36, 37 | 41:45 → close | The thesis demonstrated, then restated |

The five rail stations are `01 How we got here`, `02 The nine layers`, `03 How to set it up`,
`04 What it actually did`, `05 Where it breaks`. Block 1 comes before the rail and block 7 sits outside
it — its divider lights all five stations and says `and one more thing`.

Letter-suffixed sections are the six dividers (`4a`, `11a`, `19a`, `24a`, `32a`, `34a`) plus one insert
(`29b`).

**Three recurring visual motifs carry the deck and are byte-identical across their placements:**

1. **The nine-layer stack** — nine bars, `Runtime` at the bottom, one family lit per slide. Eight
   placements: slides 11–17 and the callback on 36.
2. **The roadmap rail** — five stations, one lit. Seven placements: slide 3 and the six dividers.
3. **The era rail** — five eras on one rail, one lit. Five placements: slides 4, 5, 6, 7, 9.

Nothing moves between placements. Only the lit state changes. That constancy is the pedagogy — the room
learns the shape once, then watches attention move through it. If a bar shifts by four pixels between
slide 12 and slide 13, the effect the whole block depends on is gone.

## Four slides are marked cut

Slides **08**, **20**, **23** and **31** carry `data-deck-skip`: they are in the file but were not shown.
Prev/next navigation steps over them and they are hidden at print. Their content is retained in full in
the block files, and each carries a `**CUT**` marker.

Two of those four were on the first version's *never cut* list. That is what a live 40-minute slot does
to a plan. If you have the full 45 minutes, restore 23 first — its own notes call it the
highest-return thing in the talk — then 31.

## What is fixed and what is open

**Fixed — every VERBATIM string.** Marked in the block files. They are quoted from real files, real
error messages, real tool output, or official documentation. Reproduce them character for character. Do
not fix spelling, expand abbreviations, or tidy syntax. This includes the demoted ones — the 23px muted
config excerpts are the evidence that the plain-language line above them is not a simplification, so a
tidied excerpt defeats its own purpose. `opus[1m]` is real. The API error on slide 33 is real, including
the possessive apostrophe in `Opus 5 (1M context)'s`.

**Fixed — every STRUCTURAL property.** Marked in the block files. These are layout properties that
carry meaning: geometry invariance on the three motifs, `Runtime` at the bottom of the stack, the
one-way arrow on slide 27, the `‹` direction on slide 14, the eight-to-one bracket ratio on slide 17,
the reserved transparent left border on slide 21's rows. Restyle freely; preserve the property.

**Fixed — the numbers.** Every figure on slides 24–31 was re-derived from git and the filesystem rather
than recalled. **In this repository those figures are placeholders** (see `05_success_stories.md`): the
delivered numbers describe private research and are not reproduced. Re-derive your own; if a number
needs to change, re-derive it. Never adjust one to fit a line.

**Fixed — six images used as supplied (omitted here).** In the delivered deck, block 5 placed six
images exactly as supplied: four captures of real software, a render of a real exported artefact, and a
photograph of a real physical object. They are evidence. Crop and scale; do not composite, recolour,
reconstruct, or wrap in device frames or browser-chrome mockups. **The six files are not in this
repository** because they show private or unpublished work; `05_success_stories.md` ("Images omitted")
says what each was for, and the rule carries over to your own.

**Open — the figures.** All 37 are HTML and CSS on the slide. Each block file specs its own at the
bottom: what it must communicate, its exact text, its construction, and which properties are structural.
Rebuild them in any visual language you like as long as the verbatim strings and structural properties
survive.

**Open — execution.** Composition within an archetype, the craft of each figure, optical balance, where
the eye enters a slide, how a dense reference table stays readable, what to leave empty. A design system
fixes the vocabulary; it does not write the sentences.

## Design system

**It is in `DESIGN.md`.** 16:9 at 2560×1440, 128px side margins, 96px top and bottom, on a pale
lavender-white ground. `Instrument Sans` and `JetBrains Mono`. Do not re-derive the palette or the type
scale from this file — read them there, including § 8, which lists the eight places the build departed
from the original spec.

Four things are worth repeating because they are the most common ways this deck could go wrong:

- **Pigments have three tiers and the tier is the rule.** `.ink` for text, `.line` for strokes ≥2px,
  `.fill` for area fills only. The sampled pigments measure as low as 1.20:1 against the page, so a
  `.fill` value used as text is invisible from the back of the room.
- **Cyan means "this is the lit element" and nothing else.** It carries the highlight on the stack, the
  era rail and the roadmap. Using it decoratively anywhere breaks the one signal the deck depends on.
  Checked across all 43 sections: it is never decorative.
- **Dimmed is lighter, not darker.** On a pale ground, lower contrast means lighter. Lit = cyan fill +
  ink label. Dimmed = page ground + hairline + muted label. Dimmed must stay legible; the room has to
  see the whole shape to see which part is highlighted.
- **Gold is never text.** It is a band carrying ink text, with a 3px deep-olive rule. It marks "the
  problem it opened" on every era slide and the payoff line elsewhere.

**Editorial rules:**

- One idea per slide. Never more than five items. Prefer three or four.
- Every file path, command and config key is monospace and quoted verbatim.
- No stock imagery, no gradients-as-decoration, no icons standing in for ideas, no "AI brain" visuals.
  Ever. The delivered deck uses zero icons.
- No slide numbers on section dividers; a small unobtrusive mono number bottom-right elsewhere, behind
  the `showSlideNumbers` toggle.
- **Speaker prose stays off the slides.** It lives in each slide's `data-speaker-notes` attribute and is
  consolidated in `SPEAKER_NOTES.md`. If a slide looks empty, that is correct — the speaker is talking
  over it.
- **The plain-language statement is the primary content, at readable size. The real syntax may stay,
  smaller and de-emphasised, as evidence that the plain-language version is not a simplification. Never
  the other way around.** This is the single most important editorial rule in the delivered deck; it is
  `cleanup/CLEANUP.md` §1.2 and it shaped slides 8, 12, 13, 14, 15, 19, 21 and 32.

**One product, two surfaces.** The deck teaches Claude Code in the terminal, and names the Claude app
only where the two genuinely differ: a model picker instead of a config file (slide 12), and different
approval handling (slide 21, marked `terminal only`). Codex appears exactly once, on slide 9's history
list, where it belongs. Do not reintroduce a second vendor's tooling as part of a working setup.

## The seven block files

Each is **self-contained**: slide copy, the speaker notes as delivered, and the full construction spec
for that block's figures at the bottom. Nothing in one block depends on another, except that the three
motifs are specced once — the stack in `03_taxonomy.md`, the roadmap in `01_intro.md`, the era rail in
`02_history.md` — and referenced from the other files.

```
01_intro.md                     1, 2, 3                    + 1 image
02_history.md                   4a, 4, 5, 6, 7, 8*, 9, 10  no images
03_taxonomy.md                  11a, 11–18                 no images
04_recommendations.md           19a, 19, 20*, 21, 22, 23*  no images
05_success_stories.md           24a, 24–31 (+29b)          + 6 images
06_limits.md                    32a, 32, 33                no images
07_how_this_deck_was_made.md    34a, 34, 35, 36, 37        + 1 image
```

`*` = marked `data-deck-skip`.

## Everything else in this folder

```
SPEAKER_NOTES.md   the delivered notes, consolidated, with the timing table
DESIGN.md          the design system as built, and its diff against version 1.0
FIGURES.md         every figure, where it is specced, and the eight images
SOURCES.md         every external claim on a delivered slide, and which ones are unsourced
CHANGES.md         initial → cleanup → delivered, and the four real divergences
README.md          how this package maps to the deck, and the one gap in it
assets/            the eight images the deck uses
```

## If you are giving this talk again

1. Read `SPEAKER_NOTES.md` end to end once. It is cue notes, not a script — do not try to read it
   aloud.
2. Decide the four cuts before you start, not during. The delivered set was 08, 20, 23, 31; with more
   time, restore 23 and 31.
3. Re-derive the numbers. (The delivered package kept the commands in a provenance file that is not
   carried into this repository; keep your own.)
4. Re-verify `/effort` and `/feedback` against `/help` on the machine you present from —
   `SOURCES.md` flags both as unverified.
5. Slides 18 and 33 are worth overrunning. Block 7 is not cuttable.
6. Have the A2A date answer ready. `SOURCES.md` explains why the deck says 2026-03-12 and several
   articles say April.

---
