# Block 3 — The nine layers (slides 11a, 11–18, 12:45 → 22:45)

Station 02 of five, and the spine of the talk. This block's job: name the nine layers, take them a
family at a time, and land the claim that one of them is rented and eight are yours.

No raster images in this block. Every figure is built on the slide.

> **Figure convention.** `FIGURE:` means *this figure is built natively in HTML/CSS on the delivered
> slide*. One figure — the nine-bar stack — carries eight of the nine slides in this block; it is
> specced once at the bottom of this file and each slide entry names only its lit state and its
> right-hand column. **VERBATIM** means the deck reproduces the string character for character.

---

## Slide 11a — Section divider, station 02

`data-label: 11a The nine layers` · `data-screen-label: 11a`

**Layout:** divider archetype on the `#DCD0DF` band ground. Oversized station number at 20%
opacity, section title beneath, `left: 128px; top: 300px`. Roadmap rail at `top: 940px`, station
**02 lit**.

```
02
The nine layers
```

**FIGURE:** `roadmap` with station 02 lit. See `01_intro.md`.

**Speaker notes (as delivered):**

> Next up is my description of these systems through nine layers. And again, these aren't strict definitions, everyone should have their own flexible interpretations.

---

## Slide 11 — Nine layers

`data-label: 11 Nine layers` · `data-screen-label: 11`

**Layout:** stack-plus-copy. Headline block top-left; the nine-bar stack at `left: 128px; top: 300px`
in a 1320px column; a tall bracket-and-caption group in the right third at `left: 1560px`.

**Headline:** Nine layers
**Subtitle:** The model is one of them

**FIGURE:** `stack_full` — the nine-bar stack in its **neutral** state: every bar on the surface tone
with its own family colour on the left edge, nothing lit and nothing dimmed. The family rail is
present with all five labels muted.

Layer names and their one-line glosses, top to bottom:

```
Research         hypotheses, literature, experiments
Orchestration    how work is routed and resumed
Interface        how you and it meet
Skill            reusable procedures it can invoke
Tool             what it can reach and execute
Governance       what it may do, and when to ask
Knowledge        what it remembers and retrieves
Token            what stays in context
Runtime          which model, where it runs
```

**Content** — right-hand group: a downward arrowhead, a 4px vertical spine 832px tall, and a foot
tick, with two lines set beside its midpoint:

```
Read it from the ground up.
Every layer above the model is one you build.
```

**STRUCTURAL:** the arrow points **down**, and the reading instruction is "from the ground up". The
figure is built to be read against the direction of the arrow.

**Speaker notes (as delivered):**

> 12:45–14:45
>
> Here they are, bottom to top.
>
> RUNTIME — which model, running where. TOKEN — what stays in context and what gets thrown away. KNOWLEDGE — what it remembers and can retrieve. GOVERNANCE — what it's allowed to do, and when it has to ask. TOOL — what it can reach and execute. SKILL — the reusable procedures it can invoke. INTERFACE — how you and it actually meet. ORCHESTRATION — how work gets routed, monitored, resumed. And RESEARCH at the top — hypotheses, literature, experiment planning.
>
> I group them into four families, and I'll take them a family at a time.
>
> One framing note. They're all present in every session you have ever run, whether you configured them or not. IF YOU HAVEN'T CONFIGURED THEM, YOU'RE USING SOMEBODY'S DEFAULTS. That's the whole reason to know their names.

---

## Slide 12 — Substrate

`data-label: 12 Substrate` · `data-screen-label: 12`

**Layout:** stack-plus-copy. Stack left, a four-part copy column at `left: 1528px; top: 300px`,
32px gaps.

**Headline:** Substrate
**Subtitle:** What runs the reasoning, and what stays in front of it

**FIGURE:** `stack_substrate` — **Token and Runtime lit**, the other seven dimmed. Family rail:
`SUBSTRATE` promoted to a 6px ink-labelled bar, the other four muted at 2px.

**Content** — a two-row table under the label `Two decisions, two commands`, mono chip in a 200px
column, plain-language description beside it:

