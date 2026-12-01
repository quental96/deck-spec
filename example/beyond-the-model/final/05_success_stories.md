# Block 5 — What it actually did (slides 24a, 24–31, 28:45 → 37:45)

> **Scrubbed for this repository.** In the delivered deck this block showed real output from the
> speaker's own research projects. That content is unpublished or private, so here **the shape is
> kept and the content is replaced by marked placeholders** — `[your project here]`,
> `[your number — re-derive it]`. No result, number or screenshot in this file is real, and none
> should be read as one. What stays is the block's *job*, its slide structure, its layouts, its
> figure-spec pattern and its speaker-note pattern, so you can fill it with your own projects.
> The images the delivered block used are omitted; see "Images omitted" at the end.

Station 04 of five, and the receipts. This block's job: show real output from real projects, name the
layer that made each one possible, and then spend a slide on what went wrong. **Without real receipts
the argument of the whole talk is only an opinion** — so this is the block to fill with your own work,
and the one block that must never be filled with invented material.

> **Figure convention.** `FIGURE:` means *this figure is built natively in HTML/CSS on the slide*.
> `SCREENSHOT:` and `IMAGE:` mean *a raster file from `assets/`, placed as-is* — see "Images omitted"
> at the end of this file. **VERBATIM** means the deck reproduces the string character for character;
> in the delivered deck every number on these slides was re-derived from the projects themselves.
> **A `[bracketed]` string is a placeholder: replace it with a value you have re-derived, never with
> one you remember.**

---

## Slide 24a — Section divider, station 04

`data-label: 24a What it actually did` · `data-screen-label: 24a`

**Layout:** divider archetype on the `#DCD0DF` band ground. Roadmap rail at `top: 940px`, station
**04 lit**.

```
04
What it actually did
```

**FIGURE:** `roadmap` with station 04 lit. See `01_intro.md`.

**Speaker notes (as delivered):**

> Now I'll show a couple of examples of my work with agentic systems.

---

## Slide 24 — [project 1: the control layer]

`data-label: 24 [project 1]` · `data-screen-label: 24`

**Layout:** fan-out diagram. Headline block top-left; the diagram at `top: 300px`, 560px tall — hub
card on the left at `top: 130px`, a 160px connector, a 2px vertical spine 506px tall, and seven repo
chips each joined to the spine by an 80px stub. A two-part footer at `top: 940px`.

**Headline:** [name of your planning / control-layer project]
**Subtitle:** [one line that quantifies it, e.g. "N markdown files. Zero lines of code." — re-derive N]

**FIGURE:** `hub_fanout` — the hub card, the spine, and the seven repo chips.

**VERBATIM** — the hub card's four questions, mono 28px in a `#F2EDF4` block with a 3px ink left rule,
under the label `The hub`. In the delivered deck these were the four questions the control layer
exists to answer; they are generic and kept:

```
What matters now?
Why does it matter?
Where should it live?
What is done enough?
```

**VERBATIM** — the seven repo chips, mono 28px, each a `#FAF8FB` chip with a hairline and 4px radius.
**Placeholders:** the names of seven of your own project repositories, one per chip.

```
[repo 1]
[repo 2]
[repo 3]
[repo 4]
[repo 5]
[repo 6]
[repo 7]
```

**VERBATIM** — the status model, mono 28px, ink (generic, kept):

```
specified → in progress → blocked → validated
```

Bottom line — gold block, set in mono 28px (generic, kept):

```
dispatch readiness: can an agent take the next step right now?
```

**STRUCTURAL:** one hub, one spine, seven leaves. The fan-out is what makes "control plane" concrete;
if the chips stack into a list the diagram has become a bullet slide.

**Speaker notes (pattern; the delivered wording is not reproduced):**

> 28:45–30:30
>
> [One sentence on what this control layer is for, and its size — re-derived.]
>
> It exists to answer four questions: what matters now, why does it matter, where should the work live, and what does "done enough" mean. That last one is the one researchers are worst at.
>
> Every active feature carries a DISPATCH READINESS flag. Can an agent take the next meaningful step right now, yes or no? THAT ONE FIELD IS THE DIFFERENCE BETWEEN A WISHLIST AND A QUEUE.

---

## Slide 25 — [project 2: the first screenshot]

`data-label: 25 [project 2]` · `data-screen-label: 25`

