# DESIGN.md — "Beyond the Model", as built

```yaml
version: 1.1-as-built
name: Goodsell Light
description: >
  The design system of the delivered deck, transcribed from
  `Beyond the Model.dc.html` rather than specified ahead of it. Version 1.0 is
  `../initial/DESIGN.md` *(not carried into this repository)* and was frozen by `cleanup/CLEANUP.md` §8; this file
  records what the build actually did with it, including where it departed.
canvas: 2560x1440
token_roots: [colors, type, space, radius, elevation, slide]
```

**Read `../initial/DESIGN.md` *(not carried into this repository)* first if you want the reasoning.** It explains why the palette is
measured rather than chosen, why the tier system exists, and why contrast is the binding constraint.
None of that is repeated here. This file is the inventory: every literal value the delivered deck
uses, and a diff at the end naming the eight places the build and the spec disagree.

Every value below is a real value taken from the deck. Where the deck uses something the spec does
not name, it is marked **new**.

---

## 1. Colors

### Ground ramp — all six used, all as specified

| Token | Value | Where it appears | Occurrences |
|---|---|---|---|
| `{colors.page}` | `#FAF8FB` | 37 of 43 slide grounds; dimmed bars; unfilled panels | 142 |
| `{colors.surface}` | `#F2EDF4` | code strips, chips, cards, marked table rows | 80 |
| `{colors.band}` | `#DCD0DF` | 6 divider grounds; the black-box `?` box; all five context-budget bands | 12 |
| `{colors.hairline}` | `#D8CEDC` | 1px borders, table row rules, dimmed left edges | 210 |
| `{colors.ink}` | `#1A1618` | primary text; Coordination-family rules | 354 |
| `{colors.muted}` | `#5C5560` | subtitles, captions, footnotes, Substrate-family rules | 506 |

`{colors.muted}` is the most-used value in the deck and `{colors.hairline}` the third. That ratio —
muted text and hairline rules outnumbering every accent combined — is what makes it read as paper.

### Pigment tiers actually used

Thirteen of the twenty-one specified tiers appear. The rest were never needed.

| Hue | Used | Value | Job in the deck |
|---|---|---|---|
| cyan | `.ink` | `#1E646E` | 6px left rule on every lit bar; 3px top rule on every argued-for panel; the leverage bracket |
| cyan | `.fill` | `#8BCED8` | the lit state: stack bars, era chips, roadmap stations |
| blue | `.ink` | `#1E5F90` | 3px rules on Action-family and additive-browser code strips; the ACI right-hand transcript |
| blue | `.line` | `#4796D0` | Action-family bar edges and rail |
| green | `.ink` | `#416536` | the `AGENTS.md` code strip rule |
| green | `.line` | `#6A9D59` | Context-family bar edges and rail; the one `safe` row on slide 33 |
| gold | `.ink` | `#665C00` | 3px rule and label on every gold band |
| gold | `.fill` | `#F6E75F` | every "problem it opened" callout, every payoff band, the protected-paths block |
| violet | `.ink` | `#7F4784` | the Research family rail when lit |
| violet | `.line` | `#A76EAC` | the Research family rail and bar edge when not |
| rust | `.ink` | `#90453C` | failure: the out-of-scope barrier, the ACI left transcript, slide 31 card 1, slide 33's three failures |
| rust | `.line` | `#A05249` | slide 31, card 4 |
| magenta | `.line` | `#E363A9` | the 4px title rule — once. Also the `showGuides` overlay, which never renders in a talk |

**Never used:** `#369DAD` (cyan `.line`), `#67A6D5` (blue `.fill`), `#6C9E5C` (green `.fill`),
`#A09105` (gold `.line`), `#A66FAB` (violet `.fill`), `#9E544B` (rust `.fill`), `#AE1769`
(magenta `.ink`), `#E373B0` (magenta `.fill`).

The pattern is consistent: for the family hues the build wanted an `.ink` rule and a `.line` edge, and
never an area fill. Only cyan and gold are used as fills, and those are the two hues whose whole job
is to fill something.

### New values

| Value | **new** | Where | Why |
|---|---|---|---|
| `#954B42` | yes | slide 31, card 2 left rule | |
| `#9B4F46` | yes | slide 31, card 3 left rule | |

Slide 31's four cards step through `#90453C` → `#954B42` → `#9B4F46` → `#A05249`, from rust `.ink` to
rust `.line` in three even steps. The two intermediates are not in the spec. They are doing real work
— the four cards read as one set rather than four unrelated warnings — but they are the only values in
the deck that were picked rather than measured. If they are ever re-derived, keep the endpoints and
recompute the middle.

