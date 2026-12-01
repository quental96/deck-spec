# Block 6 — Where it breaks (slides 32a, 32, 33, 37:45 → 41:45)

Station 05 of five. This block's job: say the honest things. Cost and context are engineering
problems you own, and provider safeguards can block legitimate biology in a way that no amount of
better prompting fixes.

No raster images in this block. Every figure is built on the slide.

> **Figure convention.** `FIGURE:` means *this figure is built natively in HTML/CSS on the delivered
> slide*. **VERBATIM** means the deck reproduces the string character for character — on slide 33 that
> includes the API error, in full, unedited. This file is self-contained.

---

## Slide 32a — Section divider, station 05

`data-label: 32a Where it breaks` · `data-screen-label: 32a`

**Layout:** divider archetype on the `#DCD0DF` band ground. Roadmap rail at `top: 940px`, station
**05 lit**.

```
05
Where it breaks
```

**FIGURE:** `roadmap` with station 05 lit. See `01_intro.md`.

**Speaker notes (as delivered):**

> Of course, there are still limits to these systems.

---

## Slide 32 — Cost and context

`data-label: 32 Cost and context` · `data-screen-label: 32`

**Layout:** stacked bar across the frame at `top: 300px`, two advice blocks at `top: 660px` in a
`1112px 1112px` grid, gold band at `bottom: 176px`.

**Headline:** Cost and context are engineering problems
**Subtitle:** Both are yours to manage; neither is the model’s fault

**FIGURE:** `context_budget` — the five-band bar with its labels.

**Content** — a label row with the honesty disclaimer right-aligned opposite it:

```
A context window, honestly accounted          schematic — proportions illustrative, not measured
```

**Content** — the five bands, `flex` weights `26 / 22 / 30 / 14 / 8`, 120px tall, 2px gaps, every band
in `#DCD0DF`. The third band alone carries a 6px ink top rule.

```
~26%   repo files you actually need
~22%   files read ‘just in case’
~30%   tool output nobody re-reads        ← marked
~14%   the conversation
~8%    your instructions
```

**STRUCTURAL:** every band is the same colour. The only marking is a 6px top rule on the largest
band, and its label is the only one at weight 600 and in ink. The disclaimer is *on the slide*, at the
same size as the section label, not hidden in the notes — the numbers are illustrative and the deck
says so out loud. Note the label uses typographic quotes: `‘just in case’`.

**Content** — two advice blocks, plain instructions rather than code:

```
Before you clear the conversation
  Ask for a summary first: the goal, the files changed, the commands run, the test results,
  what is still open, and the exact next step.

Spend the expensive model where it counts
  A small local model for renaming and searching. A frontier model for design decisions
  and real debugging.
```

Bottom line, gold band, 44px:

```
Context rot is real at any window size. A bigger window is not a strategy.
```

**STRUCTURAL:** the two advice blocks are set at 32px in **prose**, not mono. `cleanup/CLEANUP.md`
§5.2 replaced the two code boxes of the first version with plain instructions and kept the bar and the
warning; that is what shipped. The two 3px left rules — ink and blue — are the only thing that codes
them as separate concerns.

**Speaker notes (as delivered):**

> 39:15–40:15
>
> Context. The proportions on that bar are a schematic, not a measurement. The pattern is real though: most of what's in a long session is tool output nobody will read again.
>
> Before you clear the conversation, ASK FOR A SUMMARY FIRST: the goal, the files changed, the commands run, the test results, what is still open, and the exact next step. Otherwise you lose the thread and spend the next ten minutes rebuilding it.
>
> Cost. Spend the expensive model where it counts: a small local model for renaming and searching, a frontier model for design decisions and real debugging. I'll be honest that I have not done a careful cost accounting, and I'd rather say that than give you a made-up number.
>
> CONTEXT ROT IS REAL AT ANY WINDOW SIZE — A BIGGER WINDOW IS NOT A STRATEGY.

---

## Slide 33 — Safeguards

`data-label: 33 Safeguards` · `data-screen-label: 33`

**Layout:** three groups. The verbatim error at `left: 128px; top: 300px`, 1400px wide. The lessons
below it at `top: 700px`, same width. The what-we-tried matrix in the right third at
`left: 1608px; top: 300px`.

**Headline:** The failure mode nobody wants
**Subtitle:** Provider safeguards can flag legitimate biology, and the block is sticky

**FIGURE:** `safeguards` — the error block, the lesson list, and the four-row matrix.

**VERBATIM** — the API error, under the label `What it looks like  (verbatim)` — note the double space
before the parenthesis. Mono **28px**, ink, in a `#F2EDF4` block with a 3px rust left rule. Reproduce
this character for character, including the possessive apostrophe and the line breaks:

```
API Error: Opus 5 (1M context)'s safeguards flagged this message.
Our intentionally broad safeguards allow us to deliver more
capabilities faster, but can sometimes flag legitimate coding,
cybersecurity, and biology tasks.
```

