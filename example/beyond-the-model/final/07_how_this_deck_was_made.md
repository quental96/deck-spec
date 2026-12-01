# Block 7 — How this deck was made (slides 34a, 34, 35, 36, 37, 41:45 → close)

The coda, and the only part of the talk that was not planned. It exists because the story of how the
deck got rebuilt turned out to be the best available demonstration of the thing the talk argues.

Off the roadmap: this block has no station of its own. Its divider lights all five stations and says
`and one more thing` instead.

Images used in this block: none in this repository. The delivered slide 34 used a third-party comic, `meme.jpg`, which is **omitted** here (see slide 34).

> **Figure convention.** `FIGURE:` means *this figure is built natively in HTML/CSS on the delivered
> slide*. `IMAGE:` means *a raster file from `assets/`, placed as-is*.
>
> **Retrieval note.** `Beyond the Model.dc.html` is larger than the 256 KiB that
> `DesignSync.get_file` will return, and the cut lands inside slide 36. Slide 36's first three bars
> below are verbatim from the deck; its remaining six bars are reconstructed from its own speaker
> notes and are marked. Slide 37 could not be retrieved at all and is marked pending. See
> `README.md` → "The one gap in this package".

---

## Slide 34a — Coda divider

`data-label: 34a and one more thing` · `data-screen-label: 34a`

**Layout:** divider archetype on the `#DCD0DF` band ground — but with **no station number**. The
section title alone at `left: 128px; top: 455px`, vertically centred where the number and title
normally sit together. Roadmap rail at `top: 940px`.

```
and one more thing
```

**FIGURE:** `roadmap` with **all five stations lit**. Every circle is `#8BCED8` with an ink number, and
every label is ink at weight 600.

**STRUCTURAL:** there is **no sixth station**. The five sections are shown complete and this block sits
outside them — `cleanup/CLEANUP.md` §6.1 forbids extending the rail, and the delivered slide honours
it. The absent oversized number is the other half of that: every other divider opens with `01`–`05`,
and this one deliberately has nothing to open with.

**Speaker notes (as delivered):**

> To finish this talk, a little extra unplanned slides I decided to add this morning. I'm sure most of you can tell, these slides were made with Claude Design, and this is actually my first experiment with it.

---

## Slide 34 — The accident

`data-label: 34 The accident` · `data-screen-label: 34`

**Layout:** the least furnished slide in the deck. One image, right of centre at
`left: 912px; top: 96px`, `735 × 1000`, `object-fit: contain`, no border and no radius. Two centred
lines across the frame at `top: 1150px`. No headline, no subtitle, no figure.

**IMAGE:** `meme.jpg` — **omitted from this repository** (a third-party comic, so not redistributed
here). In the delivered deck: a three-panel comic of a cyclist putting a stick through their own front
wheel. Empty `alt`: it is decorative and the caption carries the meaning. The slide works with any image
of the same joke, or with none.

**Content** — centred, a 44px line over a 32px muted line:

```
Tuesday evening, I put a stick through my own front wheel.
Broken laptop. First draft of this deck: gone.
```

**STRUCTURAL:** this is the only comic slide in the deck, and it must not pre-empt the payoff. It
states the loss and nothing else — no lesson, no reassurance, no forward reference. The recovery is
the next slide's job. `cleanup/CLEANUP.md` §6.2.

> §6.2 specified a photograph of a stick through a bicycle wheel. What shipped is the well-known
> three-panel cartoon instead. Same joke, less staging. See `CHANGES.md`.

**Speaker notes (as delivered):**

> Tuesday afternoon, riding home, I had a bike accident.
> I am fine but my laptop is not fine.
> What was on it was the first version of this deck. I had initially planned to use Claude Design to draft, and then manually edit every slide and add figures/tables.

---

## Slide 35 — The rebuild

`data-label: 35 The rebuild` · `data-screen-label: 35`

**Layout:** headline block top-left; a one-line timeline at `top: 290px`; a four-stage chain at
`top: 400px` in a `560px 72px 560px 72px 620px 72px 348px` grid, `align-items: start`; a two-line gold
band at `bottom: 176px`.

**Headline:** Rebuilt yesterday afternoon
**Subtitle:** Because it was never a deck. It was markdown in a project folder.

**Content** — the timeline, alternating ink names and muted states with muted arrows between:

```
Tue evening  draft destroyed  →  Wed afternoon  rebuilt  →  Thu  this talk
```