### Semantic assignment — held

Every rule in `../initial/DESIGN.md` *(not carried into this repository)* § 2 survived the build:

- **cyan means lit, and nothing else.** Checked across all 43 sections: `#8BCED8` appears only as a
  lit state, `#1E646E` only as a lit rule or the leverage bracket. No decorative cyan anywhere.
- **gold is never text.** `#F6E75F` is always a band ground; `#665C00` only ever a 3px rule or a 20px
  all-caps label outside a band.
- **rust means failure, refusal, withheld.** Five placements, all of them one of those three.
- **green outside the Context family appears exactly once** — the `safe` row on slide 33 — and it is a
  status mark, not a family label, as the spec allows.
- **magenta encodes nothing.** One 4px rule on slide 1. It never returns; see the diff.
- **Substrate and Coordination take neutrals.** Substrate `#5C5560`, Coordination `#1A1618`. No
  seventh or eighth hue was invented.

---

## 2. Typography

### Font stack, as built

```css
font-family: 'Instrument Sans', 'Noto Sans', sans-serif;
font-family: 'JetBrains Mono', monospace;
```

Loaded from Google Fonts in the `<helmet>` block: `Instrument Sans` at 400, 500, 600, 700 plus a 400
italic, and `JetBrains Mono` at 400 and 500. The body sets
`font-variant-ligatures: none` and `font-feature-settings: "calt" 0, "liga" 0` — ligatures and
contextual alternates are off deck-wide, so `->`, `=>` and `!=` render as the characters actually
typed. That matters on slide 21, where `default -> acceptEdits -> plan -> auto` must not become an
arrow glyph.

The italic is loaded and never used. So is `Noto Sans`, in practice.

### Scale — all nine tokens used

| Token | Size | Weights seen | Line height | Tracking | Count |
|---|---|---|---|---|---|
| `{type.display}` | 128 | 700 | 1.02 | −3.0 | 6 |
| `{type.title}` | 76 | 600 | 1.08 | −1.5 | 43 |
| `{type.lead}` | 44 | 400, 600 | 1.34 · 1 · 0.6 | −0.4 | 26 |
| `{type.subtitle}` | 36 | 400 | 1.30 | −0.2 | 39 |
| `{type.body}` | 32 | 400, 600, 700 | 1.45 | 0 | 242 |
| `{type.mono}` | 28 | 400, **500** | 1.50 | 0 | 96 |
| `{type.caption}` | 26 | 400, 600 | 1.40 | 0 | 170 |
| `{type.mono-sm}` | 23 | 400, 600 | 1.50 | 0 | 20 |
| `{type.footnote}` | 20 | 400, 600 | 1.40 | +0.2 / +1.6 | 137 |

**new — `{type.mono}` at weight 500.** Seven occurrences, all marking one row of a set as the
recommended or resulting one: `/model`–`/status` on slide 20, `plan` on slide 21, a file-format name on slide 28.
Medium mono is how the deck says "this row" without adding colour.

**new — `{type.footnote}` at `letter-spacing: 1.6px`.** 96 occurrences, far more than the +0.2
citation tracking. This is the deck's eyebrow: 20px, uppercase, `letter-spacing: 1.6px`, muted. It is
the single most repeated typographic object in the deck and the spec does not name it. It should be
its own token:

```yaml
type.eyebrow: { size: 20, weight: 400, line-height: 1.4, tracking: 1.6, transform: uppercase, color: muted }
```

`{type.lead}` carries two extra line heights: `1` where a 44px `→` sits in a grid cell, and `0.6`
where a 44px `›` is optically centred on a 2px rule. Both are optical corrections on arrow glyphs, not
text settings.

### Headings

One `<h1>` in the deck (slide 1) and 35 `<h2>` (one per content slide). Dividers and the two
image-only slides set their titles as `<div>`, so the document outline is 36 headings for 43 sections.
Worth fixing if this deck is ever exported for accessibility; harmless as projected.

### Principles — one held, one not

**Held: monospace is semantic.** Every mono string in the deck is a real path, command, mode name,
setting key, filename, or quoted output. There is no decorative mono anywhere, and no prose set in it.
The one near-exception is slide 19's rule — *Plan across projects in the second brain. Implement inside
the target project.* — set in mono 28px inside the gold band. That is deliberate: it is quoted as a
rule, not spoken as a sentence.