```
/model     which model runs this session
/effort    how hard it thinks before it answers
```

**Plain-language line:**

```
Type them in the session, or set them once in a file so every session starts there.
```

**VERBATIM** — the real config, demoted under the label `IN EVERY PROJECT FOLDER`: 23px mono, muted,
in a `#F2EDF4` strip with a 3px `#5C5560` left rule.

```
~/.claude/settings.json
{ "model": "opus[1m]",
  "effortLevel": "high" }
```

Bottom line:

```
The same two choices are a picker in the Claude app. Plus a small model running on this machine for work that does not need a frontier one.
```

**Speaker notes (as delivered):**

> 14:45–16:15
>
> Substrate is Runtime and Token: which model, how it runs, and what stays in front of it.
>
> Two commands reach both of them. /model chooses which model runs this session. /effort is how hard it thinks before it answers. This is what everyone seems to argue about, but its actually where we have the less control.
>
> The Token layer is the one people underestimate. Everything competes for the same window: performance degrades as the window fills with material nobody is using.

---

## Slide 13 — Context

`data-label: 13 Context` · `data-screen-label: 13`

**Layout:** stack-plus-copy, same geometry as slide 12.

**Headline:** Context
**Subtitle:** What it knows, and what it is allowed to do

**FIGURE:** `stack_context` — **Governance and Knowledge lit**. Family rail: `CONTEXT` promoted.

**FIGURE:** a small schematic at the top of the copy column — a mono `AGENTS.md` chip, a short rule
ending in a 44px `›`, a hairline-bordered `the work session` box, then a 6px rust bar acting as a
barrier with a two-line label beside it:

```
Out of scope
raw data · secrets · generated results
```

**Plain-language line:**

```
A short document in the project that the agent reads before it touches anything.
```

**VERBATIM** — demoted under `In every project folder`, green-ruled:

```
AGENTS.md
## In Scope
## Out Of Scope
## Definition Of Done
## Hub Sync Rule

per-project memory
~/.claude/projects/<repo>/memory/
```

Caption:

```
Out Of Scope is the section that does the work. An agent that knows what not to touch is worth more than one that is merely capable.
```

**Speaker notes (as delivered):**

> 16:15–18:00
>
> Context is Knowledge and Governance, and if you take one block away today, take this one.
>
> Every project you work in should have an AGENTS.md with clear rules and base knowledge. And if you're scaling it, think about more detailed memory folders.
>
> You write this down once.

---

## Slide 14 — Action

`data-label: 14 Action` · `data-screen-label: 14`

**Layout:** stack-plus-copy, same geometry as slide 12.

**Headline:** Action
**Subtitle:** What it can reach, and the procedures it can invoke

**FIGURE:** `stack_action` — **Skill and Tool lit**. Family rail: `ACTION` promoted.

**FIGURE:** a two-box schematic in a `1fr 160px 1fr` grid at the top of the copy column, with the
relation running **right to left** — a `‹` arrow and the word `uses` in the middle column:

```
Tools                      uses                     Skills
what it can reach            ‹              how to use them well
```

**STRUCTURAL:** the arrow points from Skills back to Tools. A skill uses a tool, not the reverse;
reversing the arrow reverses the argument.

**Plain-language line:**

```
Four short documents per piece of work: what, how, the steps, and the proof.
```

**VERBATIM** — demoted under `IN EVERY PROJECT FOLDER`, blue-ruled:

```
docs/specs/feature-name/
  feature.md
  plan.md
  tasks.md
  validation.md

MCP
tools the agent may call, declared once
```

Caption:

```
Tools are capability. Skills are how to use them well. Confusing the two is why people install twenty MCP servers and get worse results.
```

**Speaker notes (as delivered):**

