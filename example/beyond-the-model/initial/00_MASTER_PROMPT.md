> **Scrubbed copy, first version.** This is the brief for the *first* version of the deck, kept to show
> where the method started. Only this file, `README.md` and `assets/src/make_diagrams.py` are in this
> repository; the draft slide files, 37 SVGs, 37 PNGs and the provenance file are not. References to the
> speaker's own unpublished projects and images are generalised. The delivered deck diverges from this
> version — see `../final/CHANGES.md`.

# THE DECK BRIEF — send with `DESIGN.md`, in the same message

You are helping me build a conference talk deck. **`DESIGN.md` is attached alongside this
file — read it first.** It is the visual system; this file is the deck: its argument, its
structure, and what is fixed versus what is yours.

**Do not write the slide content yet.** Do only the "What to do right now" section at the
end of this file, then wait — I will paste each content block separately afterwards.

---

## The talk

**Title:** Beyond the Model: What Really Makes AI Systems Powerful
**Subtitle:** How agentic systems actually work, and why the model is the least interesting part

**Venue:** Research AI Enablement Meetup, 2026-07-30
**Speaker:** Quentin Tallon — computational biology / cryo-electron tomography, Scripps Research
**Length:** 30–45 minute slot. The script measures **42 minutes** at 150 wpm. Slides marked
`[CUT-TO-30]` drop it to ~38; a further set of marked trims in the speaker notes reaches ~33.

**Audience:** research scientists and research-software people. Technically strong, but mostly
non-specialists in AI. Many of them think of LLMs either as a black box or as "the model", and
have not thought about the scaffolding around it. Several will be skeptical that any of this
produces real scientific work. Assume they will fact-check the timeline and will type the
commands into a terminal within minutes.

**The abstract I submitted:**

> Large language models have evolved from simple chatbots into powerful agentic systems, but
> many researchers still see them as mysterious black boxes or focus exclusively on the
> underlying models. In this talk, I will present a practical framework for understanding
> modern AI systems, covering their evolution, the architectural layers that make them
> effective, and why context engineering, tools, and orchestration have become more important
> than the model itself. Drawing from my own work applying these systems to computational
> biology and AI research, I will showcase how agentic workflows have accelerated scientific
> software development, literature exploration, and research planning.

## The one argument

Every slide serves this: **the model is one layer of nine. The other eight are yours to
design, and they are why two people get very different results from the same model.**

The talk earns that claim three times — historically (the field itself pivoted from "better
prompts" to "better environments" in 2024), structurally (a nine-layer taxonomy, each layer
grounded in a real config file), and empirically (four projects on my own machine).

## Structure — 36 slides in six blocks

| Block | Slides | Minutes | Job in the argument |
|---|---|---|---|
| 1 — Framing | 1–3 | 5 | Name the wrong mental model, state the thesis |
| 2 — How we got here | 4–10 | 8 | The field's own pivot from prompts to environments |
| 3 — The nine layers | 11–19 | 10 | The core framework, grounded in real files |
| 4 — How to set it up | 20–24 | 6 | What to actually do on Monday |
| 5 — What it actually did | 25–32 | 9 | Receipts from four real projects |
| 6 — Where it breaks, and close | 33–36 | 5 | Honest limits, then the thesis restated |

Two recurring visual motifs carry the deck and must stay visually identical across blocks:

1. **The master timeline** — five eras on one rail, one lit per slide (block 2).
2. **The nine-layer stack** — nine stacked bars, bottom to top, with one family lit per slide
   (block 3, and echoed on the closing slide).

## What is fixed and what is yours

This is the most important section of this prompt. Three tiers.

**Tier 1 — the content is fixed, the visual treatment is entirely yours.** All 37 diagrams.
**Redraw every one of them in whatever visual language you choose.** Each block file carries the
full content spec for its own figures at the bottom: what each must communicate, its exact text,
and the structural properties that carry meaning. I am deliberately **not** sending you renders of
my own versions — I do not want my drafts anchoring your style. I have them on disk as a fallback
if a particular figure proves hard to get right, and I will send one only if I need to.

Two constraints survive any restyling, because they are meaning rather than decoration:

- Strings marked **VERBATIM** in the block files are quoted from real files, real error
  messages, or official documentation. Reproduce them character for character. Do not fix
  spelling, expand abbreviations, or tidy syntax. The credibility of this talk rests on them.
- Properties marked **STRUCTURAL** must hold. Most importantly: the master timeline and the
  nine-layer stack must be **geometrically identical** across their slides, with only the
  highlighted element changing. That constancy is the pedagogy — the room learns the shape once
  and then watches the lit band move.