**Not held: "two sizes per slide, three at most."** Slide 12 uses seven (76 / 36 / 32 / 28 / 26 / 23 /
20). So do slides 13, 14, 15, 21, 28 and 33. See the diff.

**Held: never letterspace lowercase.** All 96 tracked-out labels are `text-transform: uppercase`; the
only other positive tracking is +0.2 on citations and +1.2 on the slide-1 lab mark, both uppercase.

**No italics.** Zero occurrences, despite the italic being loaded.

---

## 3. Layout

### Frame

| Property | As built |
|---|---|
| Canvas | `2560 × 1440` |
| Side margin | `128px` left and right, on every slide without exception |
| Top margin | `96px` — headline blocks all start at `top: 96px` |
| Bottom margin | `96px` — footnotes and slide numbers sit at `bottom: 96px` |
| Guide overlay | `inset: 96px`, 1px dashed `#E363A9`, behind the `showGuides` toggle |
| Content top | figures and tables start at `top: 280`–`400px`; `300px` is the default |
| Bottom band | payoff bands sit at `bottom: 152px` or `bottom: 176px` |

Positioning is absolute throughout — every slide is a set of absolutely-placed blocks inside the
section, not a flow layout. The 12-column grid in `../initial/DESIGN.md` *(not carried into this repository)* § 4 was not used; column
widths are literal pixel values instead, and the recurring ones are:

```
1112px  half-frame panel  (1112 + 80 gutter + 1112 = 2304 = frame width)
1320px  the nine-bar stack container, and the wide column on slides 23 and 33
1032px  the bar column inside the stack
 264px  the family rail
 730px  the era-slide callout column
1400px  the wide column on slides 28 and 33
```

### Spacing

The deck's `gap` values, by frequency:

```
32 (126)  16 (95)  24 (71)  12 (17)  20 (16)  8 (15)  4 (14)  48 (10)
80 (7)  56 (5)  254 (5)  64 (1)  28 (1)  2 (2)
```

The specified scale is `{4, 8, 16, 24, 32, 48, 80, 128}`. **new: 2, 12, 20, 28, 56, 64.** The `2px`
gaps are the context-budget bands and are effectively hairlines. `12` and `20` are the most common
off-scale values, both used inside cards where 16 was too loose and 8 too tight. `56` is the era-rail
column gutter; `254` is the era-slide gutter between the copy column and the callout. `128` never
appears as a `gap` — it is only ever a margin.

### Whitespace

**Held.** Slide 3 is the clearest case: a headline at the top, a rail at `top: 940px`, and nothing at
all between them. Slide 10, slide 18 and slide 32 all leave their lower or middle third empty. Nothing
in the deck is vertically centred to fill a frame.

---

## 4. Elevation

**There are zero `box-shadow` declarations in the deck.**

`{elevation.capture}` — `rgba(26, 22, 24, 0.10) 0 8px 32px`, reserved in
`../initial/DESIGN.md` *(not carried into this repository)* § 5 for the five photographic assets — was **not used**. The captures get
`border-radius: 12px` and a 1px `#D8CEDC` border, and nothing else. See the diff.

Levels 0–2 are used as specified, and the rule against combining 1 and 2 holds: no element in the deck
carries both a `#F2EDF4` fill and a `#D8CEDC` border. Filled blocks take a left rule instead.

Opacity is used three times only: `0.2` on the five divider station numbers, `0.16` on the slide-1
illustration, `0.4` on the slide-1 lab mark. Nothing is dimmed by opacity — dimming is always done
with the tokens, as § 8 of the spec requires.

---

## 5. Shapes

| Token | Value | Count | Use as built |
|---|---|---|---|
| `{radius.pill}` | `9999px` | 60 | roadmap stations, era chips |
| `{radius.sm}` | `4px` | 27 | inline chips, mono tags, repo chips, the status-bar crop |
| `{radius.code}` | `8px` | 2 | two symmetric code chips on slide 13 |
| `{radius.card}` / `{radius.figure}` | `12px` | 6 | the six screenshot placements |
| `{radius.none}` | `0` | — | rules, bands, panels, table cells |

### new — the left-ruled block

The deck's most-repeated shape is not in the spec:

```css
background: #F2EDF4;             /* or #F6E75F for a gold band */
border-left: 3px solid <hue>;    /* 6px where it marks a lit row */
border-radius: 0 8px 8px 0;      /* 0 12px 12px 0 for a full-width band */
padding: 24px;                    /* 32px for bands, 20px 24px for dense strips */
```