> 18:00–19:30
>
> Action is Tool and Skill, and there's an important distinction here: TOOLS ARE WHAT IT CAN REACH. SKILLS ARE HOW TO USE THEM WELL. A skill uses a tool.
>
> I like to use four short documents per piece of work — what, how, the steps, and the proof. In one of my projects that's a specs folder with one directory per feature: feature.md saying what and why, plan.md saying how and what could break, tasks.md breaking it into checkable steps, validation.md recording that it worked. Six of those folders right now, plus a templates folder. Not clever prompting — a written-down procedure that gets followed every time.
>
> MCP gives an agent access to GitHub. That's capability — it can now read issues and pull requests. A skill is a written procedure that says how YOU want a review done in this project: what to look at first, what counts as a blocker, what to leave alone.

---

## Slide 15 — Coordination

`data-label: 15 Coordination` · `data-screen-label: 15`

**Layout:** stack-plus-copy. The copy column has five parts and a tighter 28px gap to fit them.

**Headline:** Coordination
**Subtitle:** How you meet it, and how work gets routed

**FIGURE:** `stack_coordination` — **Orchestration and Interface lit**. Family rail: `COORDINATION`
promoted.

**Content** — hooks recast as plain event rows, a `400px 1fr` grid, hairline between rows, the
trigger muted and the consequence in ink:

```
when a session starts       restore where I left off
when it asks permission     log what it wanted and why
when it stops               save the state for next time
```

**Plain-language line:**

```
The same workspace, reached from a terminal, an editor, a browser or a phone — and it remembers.
```

Aside:

```
Other front ends onto the same layers, if you want to try: hermes/openclaw.
```

**VERBATIM** — the real setting names, demoted under `IN EVERY PROJECT FOLDER`, ink-ruled:

```
~/.claude/settings.json — hooks
"SessionStart"
"PermissionRequest"
"Stop"
```

**VERBATIM** — a second strip under the label `The hub rule`, set in ink rather than muted:

```
hub     = control plane
project = execution plane
```

**Speaker notes (as delivered):**

> 19:30–20:45
>
> Coordination is Interface and Orchestration.
>
> Interface, in one sentence: the same workspace, reached from a terminal, an editor, a browser or a phone — and it remembers. That matters more than it sounds, because the thing you're working on is a long-running task and you want to check on it from wherever you are.
>
> And it does not have to be this one vendor's front door. If you want to look around, hermes and openclaw are two others worth knowing — same layers underneath, different way in.
>
> One thing to look at here is hooks — small commands that fire on session events — and the real setting names are underneath if anyone wants them. That's how state survives instead of evaporating when you close the terminal.
>
> Orchestration is how work gets routed, and I'll keep it to one sentence because I'm going to SHOW it to you in fifteen minutes: THE HUB IS THE CONTROL PLANE, THE PROJECT IS THE EXECUTION PLANE. Planning happens in one place, implementation in another, and keeping those separate is most of what makes the whole thing tractable.

---

## Slide 16 — Research

`data-label: 16 Research` · `data-screen-label: 16`

**Layout:** stack-plus-copy. The copy column starts further right (`left: 1710px`) because there is
no code strip to accommodate.

**Headline:** Research
**Subtitle:** The layer this room actually cares about

**FIGURE:** `stack_research` — **Research lit alone**, the other eight dimmed. Family rail:
`RESEARCH` promoted to a 6px `#7F4784` bar.

**Content** — under the label `What people are building here`:

```
Multi-agent co-scientists that propose and critique hypotheses
Literature agents that answer with citations you can check
Overnight loops that run an experiment, keep the win, discard the rest, and leave you a log
```

Bottom line, gold callout:

```
None of it works without the eight layers underneath.
```

**STRUCTURAL:** Research is drawn on **top of** the stack, not off to one side. The lit bar sitting
above eight dimmed ones is the argument.

**Speaker notes (as delivered):**

> 20:45–21:30
>
> And then the top layer, which is the one this room actually cares about.
>
> There's real work happening here now. Multi-agent systems that propose and critique hypotheses. Literature agents that answer questions with citations you can actually follow. Overnight loops that take a research idea, run an experiment, keep the result if it improved something, discard it if it didn't, and leave you a log to read in the morning.
>
> But here's why this layer is drawn on TOP rather than off to one side. NONE OF IT WORKS WITHOUT THE EIGHT LAYERS UNDERNEATH. An agent that can propose a brilliant hypothesis and cannot be trusted near your data, cannot resume after a crash, and cannot tell you what it actually ran is not a research tool. It's a demo.