**FIGURE:** `deck_pipeline` — the four-stage chain. Stages 1, 2 and 4 are hairline-bordered boxes;
stage 3 is filled `#F2EDF4` with a 6px ink left rule, because it is the stage the argument turns on.
Connectors are a 32px rule ending in a 44px `›`, offset `margin-top: 56px` so they meet the stage
headings rather than the box centres.

```
1 · The speaker's notes                 Notion
                                      the history document
                                      the taxonomy document
                                      the CLI guide
                                      the meetup ideas page
      ›
2 · An agent in a terminal          Claude Code, in this project folder
                                      reads the Notion pages directly
                                      re-derives every number from git and the filesystem, not from memory
                                      renders 37 diagrams from one script
                                      renders the printed object in Blender
      ›
3 · Seven markdown files            a design system
                                    a brief
                                    six content blocks
                                    a speaker script
                                    a sources file
      ›
4 · A design tool in a browser      claude.ai/design
                                      one block per message
                                      the slides you are looking at
```

**STRUCTURAL:** stage 3 is the marked one and its items are set at 32px in ink, one step larger than
the 26px muted detail lines in the other three stages. The markdown files are the middle of the chain
and the reason the chain could be re-run. `claude.ai/design` in stage 4 is the only mono string on the
slide.

Bottom line, gold band, a 44px line over a 26px muted line:

```
The draft was gone. The inputs were not.
Nothing in that chain is a proprietary file format. That is why one afternoon was enough.
```

**Do not frame this as a backup story.** The point is not that there was a copy somewhere. The point is
that the *inputs* were plain text in a folder and the process that turned them into a deck could
simply be run again. `cleanup/CLEANUP.md` §6.3.

**Speaker notes (as delivered):**

> What was lost and what was not. The draft was gone, but what still existed was everything the draft had been made from. The speaker's own notes in Notion. The projects that every number in this talk was measured from. And a way of working that could simply be run again.
> So Wednesday afternoon was enough. Read the notes back out of Notion. Re-derive every figure from the projects themselves rather than from memory. Re-render the diagrams from the one script that draws them. Re-run the applications for the screenshots. Then hand the result to a design tool, one section at a time.

---

## Slide 36 — All nine

`data-label: 36 All nine` · `data-screen-label: 36`

**Layout:** the nine-bar stack, callback. Headline block top-left; the stack at `left: 128px; top: 300px`
in a 1320px column, exactly the geometry of slides 11–17.

**Headline:** This talk used all nine
**Subtitle:** Which is the only reason it exists

**FIGURE:** the nine-bar stack with **all nine bars lit** and **all five family labels promoted** —
every family bar 6px wide with an ink label, every layer bar `#8BCED8` with a 6px `#1E646E` left rule
and its name at weight 600. Specced in `03_taxonomy.md` → "The nine-bar stack".

**STRUCTURAL:** identical geometry to slides 11–17, all nine lit. The bars carry a *role in making the
deck* in place of the gloss they carry earlier. `cleanup/CLEANUP.md` §6.4.

**Content** — the nine annotations, top to bottom. The first three are verbatim from the deck:

```
Research         this talk
Orchestration    seven blocks, built one message at a time
Interface        a terminal for the content, a browser for the slides
```

<!-- UNVERIFIED: the six lines below are reconstructed from this slide's own speaker notes.
     The deck's own strings could not be retrieved — DesignSync.get_file truncates at 256 KiB
     and the cut falls in the middle of the Skill bar. Expect small wording differences: the
     Orchestration bar reads "seven blocks, BUILT one message at a time" on the slide where the
     notes say "seven blocks, one message at a time", so the notes are close but not identical.
     Replace this block with the deck's strings when the tail is available. -->

```
Skill            plan before writing, one template for six blocks
Tool             Notion, git, the filesystem, Blender
Governance       plan mode first, and every number re-derived rather than recalled
Knowledge        the speaker's own notes, read directly
Token            split into blocks so no single step carried the whole deck
Runtime          one model choice, made once, in one config file
```

Bottom line — **UNVERIFIED**, from the notes and from `cleanup/CLEANUP.md` §6.4:

```
The model was one line of that list.
```

**Speaker notes (as delivered):**