25 occurrences of `0 8px 8px 0` and 15 of `0 12px 12px 0`. The square left edge is what makes the rule
read as attached rather than adjacent, and the rule's hue is what codes the block. It should be a
documented component:

```yaml
radius.ruled-block: 0 8px 8px 0
radius.ruled-band:  0 12px 12px 0
```

### Figure geometry

**Held, minus the shadow.** Diagrams sit directly on the page with no frame. The five captures get
12px radius and a hairline border. No device frames, no chrome mockups, no tilt, no perspective, no
reflection.

One documented exception, slide 29: the render (`render.png` in the delivered deck, omitted here) is placed with **no radius and no border**.
It is a transparent-backed render with a baked contact shadow, so it grounds itself; framing it would
make it read as a screenshot.

---

## 6. Slide archetypes as built

Twelve archetypes. The counts below sum to 43 — every retrieved section is one of these, and slide 37
(pending) would be a second `{slide.thesis}`.

| Archetype | Count | Slides |
|---|---|---|
| `{slide.stack-plus-copy}` | 8 | 11, 12, 13, 14, 15, 16, 17, 36 |
| `{slide.divider}` | 6 | 4a, 11a, 19a, 24a, 32a, 34a |
| `{slide.era}` | 5 | 4, 5, 6, 7, 9 |
| `{slide.two-panel}` | 5 | 2, 8, 10, 19, 27 |
| `{slide.screenshot}` | 5 | 25, 26, 28, 29, 29b |
| `{slide.figure-fullbleed}` | 4 | 24, 30, 32, 35 |
| `{slide.table-reference}` | 3 | 18, 20, 21 |
| `{slide.code}` | 2 | 22, 23 |
| `{slide.honest}` | 2 | 31, 33 |
| `{slide.title}` | 1 | 1 |
| `{slide.roadmap}` | 1 | 3 |
| `{slide.thesis}` | 1 | 34 — and 37, pending |

**new — `{slide.era}`, `{slide.stack-plus-copy}` and `{slide.roadmap}`.** v1.0 folded all three into
`{slide.figure-fullbleed}`, but each is a distinct, repeated composition with its own locked geometry;
`{slide.stack-plus-copy}` alone carries eight slides. They belong in § 7 as named archetypes.

`{slide.figure-plus-copy}` as v1.0 defined it — figure on columns 1–7, copy on 9–12 — is what
`{slide.stack-plus-copy}` became once the column grid was dropped for literal pixel widths.

Departures from the § 7 definitions:

**`{slide.title}`** — the illustration is **lightened**, not darkened: `opacity: 0.16` with
`filter: saturate(0.55)`, placed top-right rather than full-bleed. On a pale ground a darkened image
would fight the page. The magenta 4px rule is present, 208px wide. The lab mark is typographic — a 2px
ink bar and the words `Scripps Research` at 40% opacity — not the `lab_logo_text.png` the spec assumed.

**`{slide.divider}`** — as specified, with one addition: the coda divider (34a) has **no station
number** and lights all five stations.

**`{slide.two-panel}`** — the argued-for panel takes a 3px `#1E646E` **top** rule and stays on
`{colors.page}`; the spec said `{colors.surface}` fill plus the top rule. The built version is
quieter and the asymmetry still carries the point. Slide 2's right panel goes further: no border at
all and asymmetric padding (`48px 48px 48px 0`) so the bars run to the column edge.

**`{slide.table-reference}`** — three slides, not one. Header rows are 20px uppercase muted with
`letter-spacing: 1.6px`, row separators `#D8CEDC`, no vertical rules, no zebra striping. Slide 21
reserves a 6px transparent left border on every row so marking a row moves no text — that trick should
be part of the archetype.

**`{slide.thesis}`** — used twice, and the two are opposite: slide 34 is an image with two centred
lines, slide 37 is text alone.

---

## 7. Recurring motifs

### Geometry invariance — held

Three motifs, byte-identical across their placements:

| Motif | Placements | Locked geometry |
|---|---|---|
| the roadmap rail | 7 | `left: 128px; right: 128px; top: 940px`; 104px stations; rail at `top: 51px` inset 232px |
| the era rail | 5 | `top: 300px`; five columns, `column-gap: 56px`; 84px pill chips; rail at `top: 41px` inset 208px |
| the nine-bar stack | 8 | `left: 128px; top: 300px`; 1320 × 928; 264px rail at `left: 0`; 1032px bars at `left: 288px`; 96px bars, 8px gaps |

Only the lit state changes. Nothing moves. Full specs are in `01_intro.md` (roadmap),
`02_history.md` (era rail) and `03_taxonomy.md` (stack).