**Content** — under the label `What to actually do`, three 32px items:

```
Keep the request IDs. File them with /feedback — false positives are traceable.
Keep a fallback model. Once triggered, the session is done regardless of content.
Do not assume the fault is your prompt. It cost us a day before we worked that out.
```

**Content** — the matrix, under the label `What we tried`. Four cards, each a 32px ink description over
a mono 28px verdict:

```
original project folder                  not safe               rust rule, rust verdict
filenames scrubbed, contents intact      probably not safe      rust rule, rust verdict
neutral folder, expected to be clean     flagged anyway         rust rule, rust verdict
scripts only, no domain content          safe                   green rule, ink verdict
```

Closing line beneath the matrix:

```
Describing the work in purely mathematical terms bought a few prompts. The more detail, the more likely the flag.
```

**STRUCTURAL:** three of four verdicts are rust and one is green — one row out of four is the only
thing that worked. **`probably not safe` keeps its "probably".** That row was never conclusively
established and the slide does not pretend otherwise. The green row is the only one whose verdict is
set in ink rather than in its rule colour.

**The project is not named.** The notes say *a research project* and the
slide says nothing at all. `cleanup/CLEANUP.md` §5.3 and §8 both hold this; naming it is the speaker's
call, not the deck's.

**Speaker notes (as delivered):**

> 40:15–41:45
>
> Working on a research project, we started getting blocked. Not the model politely declining in conversation — the request rejected at the API, before it reached the model at all. Session over, start a new one.
>
> Here's the actual error, quoted exactly.
>
> So we tried to isolate it. The original project folder: not safe. Filenames scrubbed but contents intact: probably not safe — and I want to be precise, we never established that one conclusively. A neutral folder we fully expected to be clean: flagged anyway. Scripts only, with no domain content: fine. Describing the work in purely mathematical terms bought a few prompts, and then the more mathematical detail we gave, the more likely the flag became.
>
> Three practical lessons, which are the real value of this slide. Keep the request IDs and file them with /feedback — false positives are traceable, and they only get fixed if they're reported. Keep a fallback model, because once it triggers, that session is finished regardless of what you send next. And the big one: DO NOT ASSUME THE FAULT IS YOUR PROMPT. We spent the better part of a day scrubbing filenames and rewriting descriptions on the assumption that we were doing something wrong.

---

## Block style notes

- Two slides, and they are the only two that admit something. Neither hedges: the context bar labels
  itself a schematic and the safeguards slide quotes the error rather than paraphrasing it.
- `roadmap_5` sits on 32a, which opens this block. In the first version the divider was attached to
  the arbiter-loop slide; that slide is gone, so the divider moved, per `cleanup/CLEANUP.md` §5.1.
- Slide 33 of the first version — `arbiter_loop`, stage agents with edit access beside an arbiter
  without — is **deleted**. The idea survives only in speech: *whatever grades the work should not be
  able to do the work.* It is not on a slide in the delivered deck.
- Rust (`#90453C`) means "this went wrong" and appears nowhere else in the deck except slide 31's
  cards, slide 8's left-hand transcript rule, and slide 13's out-of-scope barrier. Green (`#6A9D59`)
  appears here once, on the one row that worked.

---

# Figure specs as built

## How to read this file

- **VERBATIM** — quoted from a real file or a real error message. Reproduced character for character.
  Do not fix spelling, expand abbreviations, or tidy syntax. On slide 33 this is the entire point of
  the slide.
- **STRUCTURAL** — a layout property that carries meaning. Restyle freely, preserve the property.

## `context_budget` — slide 32

**Must communicate:** where a long session's window actually goes, and that the biggest slice is the
least useful one.

A `display: flex` row, 120px tall, `gap: 2px`, five children with `flex` weights 26, 22, 30, 14 and 8.
All five `#DCD0DF`. The third carries `border-top: 6px solid #1A1618`. A second flex row beneath it
repeats the same weights so each label sits under its own band, each holding a mono 23px muted
percentage over a 26px description.

**STRUCTURAL:** this is the only figure in the deck whose numbers are illustrative rather than
measured, and it is labelled as such on the slide. If the numbers are ever replaced with real
measurements, delete the disclaimer — but not before.

## `safeguards` — slide 33

Error block: `#F2EDF4`, 3px `#90453C` left rule, `border-radius: 0 8px 8px 0`, 32px padding, mono 28px
ink, `min-height: 42px` per line. **STRUCTURAL:** this is the largest mono type used for quoted
material anywhere in the deck. The error is evidence and is sized to be read from the back of the
room, not demoted the way config excerpts are.

Matrix: four cards in a 16px-gap column, each `#FAF8FB` with a hairline and a 3px left rule,
`padding: 20px 28px`, holding a 32px ink description over a mono 28px verdict. Three rust, one green.

---