**Layout:** single large capture. Headline block top-left; the screenshot at `left: 128px; top: 300px`,
`1707 × 960`, 12px radius and a hairline border; a 26px muted caption directly beneath it at
`top: 1284px`, matched to the image width.

**Headline:** [time taken]. [size of the result — re-derived].
**Subtitle:** [what the tool is, and the fact that you are not a specialist in this kind of tool]

**SCREENSHOT:** `[screenshot 1]` — **omitted from this repository.** In the delivered deck: the first
view of a research data browser the speaker built, on real data. Alt text on the slide:
*[what the screenshot shows]*.

Caption:

```
[One sentence naming what the viewer should look at in the capture.]
```

**Speaker notes (pattern):**

> 30:30–32:15
>
> [Time taken, size of the result.]
>
> [What you are looking at, in two or three sentences, and what it is for.]
>
> I AM NOT A SPECIALIST IN [the field the tool belongs to]. [One concrete thing you have never done by hand.]
>
> That's the point. This is what the eight layers buy you — specifically a written-down spec, a repository rule that protected the maintained code, and a validation step.

---

## Slide 26 — [project 2: the same data, more ways]

`data-label: 26 [project 2, more views]` · `data-screen-label: 26`

**Layout:** two captures side by side at `top: 340px`, `1112 × 626` each, at `left: 128px` and
`left: 1320px`, each with its own caption at `top: 990px`.

**Headline:** [the same data, N ways]
**Subtitle:** [view one] · [view two] · [view three]

**SCREENSHOT:** `[screenshot 2]` — left. **Omitted.** Alt text: *[what it shows]*.
**SCREENSHOT:** `[screenshot 3]` — right. **Omitted.** Alt text: *[what it shows]*.

Captions:

```
[Caption for the left capture.]
[Caption for the right capture — and anything you deliberately withheld from it.]
```

**STRUCTURAL:** in the delivered deck the subtitle named three views but the slide showed two — the
first view was on the previous slide, so the three-way claim spanned slides 25 and 26. If you copy
that pattern, keep the count honest across the pair.

**Speaker notes (pattern):**

> 32:15–33:15
>
> [What the second view lets you judge that the first cannot.]
>
> [What the third view shows — progress, runs, scores — with figures re-derived.]

---

## Slide 27 — [project 2: additive by construction]

`data-label: 27 Additive by construction` · `data-screen-label: 27`

**Layout:** two-panel split at `top: 320px` in a `1fr 200px 1fr` grid, `align-items: stretch`, with a
one-way arrow between them. Left panel has one code block; the right has two.

**Headline:** Why [the new tool] did not break [the maintained pipeline]
**Subtitle:** Additive by construction — it reads, it never writes

**FIGURE:** `additive_arch` — the two panels and the `reads` arrow.

**VERBATIM** — left panel, under `Maintained pipeline`, mono 28px with a 3px `#5C5560` left rule.
**Placeholders:** four things the maintained pipeline owns, in its own words:

```
[its source directory]  — [what it does]
[its manifests]  — [what they record]
[a primary data file]  — [its format]
[a large output file]  — [its size]
```

Chip beneath it: `untouched by [the new tool]`

Panel caption, `margin-top: auto`:

```
No maintained script was modified. [The new tool] imports [what] and reads [what].
```

**Content** — the middle column: the word `reads` above a 108px rule ending in `›`.

**VERBATIM** — right panel, under `The [new tool] (additive)`, blue-ruled. **Placeholders:** the
stack the new tool is built from, each with its re-derived line count where you quote one:

```
[backend]  — [N lines — re-derive]
[frontend]  — [N lines — re-derive]
[2D rendering]  — [what it does]
[3D rendering]  — [what it does]
```

**VERBATIM** — a second block under `The trick that makes it fast`, ink-ruled:

```
[technique 1]
[technique 2]
[a thing it deliberately never opens]
```

**STRUCTURAL:** the arrow is **one-way**, left to right, and there is no return arrow. Additive means
nothing flows back. Adding a second arrowhead would falsify the slide.

**Speaker notes (pattern):**

> 33:15–34:00
>
> Additive by construction.
>
> It imports the maintained source, it reads the maintained manifests, and it MODIFIES NO MAINTAINED SCRIPT. Which means if the new tool is wrong, the pipeline is unaffected, and I can throw the new tool away.
>
> This was written in the repository's AGENTS.md before any of it was built. Governance layer, doing its job.