---

## Slide 17 — Where the leverage is

`data-label: 17 Where the leverage is` · `data-screen-label: 17`

**Layout:** stack-plus-bracket. Stack in its neutral state; a two-part bracket group in the right
third at `left: 1500px; top: 300px`, exactly as tall as the stack (928px).

**Headline:** Where the leverage actually is
**Subtitle:** One layer is rented. Eight are yours.

**FIGURE:** `stack_control` — the neutral nine-bar stack with a bracket on the right:

- a 6px cyan bar 824px tall spanning the **top eight** layers, labelled in ink:
  *You build this. It is yours, it is portable, and it is where the leverage actually is.*
- a 3px muted bar 96px tall spanning **Runtime alone**, labelled muted:
  *The vendor ships this. It changes under you every few months.*

**STRUCTURAL:** eight-to-one, visibly. The cyan bracket is more than eight times the length of the
muted one, and the muted one is thinner. If the two brackets look comparable, the slide has failed.

Nothing in the stack itself is lit on this slide — the brackets carry the whole distinction.

**Speaker notes (as delivered):**

> 21:30–22:15
>
> Before I do, one slide that is really the whole argument.
>
> Of these nine layers, ONE IS RENTED. The runtime. It changes under you every few months, you have no say in when, and your only real decisions are which vendor and how much reasoning effort.
> THE OTHER EIGHT ARE YOURS. You build them. You own them. They're text files, so they're portable between vendors — when I switch between two different companies' tools, my AGENTS.md and my spec folders come with me unchanged. And they are where all of your leverage is.

---

## Slide 18 — The routing rule

`data-label: 18 The routing rule` · `data-screen-label: 18`

**Layout:** four-row table, full frame width, at `top: 400px`. Columns `820px 64px 600px 1fr` with a
24px gutter, a hairline above every row, 40px vertical padding per row. Gold payoff band at
`bottom: 176px`.

**Headline:** The most portable thing
**Subtitle:** Where does this piece of knowledge belong?

**FIGURE:** `routing_rule` — the table and the payoff band.

Column headers: `Condition` · (arrow column, unlabelled) · `Destination` · `Why`

**Content** — the four rows, destination set as a mono chip:

```
A permanent rule for this repo            →  AGENTS.md / CLAUDE.md      read every session, costs context every session
A workflow you repeat                     →  a skill                    loaded only when it is relevant
Access to an external tool or dataset     →  MCP                        capability, not instruction
One-off steering, just for now            →  a prompt or slash command  do not enshrine it
```

Bottom line, gold band, 44px:

```
Getting this wrong is the single most common way these setups rot.
```

**STRUCTURAL:** four conditions, four destinations, four reasons — one row each, no nesting. This is
the most portable slide in the deck and it is deliberately the plainest. It is unchanged from the
first version of the deck, per `cleanup/CLEANUP.md` §3.4.

**Speaker notes (as delivered):**

> 22:15–22:45
>
> And if you take TWO things, take this one as well, because it's the most portable thing in the talk. When you learn something about your project, where do you put it?
>
> Get this wrong and the setup rots the same way every time: everything ends up in one enormous always-on instruction file, which is expensive, and which the agent starts ignoring because it's mostly irrelevant to whatever you're doing right now.

---

## Block style notes

- Eight slides, one figure. The stack never moves; only its lit state and the right-hand column
  change. If a bar changes height or order between slides, the motif has broken.
- Every layer slide is built in the same three parts, in this priority order: a small schematic or
  table as the **primary** content, one plain-language line, then the real excerpt smaller and
  dimmed under a label that says where it lives. Never the other way around — this is
  `cleanup/CLEANUP.md` §1.2, applied.