> Research: this talk. Orchestration: seven blocks, one message at a time. Interface: a terminal for the content, a browser for the slides. Skill: plan before writing, one template for six blocks. Tool: Notion, git, the filesystem, Blender. Governance: plan mode first, and every number re-derived rather than recalled. Knowledge: the speaker's own notes, read directly. Token: split into blocks so no single step carried the whole deck. Runtime: one model choice, made once, in one config file.
>
> And again: THE MODEL WAS ONE LINE OF THAT LIST.

---

## Slide 37 — Close

`data-label:` *(not retrieved)* · `data-screen-label: 37`

<!-- PENDING: this slide was not retrievable. DesignSync.get_file returns at most 256 KiB and the
     deck exceeds it; the response was truncated inside slide 36, so slide 37 is absent from the
     copy this package was transcribed from. Nothing below is confirmed against the delivered
     slide. Replace this entire entry once the tail of `Beyond the Model.dc.html` is available. -->

**PENDING** — not retrieved from the deck. See `README.md` → "The one gap in this package".

The specification this slide was built from, carried forward from
`../initial/06_limits_and_close.md` *(not carried into this repository)* → `## close_thesis — slide 36`, is below. Treat it as the intent,
not as the delivered text.

**Headline:** none — the type is the slide.

**FIGURE:** `close_thesis` — text only, centred, no diagram.

```
The model is a component.
The layers are the system.

Write the rules down where the agent reads them.
Build the interface before you blame the prompt.
Let something with no edit access grade the work.
Keep a planning level that contains no code.

Everything on these slides is a markdown file. That is the whole trick.
```

**STRUCTURAL:** the only slide where the thesis appears as plain large text. It is implied from slide 2
and spoken throughout; here it is finally written down. It gets the most space of any slide in the deck.

Hold this slide through questions.

> One thing to check when the tail is retrieved: the third imperative,
> *Let something with no edit access grade the work*, is the surviving trace of the deleted
> `arbiter_loop` slide (see `06_limits.md`). `cleanup/CLEANUP.md` §5.1 kept the idea in speech and
> §6.5 said the close was unchanged, so it should still be here — but it is worth confirming rather
> than assuming.

---

## Block style notes

- The coda is three new slides plus the unchanged close. It is **not** cut-eligible: it is the
  demonstration, not an aside. `cleanup/CLEANUP.md` §9.
- The rhythm is loss → recovery → why → thesis. Slide 34 must land as a loss with no consolation, or
  slide 35 has nothing to recover from.
- Slide 36 reuses a figure the room has already seen seven times, unchanged except that everything is
  lit. That recognition is the whole effect; redrawing or re-proportioning it destroys it.
- The close is last and stays last. `cleanup/CLEANUP.md` §6.5.

---

# Figure specs as built

## How to read this file

- **STRUCTURAL** — a layout property that carries meaning. Restyle freely, preserve the property.
- **UNVERIFIED** / **PENDING** — reconstructed or missing, per the retrieval note at the top of this
  file. Everything not so marked is verbatim from the delivered deck.

## `roadmap`, all five lit — slide 34a

The rail from `01_intro.md`, with every station in its lit state and the oversized station number
omitted. **STRUCTURAL:** five stations, five lit, no sixth.

## `deck_pipeline` — slide 35

**Must communicate:** a four-stage chain from the speaker's own notes to the slides on screen, with the
markdown in the middle as the load-bearing stage.

A seven-column grid — four stage columns of `560px`, `560px`, `620px` and `348px` alternating with
three `72px` connector columns — `align-items: start`. Stages 1, 2 and 4: hairline-bordered, 32px
padding, 20px internal gap, a 20px uppercase muted step label, a 32px weight-600 ink name, then 26px
muted detail lines in a 12px-gap column. Stage 3: `#F2EDF4` fill, 6px `#1A1618` left rule, no name
line, and its five items at 32px in ink.

Connectors: a 32px 2px rule followed by a 44px `›` at `line-height: 0.6`, the whole group offset
`margin-top: 56px`.

**STRUCTURAL:** four stages and three connectors, all pointing one way. The chain is a chain — no
branches, no return arrows. The only marked stage is the third.

## The nine-bar stack, all nine lit — slide 36

Specced in `03_taxonomy.md` → "The nine-bar stack — slides 11–17, and slide 36". Same 1320px container
at `left: 128px; top: 300px`, same 264px family rail, same 1032px bar column, same 96px bars with 8px
gaps. Lit state on every bar and every family label.

## `close_thesis` — slide 37

**PENDING.** See the slide entry above.

---
