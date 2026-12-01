# Block 4 — How to set it up (slides 19a, 19–23, 22:45 → 28:45)

Station 03 of five. This block's job: turn the taxonomy into four things somebody can do this week.
Where to launch, what to type, how much to let it do, and what to write down.

No raster images in this block. Every figure is built on the slide.

> **Figure convention.** `FIGURE:` means *this figure is built natively in HTML/CSS on the delivered
> slide*. **VERBATIM** means the deck reproduces the string character for character — on this block
> that includes every command name, every mode name, and every protected path. This file is
> self-contained.

---

## Slide 19a — Section divider, station 03

`data-label: 19a How to set it up` · `data-screen-label: 19a`

**Layout:** divider archetype on the `#DCD0DF` band ground. Roadmap rail at `top: 940px`, station
**03 lit**.

```
03
How to set it up
```

**FIGURE:** `roadmap` with station 03 lit. See `01_intro.md`.

**Speaker notes (as delivered):**

> Claude Code is what everyone should be using now, regardless of whether you're a programmer or not, because that is where true customization lies.

---

## Slide 19 — Two levels

`data-label: 19 Two levels` · `data-screen-label: 19`

**Layout:** two-panel split. Headline block top-left; two equal panels at `top: 270px`, 730px tall,
in a `1fr 200px 1fr` grid with the arrow column between them; a 26px aside at `top: 1030px`; the gold
rule band at `bottom: 152px`.

**Headline:** Where you launch decides what you get
**Subtitle:** Two levels, and they are not interchangeable

**FIGURE:** `two_levels` — the two panels, the dispatch/report-back arrows, and the rule band.

**Content** — left panel:

```
The planning level
also called: a second brain · an LLM wiki · a research hub

Decide what matters.

1  open the planning project — notes, queues, decisions, deadlines
2  ask: what matters this week? which project owns it? is it paper-shaped yet?
3  leave with one job and the name of the project it belongs in
```

**VERBATIM** — demoted to the panel foot under the label `In the terminal`:

```
cd research-hub
claude
```

**Content** — right panel:

```
The implementation level

Do one thing.

1  open the project that owns the work — code, data, tests, specs
2  ask for the one change, run the narrow test, read the diff
3  report the outcome back up to the planning level
```

**VERBATIM** — panel foot, under `In the terminal`:

```
cd my-project
claude
```

**Content** — the middle column, two stacked arrow groups pointing opposite ways:

```
dispatch      ———›
        ‹———      report back
```

Aside, below both panels:

```
The same split works with no code involved: plan the paper at the planning level, draft the figure in the folder that holds the data.
```

Bottom line — gold band, the rule set in **mono** at 28px with a muted second line:

```
Plan across projects in the second brain. Implement inside the target project.
Do not use the planning level to edit ten projects at once.
```

