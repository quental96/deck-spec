# Block 1 — Framing (slides 1–3, 0:00 → 4:45)

The "Beyond the Model" deck **as delivered** on 2026-07-30. This block's job: name the mental
model the room is probably holding, replace it, and promise the shape of the next 40 minutes.

Images used in this block: none in this repository. The delivered slide 1 used one decorative painting, `title-background.png`, which is **omitted** here (see below).

> **Figure convention.** This package is a transcription of the deck that exists, not a brief for
> one that does not. `FIGURE:` means *this figure is built natively in HTML/CSS on the delivered
> slide* — its construction is described at the bottom of this file, under "Figure specs as built".
> `IMAGE:` and `SCREENSHOT:` mean *a raster file from `assets/`, placed as-is*. None of the 37
> pre-rendered PNGs in `../initial/assets/` are used by the delivered deck. This file is
> self-contained: everything for these slides is here.

---

## Slide 1 — Title

`data-label: 01 Title` · `data-screen-label: 01`

**Layout:** full-bleed. Molecular illustration lightened to a background field, top-right. Title
block lower-left, `left: 128px; bottom: 128px`, capped at 2100px. Lab mark small, bottom-right, at
40% opacity. The section is the only one with `overflow: hidden`.

A 208 × 4px accent rule in `#E363A9` sits directly above the title.

**Headline** (128px / 700, three explicit line breaks):

```
Beyond the Model
What Really Makes
AI Systems Powerful
```

**Content** (32px, the first line in ink, the rest muted):

```
Quentin Tallon
Scripps Research · computational biology & cryo-electron tomography
Research AI Enablement Meetup · 30 July 2026
```