**Tier 2 — use exactly as supplied, do not redraw.** Five files (omitted from this repository):
four captures of real software running on my machine and a render of a real exported artefact. They
are evidence. You may crop to the content area and scale; do not composite, recolour, reconstruct, or
wrap in device frames, drop shadows or browser-chrome mockups.

**Tier 3 — the system is specified; the execution is yours.** `DESIGN.md`, attached alongside
this file, is the design system: colour tokens with measured contrast ratios, a type scale,
a spacing scale, ten slide archetypes, and rules for the two recurring motifs. **It is the system,
not a starting point** — the palette is sampled from a David Goodsell molecular painting and every
value in it is measured rather than chosen, so please don't substitute your own.

What remains entirely yours is execution, and it is the larger half of the work: composition within
an archetype, the craft of each figure, optical balance, where the eye enters a slide, how a dense
reference table stays readable, what to leave empty. A design system fixes the vocabulary; it does
not write the sentences.

## Design system

**It is in `DESIGN.md`, attached alongside this file.** Format is 16:9 at 2560×1440 on a
pale ground. Do not re-derive the palette, the type scale, or the archetypes from this file — read
them there.

Three things from it are worth repeating because they are the most common ways this deck could go
wrong:

- **Pigments have three tiers and the tier is the rule.** `.ink` for text, `.line` for strokes
  ≥2px, `.fill` for area fills only. The sampled pigments measure as low as 1.20:1 against the
  page, so a `.fill` value used as text is invisible from the back of the room. The table in
  `DESIGN.md` § 2 gives every value with its measured ratio.
- **Cyan means "this is the lit element" and nothing else.** It carries the highlight on the
  timeline, the stack, and the roadmap strip. Using it decoratively anywhere breaks the one signal
  the deck depends on.
- **One shadow token exists and it is reserved** for the five real screenshots and renders. Not
  for cards, not for code blocks, not for diagrams.

**Editorial rules** (these are mine, not the design system's):

- One idea per slide. Never more than five bullets. Prefer three.
- Every file path, command and config key is monospace and quoted **verbatim**. The credibility of
  this talk rests on those being real; do not tidy, shorten, or prettify them.
- No stock imagery, no gradients-as-decoration, no icons standing in for ideas, no "AI brain"
  visuals. Ever.
- No slide numbers on section dividers; small unobtrusive numbers elsewhere.
- **Speaker prose stays off the slides.** I maintain that separately in `SPEAKER_NOTES.md`. If a
  slide looks empty, that is correct — I am talking over it.

**Progress indicator:** a five-station strip, specified in each block file under `roadmap`. Six
variants: none lit for slide 3, then station *N* lit as the divider before each of blocks 2–6. Keep
the rail geometry identical across all six so the lit station appears to advance.

## What I will paste next, in order

After this message come six files, one per block, each **self-contained**: slide copy, plus the
full content spec for that block's figures at the bottom. You will not need anything from a block you have not seen yet.

```
01_intro.md              slides 1–3     + 2 images
02_history.md            slides 4–10    no images
03_taxonomy.md           slides 11–19   no images
04_recommendations.md    slides 20–24   no images
05_success_stories.md    slides 25–32   + 5 screenshots
06_limits_and_close.md   slides 33–36   no images
```

Only two of the six come with images. Everything else you draw. Build each block when I paste it,
show me the slides, and wait for the next one — do not work ahead.

## What to do right now — and only this

**Do not build the deck yet.** I want to see the system applied to a few slides before we commit to
thirty-six of them.

1. Build **three slides** that exercise the system's range:
   - the **title slide** (`{slide.title}`),
   - one **`{slide.figure-plus-copy}`** — invent a placeholder figure, I only need the layout,
   - one **`{slide.code}`** carrying a monospace block.
2. In one line each, tell me: how you will render the **nine-bar stack with one band lit** (it
   appears on seven slides and will dominate the deck's character), and how you will place a
   **dark screenshot on the pale ground** (three of my five captures are dark UIs).
3. If anything in `DESIGN.md` is ambiguous or fights itself, say so now rather than working around
   it — I would rather fix the system than accumulate exceptions.
4. **Then stop.** I will confirm, then paste the six block files one at a time.

For the title slide: *Beyond the Model — What Really Makes AI Systems Powerful*, Quentin Tallon,
Scripps Research, 30 July 2026. I will supply a molecular illustration to sit behind it as a
low-contrast background field, plus a small lab mark — assume both exist and lay out for them.
(Both images are omitted from this repository.)