---

## Slide 28 — [project 3: a tool with real guarantees]

`data-label: 28 [project 3]` · `data-screen-label: 28`

**Layout:** capture plus side column. The GUI screenshot at `left: 128px; top: 280px`, `1400 × 788`;
a caption at `top: 1092px`; then an **enlarged crop of the same screenshot** at `top: 1166px` — an
88px-tall window, `overflow: hidden`, containing the same file scaled to `5266 × 2962` and offset
`top: -2876px` so only the status bar shows. Side column at `left: 1608px; top: 300px`.

**Headline:** [project 3's name]
**Subtitle:** [what it comprises] — [how long it took]

**SCREENSHOT:** `[screenshot 4]` — twice. **Omitted.** Full frame, alt text *[what it shows]*; and
cropped to the status bar, alt text *[the status bar, enlarged]*.

Caption under the full capture:

```
The status bar is the evidence — enlarged below, unretouched.
```

**FIGURE:** `pipeline_strip` — the side column's four-stage strip, under a label naming the
pipeline's input and output. Each stage is a bordered card with a 6px left rule, a mono 28px name and
a 26px muted gloss. The last stage is the marked one: `#F2EDF4` fill, 6px ink left rule, name at
weight 500.

```
[stage 1]   [gloss]
[stage 2]   [gloss]
[stage 3]   [gloss]
[output]    [the guarantee it carries]      ← marked
```

Line beneath the strip:

```
Every export is checked: [the properties you actually check].
```

**VERBATIM** — under the label `Verified on this machine`, ink-ruled, 23px mono, first line muted.
**Placeholders:** paste the real status-bar text the tool printed, character for character:

```
# [what the tool reported, live, on real input]
[input file and its dimensions]
  ->   [output dimensions]
[output counts]
[the verified properties and their values]
```

**STRUCTURAL:** the status-bar crop is the same image file as the full capture, not a retouched
inset. That is what "unretouched" in the caption means, and it is why the crop is built as an
overflow window rather than a second export.

**Speaker notes (pattern):**

> 34:00–35:30
>
> Different kind of project. [One sentence: what it turns into what.]
>
> [What it consists of — and that it was built in one sitting, if it was.]
>
> Look at the status bar, enlarged at the bottom. [THE GUARANTEE YOU COULD NOT HAVE WRITTEN BY HAND.] I could not have written that from scratch in a week. The tests for it exist, they check the property that matters, and they pass.

---

## Slide 29 — [project 3: the render]

`data-label: 29 [project 3, the output]` · `data-screen-label: 29`

**Layout:** near-full-bleed render. Headline only, no subtitle. The render at `left: 230px; top: 280px`,
`2100 × 1000`, `object-fit: cover` with `object-position: bottom`, **no border and no radius** — it
sits on the page as an object, not in a frame. Caption at `top: 1296px`.

**Headline:** From [the input] to [something you can hold or inspect]

**IMAGE:** `[render]` — **omitted.** In the delivered deck: a render of the tool's real exported
artefact, on a transparent background with a contact shadow. Alt text: *[what it shows]*.

Caption:

```
[One sentence: what this artefact is and how it was made.]
```

**STRUCTURAL:** this is the only image in the deck placed without a border or radius. It is a render
on a transparent ground and the contact shadow does the grounding; framing it would make it a
screenshot.

**Speaker notes (pattern):**

> 35:30–36:30
>
> [One or two sentences: the next commit or feature that took the output further.]

---

## Slide 29b — [project 3: the physical or final object]

`data-label: 29b [the final object]` · `data-screen-label: 29b`

**Layout:** photo left, statement right. Photo at `left: 128px; top: 300px`, `1280 × 960`, 12px radius
and a hairline border, caption beneath at `top: 1284px`. Side column at `left: 1560px; top: 300px`.

**Headline:** [one word for the final state]
**Subtitle:** [the same input, in its final form]

**IMAGE:** `[photograph]` — **omitted.** In the delivered deck: a phone photograph of the finished
physical object. Alt text: *[what it shows]*.

Caption:

```
[One sentence describing what the photograph shows.]
```

**Content** — side column, a 44px statement over a 26px muted filename:

```
[a re-derived count], [what was done with it].
[the output filename]
```

**STRUCTURAL:** slide 29 is the render; 29b is the object. The pair is the whole point — the render
could be a mock-up, the photograph cannot. This slide appears in no earlier version of the deck; see
`CHANGES.md`.

**Speaker notes (pattern):**

> 35:30–36:30
>
> This is the [final object] itself.

---

## Slide 30 — The workflow underneath

`data-label: 30 The workflow underneath` · `data-screen-label: 30`

**Layout:** six-stage strip at `top: 340px` — a 2px rail behind six chips in a six-column grid with a
32px gutter, rail inset `left: 176px; right: 176px`. Then a labelled two-column list at `top: 640px`,
and a gold band at `bottom: 176px`.

**Headline:** The workflow underneath all [N] projects
**Subtitle:** Boring, written down, and the reason any of it is reproducible

**FIGURE:** `spec_flow` — the six-stage strip.

**VERBATIM** — the six stages, each a mono 28px chip over a 26px muted gloss. This is the speaker's
own method, not lab data, and is kept:

```
feature.md    what and why
plan.md       how, and what could break
tasks.md      ordered, checkable
implement     in the owning repo
validate      metrics, tests, output
sync          back to the hub
```

**Content** — the sync rule, a 32px line over four mono 28px conditions in two columns:

```
Only sync at a meaningful checkpoint:

status changed                    a branch or PR exists
a blocker appeared or cleared     the outcome changed
```

Bottom line, gold band, 44px:

```
If none of those changed, the hub does not need an update.
```

**STRUCTURAL:** six stages on one rail, and `sync` is the last one. The rule below is stated as four
conditions, not as prose — it is meant to be checkable.

**Speaker notes (pattern):**

> 36:30–37:15
>
> Same boring loop.
>
> ONLY SYNC BACK AT A MEANINGFUL CHECKPOINT.
>
> That one rule is why the control layer stays small. [Your re-derived size, before and after.] Without it, every planning system I've seen fills up with implementation chatter and stops being readable, which means it stops being read.

---

## Slide 31 — What it did not do

`data-label: 31 What it did not do` · `data-screen-label: 31`

**CUT** — marked `data-deck-skip`; not shown in the live delivery. Content retained in full here as a
shape.

**Layout:** a 2 × 2 grid of cards at `top: 340px`, 80px column gap, 48px row gap,
`align-items: stretch`. Each card is `#FAF8FB` with a hairline and a 3px rust left rule, 32px padding.

**Headline:** What it did not do
**Subtitle:** Four things from these same [N] repos, and none of them are the model’s fault

**FIGURE:** `didnt_do` — the four cards.

**Content** — each card is a weight-600 ink claim, a muted detail paragraph, and a rust-coloured
lesson pinned to the card foot with `margin-top: auto`. **Placeholders:** four real failures from
your own projects. The four *kinds* of failure the delivered cards showed are kept as a guide:

```
[Failure 1 — a result that was wrong for a long time without anyone noticing.]
  [What was wrong, with the real before-and-after figures — re-derived.]
  → [The lesson: what the fix was, and why it was not a better model.]

[Failure 2 — the output looked more real than it was.]
  [What accumulated, and what it looked like to a reader.]
  → [The lesson: what you did about it.]

[Failure 3 — the planning layer over-grew too.]
  [What a cleanup pass removed, with the real count.]
  → A control plane is not exempt from the discipline it imposes.

[Failure 4 — it could not verify something about itself.]
  [What the environment could not confirm.]
  → Verification needs a real environment, not a claim in a log.
```

**STRUCTURAL:** the four left rules step through four adjacent rust values —
`#90453C`, `#954B42`, `#9B4F46`, `#A05249` — so the four cards read as one set rather than four
unrelated warnings. All four lesson lines sit on the same baseline because of the `margin-top: auto`.

**Speaker notes (pattern):**

> 37:15–37:45
>
> Four things.
>
> One. [A result that was wrong for a long time — say how long, and give the real before-and-after figure.]
>
> Two. [Something that looked more real than it was, and how you narrowed it back.]
>
> Three. The planning layer wasn't exempt either. [What a cleanup pass deleted.] A control plane is not exempt from the discipline it imposes.
>
> Four. [What it could not confirm about its own work, and what the note said to do.]

---

## Block style notes

- The captures carry these slides. Where a screenshot is on the slide the copy is one headline, one
  subtitle and one caption, and nothing else.
- In the delivered deck every number here was re-derived from git and the filesystem rather than
  recalled. **Do the same for yours.** If any of them is ever edited, re-derive it; do not adjust it to
  fit a line.
- Screenshots are dark applications on a pale page. They get a 12px radius and a `#D8CEDC` hairline
  so the dark rectangle reads as a window rather than a hole. The one exception is slide 29's render,
  which is transparent-backed and gets neither.
- Slide 31 is the honesty slide and is worth overrunning. It was nonetheless the slide cut on the
  day.
- Nothing in this block was revised by `cleanup/CLEANUP.md` — §8 froze the success-stories block. The
  only change is the addition of slide 29b.

---

# Figure specs as built

## How to read this file

- **VERBATIM** — quoted from a real file, a real error message, real tool output, or official
  documentation. Reproduced character for character.
- **STRUCTURAL** — a layout property that carries meaning. Restyle freely, preserve the property.

## `hub_fanout` — slide 24

**Must communicate:** one control plane, seven execution planes, and a rule that decides when
anything travels between them.

Hub card 640px wide at `top: 130px`, `#F2EDF4` with a 3px ink left rule and
`border-radius: 0 12px 12px 0`. A 160px horizontal connector at `left: 640px; top: 279px` meets a 2px
vertical spine at `left: 798px`, 506px tall. Seven chips at `left: 880px`, 80px apart, each with an
80px stub drawn back to the spine at its own vertical centre.

**STRUCTURAL:** the connector meets the spine at the spine's midpoint, and the chips are evenly
spaced around it. The hub is not above the repos; it is beside them.

## `additive_arch` — slide 27

`1fr 200px 1fr` grid, `align-items: stretch`. Both panels `#FAF8FB` with a hairline and 40px padding.
Code blocks are mono 28px with `min-height: 42px` per line, `border-radius: 0 8px 8px 0`, and a 3px
left rule that colour-codes the panel: `#5C5560` for maintained, `#1E5F90` for the additive tool,
`#1A1618` for the performance note.

## `pipeline_strip` — slide 28

Four cards stacked in a 16px-gap column, each `#FAF8FB` with a hairline and a 6px `#5C5560` left rule,
`padding: 16px 24px`, holding a mono 28px name over a 26px muted gloss. The fourth card is marked:
`#F2EDF4` fill, 6px `#1A1618` left rule, name at weight 500.

**STRUCTURAL:** four stages, and only the output stage is marked. The marking is the claim — the
guarantee is on the artefact, not on the process.

## `spec_flow` — slide 30

Six-column grid, `column-gap: 32px`, with a 2px rail behind the chips at `top: 27px`, inset
`left: 176px; right: 176px`. Each column: a `#F2EDF4` chip with a hairline and 4px radius holding mono
28px text, then a centred 26px muted gloss capped at 320px, 20px below it.

## `didnt_do` — slide 31

2 × 2 grid, `column-gap: 80px`, `row-gap: 48px`, `align-items: stretch`. Card colours and structure as
described on the slide entry above.

---

# Images omitted

The delivered block placed six images **as supplied** — captures of real software, a render of a real
exported artefact, and a photograph of a real physical object — because they were evidence, and a
redrawn version would have been a claim rather than evidence. **None of the six is in this
repository**, because they show private or unpublished work. When you build your own block 5, use the
same rule: real captures, placed as-is, never redrawn.

| Slide | What the omitted image was for |
|---|---|
| 25 | The first view of a data browser the speaker built, on real data — a 2D viewer with a ground-truth overlay and a model overlay |
| 26 | The same data in a second view, orbited in 3D |
| 26 | A dashboard of pipeline progress and training runs, with one metric deliberately withheld |
| 28 | A desktop GUI with a real input loaded — used twice, full frame and cropped to the status bar |
| 29 | A render of the exported artefact, transparent background with a contact shadow |
| 29b | A phone photograph of the finished physical object |

The delivered deck also used two images outside this block: a painting on slide 1 and a comic on
slide 34 — see `01_intro.md`, `07_how_this_deck_was_made.md` and `FIGURES.md`.

The delivered package recorded, for the renders and captures, the exact commands that produced each
one; that provenance file is not carried into this repository.