**STRUCTURAL:** the panel header names **all three** names for the planning level once — second
brain, LLM wiki (Karpathy's term), research hub — and the rest of the deck then uses *second brain*.
The three numbered steps per panel replace the bare command blocks of the first version; the commands
survive, demoted, per `cleanup/CLEANUP.md` §4.1. The rule says **project**, not *repo*.

**Speaker notes (as delivered):**

> 22:45–24:15
>
> WHERE YOU START THE TOOL DECIDES WHAT YOU GET
>
> I like to use two different levels. An easy pattern you can build in one afternoon with two folders.
>
> The planning level. You'll meet three names for it: a second brain, an LLM wiki — that's Karpathy's term, and some of you will have met it first — and a research hub. You open it, you ask what matters this week, which project owns it, and is it paper-shaped yet; you leave with one job and the name of the project it belongs in. Notes, queues, decisions, deadlines. Almost no code.
>
> The implementation level. You open the project that owns the work, you ask for the one change, you run the narrow test, you read the diff, and you report the outcome back up.
>
> And to be explicit, THE SAME SPLIT WORKS WITH NO CODE INVOLVED. Plan the paper at the planning level; draft the figure in the folder that holds the data.
>
> PLAN ACROSS PROJECTS IN THE SECOND BRAIN. IMPLEMENT INSIDE THE TARGET PROJECT.

---

## Slide 20 — Five commands

`data-label: 20 Five commands` · `data-screen-label: 20`

**CUT** — marked `data-deck-skip`; not shown in the live delivery. Content retained in full.

**Layout:** five-row table at `top: 380px`, columns `320px 1fr 520px` with a 32px gutter, hairline
above each row, 32px vertical padding. A 26px aside at `top: 1030px`; gold payoff band at
`bottom: 152px`.

**Headline:** Five commands to start with
**Subtitle:** Typed in the session. No files, no configuration.

**FIGURE:** `five_commands` — the table, the aside, and the payoff band.

Column headers: `Command` · `What it does` · `The layer it reaches`

**VERBATIM** — the five command names, set as mono at weight 500:

```
/model     Choose which model runs this session                Runtime
/effort    How hard it thinks before it answers                Runtime
/init      Read the project and write a first AGENTS.md        Knowledge · Governance
/plan      Propose first; edit nothing until you say so        Governance
/status    What model, which mode, how much context is left    Runtime · Token
```

Aside, with `/help` set inline in mono at 23px:

```
There are many built in. Twenty minutes with /help this week is the cheapest thing on this list.
```

Bottom line, gold band, 44px:

```
Type it first. Write it down only when you catch yourself typing it a third time.
```

**STRUCTURAL:** the third column is the reason this slide sits where it does. Every row reaches a
layer from block 3 **without editing a file** — Runtime twice, Knowledge and Governance from `/init`,
Governance for a single prompt from `/plan`. Drop that column and the slide becomes a cheat sheet.

> This slide replaces the `commitment_axis` plot specced in `cleanup/CLEANUP.md` §4.3. That figure
> was never built. See `CHANGES.md`. The promotion ladder §4.3 wanted survives as this slide's
> bottom line.

**Speaker notes (as delivered):**

> 24:15–25:30
>
> You have picked where to launch. Commands are what to use next. There are a ton of these, you have to explore them to know which could be useful to you, but these are five commands I come back to often.
>
> /model chooses which model runs this session. /effort is how hard it thinks before it answers. /init reads your project and writes you a first AGENTS.md, which means the highest-return file in this talk starts as one command rather than a blank page. /plan makes it propose and change nothing until you say so. /status tells you what you are actually running: which model, which mode, how much context is left.
>
> Notice the right-hand column, because that is the point of putting this slide here: EVERY ONE OF THOSE REACHES A LAYER WITHOUT EDITING A FILE. Runtime twice. Knowledge and Governance from /init. Governance for a single prompt from /plan.

---

## Slide 21 — Permission modes

`data-label: 21 Permission modes` · `data-screen-label: 21`

**Layout:** four-row table at `top: 380px`, columns `400px 700px 1fr`. Every row reserves a 6px
transparent left border so the one highlighted row can fill it without shifting the text. A
two-column code block pair at `top: 960px`, `1112px` each with an 80px gutter.

**Headline:** Permission modes are a safety dial
**Subtitle:** Four modes, one keystroke — and the one you want for science is not the default

**Plain-language line**, a third line in the headline group, set in ink at 36px:

```
How much it is allowed to do before it stops and asks you.
```

**Content** — a right-aligned caveat at `top: 112px`, opposite the headline:

```
terminal only — the app handles approvals differently
```

**FIGURE:** `permission_dial` — the table and the two code blocks.

Column headers: `Mode` · `Runs without asking` · `Best for`

**VERBATIM** — the four modes in autonomy order, mode names in mono:

```
default        reads only  (shown as Manual)          getting started, sensitive work
acceptEdits    edits + mkdir/mv/cp/rm/sed             iterating on code you review after
plan           reads only; proposes, never edits      exploring before you change anything     ← recommended for science
auto           everything, with a classifier check    long tasks, fewer interruptions
```

**STRUCTURAL:** the `plan` row is the one marked — `#F2EDF4` fill and a 6px ink left border, its
mode name at weight 500, plus a 23px ink tag reading `recommended for science` beside its `Best for`
cell. It is the third row, not the first: the recommendation is deliberately not the default.

**VERBATIM** — bottom left, under the label `One keystroke`, ink-ruled. The last two lines are muted
inside the same block:

```
Shift+Tab cycles:
  default -> acceptEdits -> plan -> auto
two more never appear in the cycle:
  dontAsk (CI)   bypassPermissions (containers only)
```

**VERBATIM** — bottom right, under the gold label `Protected paths`, in a gold block:

```
never auto-approved in any normal mode:
  .git  .claude  .vscode  .mcp.json
  .bashrc  .zshrc  .gitconfig  .npmrc
your shell and repo state are safe by default
```

**Speaker notes (as delivered):**

> 25:30–27:30
>
> This is the safety dial, and in plain terms the whole table answers one question: how much is it allowed to do before it stops and asks you.
>
> One honest caveat, top right: this is the terminal. The app handles approvals differently and I am not going to pretend the two are the same dial.
>
> Four modes, and you move between them with one keystroke — Shift+Tab. default reads only and prompts on first use of each tool. acceptEdits takes file edits and the common filesystem commands without asking. plan reads only: it proposes and never edits. auto does essentially everything, with a separate classifier checking each action.
>
> THE MODE YOU WANT BEFORE TOUCHING SCIENTIFIC WORK IS PLAN.

---

## Slide 22 — Minimal skeletons

`data-label: 22 Minimal skeletons` · `data-screen-label: 22`

**Layout:** two directory trees side by side at `top: 340px`, `1112px` each with an 80px gutter, each
in a `#F2EDF4` block with a 3px ink left rule. Both trees set in mono at **28px** — larger than the
demoted excerpts elsewhere, because here the tree *is* the content. Caption at `bottom: 176px`.

**Headline:** A minimal setup worth copying
**Subtitle:** Two skeletons; resist adding to them

**FIGURE:** `skeletons` — the two trees.

**VERBATIM** — left, under `Planning level`:

```
planning-project/
  AGENTS.md
  ROADMAP.md
  QUEUE/
    inbox.md
    now.md
    next.md
  DECISIONS/
  FEATURES/
  PAPERS/
```

**VERBATIM** — right, under `Implementation level`:

```
repo/
  AGENTS.md
  docs/specs/
    <feature>/
      feature.md
      plan.md
      tasks.md
  .claude/skills/
  tests/
  src/
```

Caption:

```
Planning artifacts answer what and why. Repo artifacts answer how and whether it worked. Keep the two from leaking into each other and both stay small.
```

**STRUCTURAL:** the left root is `planning-project/`, not the author's own hub name, per
`cleanup/CLEANUP.md` §4.2. The trees are deliberately shallow — every directory shown is one that
gets used.

**Speaker notes (as delivered):**

> 27:30–28:15
>
> Two skeletons worth copying. On the planning side: an AGENTS.md, a roadmap, a queue split into inbox and now and next, a decisions folder. On the implementation side: an AGENTS.md, a specs folder, a skills folder, tests.
>
> COPY THESE BUT KEEP THEM MINIMAL. Every one of these directories that exists without being used is context you're paying for and clutter the agent has to reason about.

---

## Slide 23 — AGENTS.md rules

`data-label: 23 AGENTS.md rules` · `data-screen-label: 23`

**CUT** — marked `data-deck-skip`; not shown in the live delivery. Content retained in full.

**Layout:** the rules block left at `left: 128px; top: 340px`, 1320px wide, mono 28px, gold-ruled.
Four annotation cards stacked in the right third at `left: 1710px`, each gold-ruled with a mono
28px line and a 26px muted gloss.

**Headline:** The AGENTS.md rules that matter for science
**Subtitle:** Four lines that prevent most of the damage

**FIGURE:** `agents_md_annotated` — the rules block and the four annotations.

**VERBATIM** — the eight rules. **STRUCTURAL:** four of the eight are set in ink at weight 600 and
the rest muted; the emphasis is the figure's whole argument.

```
## Rules

- Prefer small, focused changes.
- Inspect before editing.
- Do not add dependencies without approval.
- Do not modify raw data, secrets, or
  generated results unless asked.
- Preserve reproducibility.
- Keep scientific assumptions explicit.
- Run the smallest relevant test first.
- If tests cannot run, explain why.
```

Emphasised: `Do not modify raw data, secrets, or generated results unless asked.` ·
`Preserve reproducibility.` · `Keep scientific assumptions explicit.` ·
`Run the smallest relevant test first.`

**Content** — the four annotation cards:

```
Do not modify raw data          the one that saves your dataset
Preserve reproducibility        the one that saves your paper
Keep assumptions explicit       the one that saves your conclusions
Smallest relevant test first    the one that saves your afternoon
```

**Speaker notes (as delivered):**

> 28:15–28:45
>
> And if you do exactly one thing from this talk, do this one.
>
> Eight lines. Prefer small focused changes. Inspect before editing. No new dependencies without approval. Don't modify raw data, secrets, or generated results. Preserve reproducibility. Keep scientific assumptions explicit. Run the smallest relevant test first. If tests can't run, explain why.
>
> Four of those matter more than the rest. "Don't modify raw data" is the one that saves your dataset. "Preserve reproducibility" is the one that saves your paper. "Keep assumptions explicit" is the one that saves your conclusions. And "smallest relevant test first" is the one that saves your afternoon.
>
> TEN MINUTES TO WRITE. HIGHEST-RETURN THING IN THIS ENTIRE TALK.

---

## Block style notes

- The block goes outward-in: where you launch, what you type, how much you allow, what you write
  down. Nothing here requires a second tool or an install.
- Only one product is taught. Claude Code in the terminal, with the Claude app named where the two
  genuinely differ — the model picker on slide 12, the approvals caveat on slide 21. Codex appears
  nowhere in this block. `cleanup/CLEANUP.md` §1.1.
- **repository** is never used bare. Slide 19 says *project*; slide 22's right-hand root is `repo/`
  only because that is the literal directory name in the tree.
- Slide 21 keeps every verbatim string, including the two modes outside the `Shift+Tab` cycle and
  the danger marking on `bypassPermissions (containers only)`. Six modes exist; four are in the
  dial. That correction is load-bearing and must survive any edit.
- Slide 22's trees are 28px, not the 23px used for demoted excerpts. Where the syntax *is* the point
  the syntax gets the size — that is the same rule as §1.2, read the other way round.

---

# Figure specs as built

## How to read this file

- **VERBATIM** — quoted from a real file, a real command, or official documentation. Reproduced
  character for character. Do not fix spelling, expand abbreviations, or tidy syntax.
- **STRUCTURAL** — a layout property that carries meaning. Restyle freely, preserve the property.

## `two_levels` — slide 19

**Must communicate:** two places you can start, doing different jobs, with traffic in both
directions.

`1fr 200px 1fr` grid, 730px tall, `align-items: stretch`. Both panels hairline-bordered with 40px
padding and a 20px internal gap. Each panel, top to bottom: a 20px uppercase muted label, (left only)
a 26px muted alias line, a 32px weight-600 imperative, a `44px 1fr` numbered grid of three steps with
mono numerals, then at `margin-top: auto` the `In the terminal` label and a 23px muted mono strip
with a 3px `#5C5560` left rule.

Middle column: two groups, 64px apart, centred. Top group = the word `dispatch` above a 108px rule
ending in `›`. Bottom group = a `‹` leading a 108px rule, with `report back` beneath.

**STRUCTURAL:** dispatch points right and down-first; report-back points left and sits below. Two
directions, visibly.

Rule band at `bottom: 152px`: gold, 3px `#665C00` left rule, `border-radius: 0 12px 12px 0`,
`padding: 32px 40px`. The rule itself is the only 28px mono line in a gold band anywhere in the deck
— it is quoted as a rule, not spoken as a sentence.

## `five_commands` — slide 20

**Must communicate:** five things you can type today, and that each of them reaches a layer.

`320px 1fr 520px` grid, hairline above every row, `padding: 32px 0`. Command column mono 28px at
weight 500 in ink; description 32px ink; layer column 26px muted.

**STRUCTURAL:** three columns, and the third is not decoration. Collapse it and the slide stops
belonging to this deck.

## `permission_dial` — slide 21

**Must communicate:** an ordered dial from least to most autonomous, one marked row, and two facts
that are easy to get wrong.

`400px 700px 1fr` grid. Every row declares `border-left: 6px solid transparent`; the `plan` row
overrides it with `#1A1618` and adds a `#F2EDF4` fill. **STRUCTURAL:** because the transparent border
is reserved on every row, marking a row does not move any text.

Row order is autonomy order and must not be re-sorted:
`default` → `acceptEdits` → `plan` → `auto`.

Two code blocks below in a `1112px 1112px` grid: `One keystroke` ink-ruled on surface, and
`Protected paths` gold-ruled on gold, its label also gold. **STRUCTURAL:** the protected-paths block
is the only 23px mono strip in the deck set on the gold ground — it is a safety statement, not a
config excerpt.

## `skeletons` — slide 22

Two `#F2EDF4` blocks, 3px ink left rule, `border-radius: 0 8px 8px 0`, 32px padding, mono 28px,
`min-height: 42px` per line so blank lines hold their gap. Trees quoted above, verbatim, including
the two-space indent step.

## `agents_md_annotated` — slide 23

Rules block left, 1320px, gold-ruled, mono 28px, `min-height: 42px` per line. Four annotation cards
right, each `#F2EDF4` with a 3px `#665C00` left rule and 24/32 padding, holding a mono 28px ink line
over a 26px muted gloss.

**STRUCTURAL:** four annotations for eight rules. The four emphasised lines in the block and the four
cards are the same four, in the same order, top to bottom.

---