- Slide 19 of the first version — `stack_families`, the four-families recap — is **deleted**, per
  `cleanup/CLEANUP.md` §3.3. The families still appear, as the left-hand rail on every slide.
- App availability is marked only where it is real. Slide 12 says the two Substrate choices are a
  picker in the app. **Governance in the permission-mode sense is terminal-only** and is marked as
  such on slide 21, not here.
- Slide 18 carries extra weight in delivery and is worth overrunning slightly.

---

# Figure specs as built

## How to read this file

- **VERBATIM** — quoted from a real file, a real error message, or official documentation.
  Reproduced character for character. Do not fix spelling, expand abbreviations, or tidy syntax.
- **STRUCTURAL** — a layout property that carries meaning. Restyle freely, preserve the property.
- Lit, dimmed, and neutral are three distinct states here. See below.

## The nine-bar stack — slides 11–17, and slide 36

One figure, eight placements in this block plus the callback at the end of the deck.

**Geometry, identical everywhere:**

- container at `left: 128px; top: 300px`, 1320px wide, 928px tall
- **family rail**, a 264px column at `left: 0`, right-aligned. Five entries, each a 20px uppercase
  label and a vertical colour bar, positioned absolutely so they align with the bars they group:

  | Label | `top` | `height` | Colour |
  |---|---|---|---|
  | `Research` | 0px | 96px | `#A76EAC` dim / `#7F4784` lit |
  | `Coordination` | 104px | 200px | `#1A1618` |
  | `Action` | 312px | 200px | `#4796D0` dim / `#1E5F90` lit |
  | `Context` | 520px | 200px | `#6A9D59` dim / `#416536` lit |
  | `Substrate` | 728px | 200px | `#5C5560` |

  Dim = 2px wide with a muted label. Lit = **6px** wide with an ink label.
- **the bars**, a 1032px column at `left: 288px`, nine bars of 96px with 8px gaps, each
  `padding: 0 32px` with a 32px gap between a 300px fixed-width layer name and its 26px gloss

**Three states, and they are not what you would guess on a pale ground:**

| State | Bar | Left edge | Label |
|---|---|---|---|
| neutral (slides 11, 17, and slide 2's panel) | `#F2EDF4` | 6px, the family colour | ink, weight 400 |
| lit (slides 12–16, 36) | `#8BCED8` | 6px `#1E646E` | ink, **weight 600** |
| dimmed (slides 12–16) | `#FAF8FB` | 6px `#D8CEDC` | `#5C5560`, weight 400 |

Dimmed is *lighter* than neutral, not darker. Dimmed stays legible — the room has to see the whole
shape to see which part is highlighted.

**Layer names and glosses, top to bottom, unchanged on every slide:**

```
Research         hypotheses, literature, experiments
Orchestration    how work is routed and resumed
Interface        how you and it meet
Skill            reusable procedures it can invoke
Tool             what it can reach and execute
Governance       what it may do, and when to ask
Knowledge        what it remembers and retrieves
Token            what stays in context
Runtime          which model, where it runs
```

**Lit state per placement:**

| Slide | Lit bars | Lit family |
|---|---|---|
| 11 `stack_full` | none — neutral | none |
| 12 `stack_substrate` | Token, Runtime | `Substrate` |
| 13 `stack_context` | Governance, Knowledge | `Context` |
| 14 `stack_action` | Skill, Tool | `Action` |
| 15 `stack_coordination` | Orchestration, Interface | `Coordination` |
| 16 `stack_research` | Research | `Research` |
| 17 `stack_control` | none — neutral, plus the two brackets | none |
| 36 (see `07_how_this_deck_was_made.md`) | **all nine** | all five |

**STRUCTURAL:** `Runtime` is at the bottom on all eight placements. The family rail's five groups
never regroup.

## `routing_rule` — slide 18

Specced in full on the slide entry above. The one thing to preserve: it is a flat four-row table
with a single arrow column, and the `Why` column is the point. Without it the slide is a lookup
table; with it, it is a rule.

---