### Lit, dimmed and neutral — held exactly

| State | Fill | Border | Label | Left rule |
|---|---|---|---|---|
| **Lit** | `#8BCED8` | 1px `#8BCED8` | `#1A1618`, weight 600 | 6px `#1E646E` |
| **Dimmed** | `#FAF8FB` | 1px `#D8CEDC` | `#5C5560`, weight 400 | 6px `#D8CEDC` |
| **Neutral** | `#F2EDF4` | 1px `#D8CEDC` | `#1A1618`, weight 400 | 6px the hue's `.line` |

Dimmed is *lighter* than neutral. This is the inversion most likely to be got wrong on a pale ground
and the build got it right on all eight stack placements and all twelve rail placements.

The family rail has its own two states: dim is a **2px** bar with a muted label, lit is **6px** with an
ink label and the hue's `.ink` rather than its `.line`.

### Bracket treatment — held

Slide 17: the emphasised bracket is 6px `#1E646E`, 824px tall, with an ink label; the de-emphasised
one is 3px `#5C5560`, 96px tall, muted. Span matches the claim — eight layers against one.

### new — the connector

Not in the spec, used on six slides. A 2px muted rule of 32, 40, 80, 96 or 108px ending in a 44px `›`
or `‹` at `line-height: 0.6`. Direction is meaning-bearing every time it appears: `‹` on slide 14
because a skill uses a tool, one-way `›` on slide 27 because additive means nothing flows back, and a
`›`/`‹` pair on slide 19 because dispatch and report-back are two directions.

---

## 8. Diff against version 1.0

Eight places the build and `../initial/DESIGN.md` *(not carried into this repository)* disagree. None of them is a mistake; all of them
should be folded into the spec rather than reverted.

| # | Spec said | Build did | Verdict |
|---|---|---|---|
| 1 | Söhne / Neue Haas Grotesk / GT America, and *not* a system-UI stack | `Instrument Sans` | Fine. Not on the banned list, has the weights, and the ligature kill-switch covers the mono-arrow risk. Update the stack. |
| 2 | Berkeley Mono / Commit Mono first | `JetBrains Mono` — third on the list | Fine, and it has the dotted zero the spec required. |
| 3 | `{elevation.capture}` reserved for the five captures | no shadows at all | **Deliberate and better.** On this ground the hairline plus 12px radius is enough. Delete the token or mark it unused. |
| 4 | slide 1's illustration *darkened* | lightened, `opacity 0.16` + `saturate(0.55)` | Build is right; the spec's own manifest already said "lightened". Fix the spec. |
| 5 | magenta for "the title slide and the closing slide" | title slide only | Check when slide 37 is retrieved. If the close has no magenta, magenta is a one-use value and should say so. |
| 6 | "two sizes per slide, three at most" | seven on slides 12–15, 21, 28, 33 | Spec was unrealistic for a layer slide carrying a diagram, a plain-language line and a demoted config excerpt. Relax it to: *two type sizes per **group**, and no more than two mono sizes per slide.* |
| 7 | spacing scale `{4,8,16,24,32,48,80,128}` | plus 2, 12, 20, 28, 56, 64 | Add 12 and 20 — both are used 15+ times inside cards and are genuinely needed. The others are one-offs; either name them or round them. |
| 8 | radius tokens are symmetric | the left-ruled block `0 8px 8px 0` is the deck's most repeated shape, 40 uses | Add it as a component. This is the biggest gap in v1.0. |

Also worth recording: `#954B42` and `#9B4F46` on slide 31 are the only two colour values in the deck
that were not derived. See § 1.

---

## 9. Known gaps

Unchanged from v1.0, and all still true of the build: no motion spec, no dark variant, no print
values, no categorical chart palette, no icons — the deck uses none — and no localisation or RTL.

Two gaps the build adds:

- **The `sc-if` toggles are undocumented.** The deck carries two: `showSlideNumbers` (default
  `true`, renders a mono 20px muted slide number at `right: 128px; bottom: 96px`) and `showGuides`
  (default `false`, renders the 1px dashed magenta frame at `inset: 96px`). Neither is in v1.0. The
  guide overlay is the only place magenta appears more than once, and it never renders in a talk.
- **Skipped slides have no visual state.** Four slides carry `data-deck-skip` and are simply
  `display: none` when presented. Nothing in the design system distinguishes a cut slide from a live
  one, which is fine for projection but means the rail is the only place the cuts are visible.

---