**IMAGE:** `title-background.png` — **omitted from this repository** (a decorative scientific
painting from the speaker's field, used as texture on the delivered title slide). Spec as delivered:
`1360 × 1360`, `object-fit: contain`, `top: 40px; right: 64px`, `opacity: 0.16`,
`filter: saturate(0.55)`. Use any image of your own that reads as texture. **STRUCTURAL:** it is *lightened* into the pale ground,
not darkened over it. It reads as texture, never as a subject.

Bottom-right mark: a 2 × 34px ink bar beside the words `Scripps Research`, set 26px / 600 uppercase
with `letter-spacing: 1.2px`, the whole group at `opacity: 0.4`.

> Note: `lab_logo_text.png` was specced for this corner in `../initial/01_intro.md` *(not carried into this repository)* and is **not**
> used. The delivered slide sets the mark typographically instead.

**Speaker notes (as delivered):**

> 0:00–0:50
>
> Hi everyone, I'm Quentin Tallon — I've been working in computational biology and cryo-electron tomography here at Scripps for a little over a year now.
>
> My background is deep learning, but most of my work has been applied AI research, and so naturally, I'm very interested by this new agentic AI field. And so this talk is going to dive into what lies beyond the model in these new systems, and how you can utilize that to really boost their performance.

---

## Slide 2 — Two mental models

`data-label: 02 Two mental models` · `data-screen-label: 02`

**Layout:** headline block, then a two-column grid of `1112px 1112px` with an 80px gutter, columns
stretched to equal height. Left panel is a hairline-bordered box; right panel carries a 3px cyan
top rule and no border, and its padding is asymmetric (`48px 48px 48px 0`) so the bars run to the
column edge.

**Headline:** Two mental models
**Subtitle:** Most of us are still holding the one on the left

**FIGURE:** `blackbox_vs_stack` — the whole body of the slide. **Do not add bullets to this slide.**

**Speaker notes (as delivered):**

> 0:50–3:00
>
> I want to start by describing two very different mental models.
>
> On the left: you type something in, something happens in a box you can't see, an answer comes out. Maybe you've learned some tricks about how to phrase the input. But fundamentally the interesting part is inside the box, the box belongs to somebody else, and progress just means waiting for a better box.
> On the right is what is actually running when one of these tools works well for somebody. And this is my interpretation, obviously terminology and concepts are constantly evolving. Nine layers. And the model — the thing all the news is about, the thing with the version number — is the bottom one.
>
> Here is the claim the rest of this talk defends. TWO PEOPLE USING THE EXACT SAME MODEL, ON THE SAME DAY, ON THE SAME PROBLEM, GET WILDLY DIFFERENT RESULTS — AND ESSENTIALLY ALL OF THAT DIFFERENCE LIVES IN THE OTHER EIGHT LAYERS. Not in the prompt. In the layers.
>
> This changes what you should do with your time. The highest-return thing available to you is not tracking model releases. It's building the other adaptable layers you actually control.

---

## Slide 3 — Where we are going

`data-label: 03 Where we are going` · `data-screen-label: 03`

**Layout:** headline block top-left; the roadmap rail pinned low, at `top: 940px`, spanning the
frame. Nothing between them — the empty middle is deliberate.

**Headline:** Where we are going
**Subtitle:** Four ideas and some receipts

**FIGURE:** `roadmap` — five stations, **none lit**.

Station labels:

```
01  How we got here
02  The nine layers
03  How to set it up
04  What it actually did
05  Where it breaks
```

No additional text on this slide.

**Speaker notes (as delivered):**

> 3:00–4:45
>
> Five parts.
>
> First, a little bit of history.
> Second, the framework itself: those nine layers, grouped into four families.
> Third, what to actually do. Four concrete suggestions.
> Fourth, outputs. A couple projects from my own work, with real results.
> And fifth, where it breaks.
>
> Let's start with how we got here.

---

## Block style notes

- Slides 2 and 3 carry no body copy beyond the figure. The narration does that work.
- Slide 1's molecular illustration reads as texture. On the pale ground it is lightened and
  desaturated, not darkened — the opposite of what `../initial/01_intro.md` *(not carried into this repository)* asked for.
- The thesis sentence — *"The model is one layer of nine"* — appears in this block **only** as the
  caption inside slide 2's right panel. It is spoken aloud here and returns as slide-length text at
  the end of the deck.
- The subtitle says "Four ideas" while the rail shows five stations. Delivered as-is; it is spoken
  as "five parts".

---

# Figure specs as built

Both figures in this block are HTML/CSS on the slide. Colour values are the literal ones in the
deck; the tokens they correspond to are in `DESIGN.md`.

## How to read this file

- **VERBATIM** — quoted from a real file, a real error message, or official documentation.
  Reproduced character for character in the deck. Do not fix spelling, expand abbreviations, or
  tidy syntax. These are the credibility of the talk.
- **STRUCTURAL** — a layout property that carries meaning. Restyle freely, preserve the property.
- Everything else follows `DESIGN.md`.
- **Lit vs dimmed on a pale ground is not what you would guess.** Lit = the hue's fill
  (`#8BCED8` for cyan) with an ink label. Dimmed = page ground `#FAF8FB` with a `#D8CEDC` hairline
  and a `#5C5560` label — *lighter and lower-contrast, not darker*. Dimmed stays legible: the room
  has to see the whole shape to see which part is highlighted.

## `blackbox_vs_stack` — slide 2

**Must communicate:** the naive mental model versus the real one, side by side, with the real one
visibly more structured.

Left panel, labelled `The black box` (20px uppercase, `letter-spacing: 1.6px`, muted):

- a mono `prompt` chip on `#F2EDF4` → a 44px muted `→` → a 300 × 240px `#DCD0DF` box, radius 12px,
  containing only a 76px `?` → a second `→` → a mono `answer` chip
- Caption, muted, `margin-top: auto`: *Everything interesting is inside the model. Progress means
  waiting for a better model.*

Right panel, labelled `The actual system`: nine stacked 76px bars, 8px gaps, each on `#F2EDF4` with
a `#D8CEDC` hairline and a 6px left border in its family colour. Top to bottom:

```
Research        #A76EAC
Orchestration   #1A1618
Interface       #1A1618
Skill           #4796D0
Tool            #4796D0
Governance      #6A9D59
Knowledge       #6A9D59
Token           #5C5560
Runtime         #1A1618      ← labelled "the model", right-aligned in the bar
```

**STRUCTURAL:** `Runtime` is at the **bottom**, is the only bar set at weight 600, and is the one
visually marked as "the model". That inversion — the famous thing being the foundation rather than
the summit — is the joke the slide is making.

**Research is present.** The eight-bar/nine-bar contradiction flagged in `cleanup/CLEANUP.md` §1.4
is fixed here: nine bars, nine labels.

Caption, ink, `margin-top: auto`: *The model is one layer of nine. The other eight are yours to
design — and they are why two people get very different results from the same model.*

## `roadmap` — slide 3, and the six section dividers

Five stations on a 2px muted rail. Each station is a 104px circle with a mono 28px number, a 32px
label centred underneath capped at 340px, and a 32px gap between them. The rail is drawn behind the
circles, inset `left: 232px; right: 232px` so it stops short of the outer two stations.

```
01  How we got here
02  The nine layers
03  How to set it up
04  What it actually did
05  Where it breaks
```

**STRUCTURAL:** the rail geometry is byte-identical everywhere it appears, so the lit station
appears to advance. Seven placements in the delivered deck:

| Placement | Lit |
|---|---|
| slide 3 | none |
| slide 4a | 01 |
| slide 11a | 02 |
| slide 19a | 03 |
| slide 24a | 04 |
| slide 32a | 05 |
| slide 34a | **all five** |

Lit = `#8BCED8` circle with an ink number and a weight-600 ink label. Dimmed = `#FAF8FB` circle,
`#D8CEDC` hairline, muted number and weight-400 muted label. There is no sixth station: the coda
divider lights all five and says `and one more thing` instead, per `cleanup/CLEANUP.md` §6.1.

---
