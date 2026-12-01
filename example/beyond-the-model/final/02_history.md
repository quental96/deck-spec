# Block 2 — How we got here (slides 4a, 4–10, 4:45 → 12:45)

Station 01 of five. This block's job: make the timeline argue rather than list. Every era solves the
previous era's problem and opens a new one, and the through-line is that the fixes stopped being
about the model.

No raster images in this block. Every figure is built on the slide.

> **Figure convention.** `FIGURE:` means *this figure is built natively in HTML/CSS on the delivered
> slide* — its construction is at the bottom of this file, under "Figure specs as built".
> **VERBATIM** means the deck reproduces the string character for character. This file is
> self-contained.

---

## Slide 4a — Section divider, station 01

`data-label: 04a How we got here` · `data-screen-label: 04a`

**Layout:** divider archetype. Ground is `#DCD0DF` (the band tone) rather than the page. Oversized
station number at 20% opacity above the section title, `left: 128px; top: 300px`. The roadmap rail
sits at `top: 940px`, station **01 lit**.

```
01
How we got here
```

**FIGURE:** `roadmap` with station 01 lit. Rail geometry identical to slide 3. See `01_intro.md`.

**Speaker notes (as delivered):**

> The rhythm of this chapter is going to be: WHAT HAPPENED, AND WHAT NEEDED FIXING. Every era solves the previous era's problem and opens a new one.

---

## Slide 4 — 2017–2020

`data-label: 04 2017–2020` · `data-screen-label: 04`

**Layout:** era archetype. Headline block top-left; the five-era rail at `top: 300px`; a two-column
body at `top: 580px` (`1320px` copy, `730px` callout, 254px gutter); citation footnote pinned
bottom-left.

**Headline:** 2017–2020
**Subtitle:** foundation models become general-purpose text engines

**FIGURE:** `timeline_era1` — the five-era rail, era 1 lit.

**Plain-language line** (36px, ink — the primary content of the left column):

```
Computers got good at language. You could now ask in words instead of coding.
```

**Content** — under the label `What happened`, with exactly one item bracketed as the one that
mattered:

```
Transformer     — attention is all you need
BERT, GPT-2     — reusable pretrained bases
GPT-3           — prompting becomes the interface     ← bracketed
```

**Callout** — under the label `The problem it opened`, in gold:

```
How do we tell a general model what to do, give it enough context, and trust its output?
```

**VERBATIM** — citation footnote:

```
Vaswani et al. 2017 (arXiv:1706.03762) · Devlin et al. 2018 · Radford et al. 2019 · Brown et al. 2020 (arXiv:2005.14165)
```

**Speaker notes (as delivered):**

> 4:45–6:15
>
> An interesting starting point is in 2017, with the Transformer. The paper is called "Attention Is All You Need" and the contribution is architectural: an attention-only model, much more parallelisable than the recurrent models before it - scale became possible.
>
> Then 2018 and 2019: BERT shows that a large pretrained model can be fine-tuned for many tasks with almost no architectural change, and GPT-2 makes open-ended generation feel qualitatively different. The key idea is REUSABLE FOUNDATION — you stop training a model per task.
>
> Then 2020, GPT-3. "Language Models are Few-Shot Learners" showed that a large enough model can do a task FROM A NATURAL-LANGUAGE DESCRIPTION AND A COUPLE OF EXAMPLES, WITH NO GRADIENT UPDATES AT ALL.
>
> That is the pre-agent moment. THE PROGRAMMING INTERFACE BECAME TEXT. And the instant that happened, a new engineering problem appeared: how do you tell a general-purpose model what to do, how do you get it enough context, and how do you know whether to trust what comes back?

---

## Slide 5 — 2022

`data-label: 05 2022` · `data-screen-label: 05`

**Layout:** era archetype, identical geometry to slide 4.

**Headline:** 2022
**Subtitle:** instruction following and reasoning prompts

**FIGURE:** `timeline_era2` — era 2 lit.

**Plain-language line:**

```
Asking in words started working well enough that everyone tried it at once.
```

**Content** — `What happened`:

```
InstructGPT / RLHF     — bigger ≠ more obedient
Chain-of-thought       — reasoning as a design object
LangChain              — wiring LLMs into applications
ChatGPT                — LLMs go mainstream                ← bracketed
```

**Callout** — `The problem it opened`:

```
Prompting works, but it is brittle. We need repeatable procedures and context management.
```

**VERBATIM** — citation footnote:

```
Ouyang et al. 2022 (arXiv:2203.02155) · Wei et al. 2022 (arXiv:2201.11903) · LangChain open-sourced Oct 2022 · ChatGPT 2022-11-30
```

**Speaker notes (as delivered):**

> 6:15–7:30
>
> 2022 is when we start getting answers.
>
> First, RLHF — the InstructGPT work. Making the base model bigger did not make it better at following what the user actually wanted. Those turn out to be different axes. That's the first hint that capability and usefulness are not the same thing.
>
> Second, chain-of-thought prompting. What's important isn't the trick — it's that THE REASONING PROCEDURE BECAME A DESIGN OBJECT. Something you build, not something you wait for.
>
> Third, LangChain appears and starts wiring models into applications. The first serious attempt at scaffolding.
>
> And then in November, ChatGPT, and suddenly everybody cares.
>
> But the problem this era opens: PROMPTING WORKS, AND IT IS DESPERATELY BRITTLE. The same request phrased slightly differently gives a different answer. You cannot build a research workflow on something that behaves differently on Tuesday.

---

## Slide 6 — 2023

`data-label: 06 2023` · `data-screen-label: 06`

**Layout:** era archetype. This is the only era slide with **two** groups in the right column: the
gold callout, then a second label and a row of chips.

**Headline:** 2023
**Subtitle:** the first agent boom

**FIGURE:** `timeline_era3` — era 3 lit.

**Plain-language line:**

```
People stopped asking for answers and started asking for work to be done.
```

**Content** — `What happened`:

```
Toolformer / ReAct           — reason, act, observe        ← bracketed
AutoGPT                      — goals, decomposition, loops
Reflexion                    — verbal self-correction in memory
AutoGen · MetaGPT · CrewAI   — multi-agent
```

**Callout** — `The problem it opened`:

```
Can we go from chatbot to worker? Only if we solve memory, tools, supervision, state, safety.
```

**Content** — a second group labelled `2023 failure modes`, four rust-coloured chips:

```
loops     hallucination     cost     weak long-term focus
```

**VERBATIM** — citation footnote:

```
Schick et al. 2023 (arXiv:2302.04761) · Yao et al. ReAct (arXiv:2210.03629) · AutoGPT 2023-03-30 · CrewAI first PyPI release Dec 2023
```

**Speaker notes (as delivered):**

> 7:30–9:00
>
> 2023 is the first agent boom: enormous enthusiasm followed by a lot of disappointment — which is where a good deal of the skepticism today still comes from.
>
> Tool use becomes central. Toolformer looks at models learning when to call an external API. ReAct formalises the loop everything now uses: reason, act, observe, repeat. (Small aside if anyone checks: the ReAct paper is October 2022, but its influence lands through 2023.)
>
> Then AutoGPT, March 2023: give it a goal, let it decompose, browse, write files, loop. Genuinely electrifying for about three weeks. And then it exposed every failure mode at once — infinite loops, confident hallucination, enormous cost, and a complete inability to stay focused.
>
> Reflexion is the interesting response: agents improving by writing verbal reflections into memory rather than by updating weights. Learning without training. Then the multi-agent frameworks arrive.
>
> The problem this opens: CAN WE GET FROM CHATBOT TO WORKER? The honest 2023 answer: yes, but only if we solve memory, tool access, supervision, state, and safety. Which is to say — only if we build the eight layers. They just didn't have names yet.

---

## Slide 7 — 2024

`data-label: 07 2024` · `data-screen-label: 07`

**Layout:** era archetype, identical geometry to slide 4.

**Headline:** 2024
**Subtitle:** agent-computer interfaces and stateful orchestration

**FIGURE:** `timeline_era4` — era 4 lit.

**Plain-language line:**

```
The realisation: give it a proper workspace, not a cleverer question.
```

**Content** — `What happened`:

```
SWE-agent    — the Agent-Computer Interface     ← bracketed
OpenHands    — agents work like developers
Agent S      — graphical computer use
MCP          — an open protocol for tools and data
```

**Callout** — `The problem it opened`:

```
Agents need real interfaces, stable state and execution sandboxes — not just better prompts.
```

**VERBATIM** — citation footnote:

```
Yang et al. SWE-agent 2024 (arXiv:2405.15793) · Wang et al. OpenHands (arXiv:2407.16741) · MCP announced 2024-11-25
```

**Speaker notes (as delivered):**

> 9:00–10:15
>
> 2024 is when it gets serious, and it's the year the framing changes.
>
> SWE-agent / OpenHands present platforms where agents work the way a developer does: editing code, using a terminal, browsing, in a sandbox. Agent S goes after graphical computer use with hierarchical planning. Reasoning models become a major direction — spending compute at inference time, not only at training time.
>
> And in November, MCP — an open protocol for connecting assistants to tools and data. A good first standard we desperately need.
>
> The problem this opens: AGENTS NEED REAL INTERFACES, STABLE STATE, AND EXECUTION SANDBOXES. NOT BETTER PROMPTS.

---

## Slide 8 — The Agent-Computer Interface

`data-label: 08 Agent-Computer Interface` · `data-screen-label: 08`

**CUT** — marked `data-deck-skip`; not shown in the live delivery. Content retained in full.

**Layout:** two-panel comparison. Headline block top-left, panels at `top: 300px` in a
`1112px 1112px` grid with an 80px gutter, payoff band pinned at `bottom: 168px`. Left panel is
hairline-bordered; right panel carries a 3px cyan top rule instead.

**Headline:** The 2024 insight that reframed everything
**Subtitle:** SWE-agent: agents need their own interface, not just better prompts

**FIGURE:** `aci_interface` — the two panels and the payoff band.

**Content** — left panel, under `Without a purpose-built interface`, three rows:

```
Reads an entire 900-line file to change one line of it
Makes the change blind — nothing tells it whether the edit applied
Runs the tests, gets 4,000 lines of output, and no verdict
```

**Content** — right panel, under `With one`, three rows:

```
Opens only the 100 lines around the part it needs
Edits by line number — and the tool refuses an edit that would break the file
Runs one test and reports back: one failure, here it is
```

**STRUCTURAL:** the three rows sit at the same three heights in both panels
(`grid-template-rows: repeat(3, 88px)`, hairline above rows 2 and 3), so they read across.

**VERBATIM** — both shell transcripts, demoted to a small dimmed strip under the label
`What that looks like in practice`. Left, rust-ruled:

```
$ cat src/very_long_file.py
# ...900 lines scroll past...
$ sed -i 's/foo/bar/' file.py
# did that even apply?
$ python -m pytest
# 4000 lines of output
```

Right, blue-ruled:

```
open src/parser.py 120
# shows 100 lines, with numbers
edit 132:135
# re-lints, refuses if syntax breaks
run_tests tests/test_parser.py
# 1 failure, summarised
```

Panel captions, `margin-top: auto`:

```
The agent burns context reading noise, edits blind, and cannot tell whether it succeeded.
Bounded output, line-addressed edits, and a guardrail that rejects a broken edit before it lands.
```

Bottom line, gold band, 44px:

```
Build a better workplace for the agent, not a better prompt.
```

**Speaker notes (as delivered):**

> 10:15–11:45
>
> The SWE-agent claim was not "we have a better model" and not "we found a better prompt." It was that agents need THEIR OWN INTERFACE — an Agent-Computer Interface, deliberately echoing human-computer interface.
>
> Without a purpose-built interface: it reads an entire nine-hundred-line file to change one line of it. It makes the change blind — nothing tells it whether the edit applied. It runs the tests, gets four thousand lines of output, and no verdict. Every one of those is a bad interaction, and none of them are the model's fault.
> With one: it opens only the hundred lines around the part it needs. It edits by line number, and THE TOOL REFUSES AN EDIT THAT WOULD BREAK THE FILE — so a whole category of failure never reaches the transcript. It runs one test and reports back: one failure, here it is.
>
> Same model. Substantially more capable agent.
> BUILD A BETTER WORKPLACE FOR THE AGENT, NOT A BETTER PROMPT.
> Why this matters for a research audience: "is the model good enough for my work?" is usually the wrong question. The right question is "have I given it a decent way to interact with my work?" And that second one is entirely in your hands.

---

## Slide 9 — 2025–2026

`data-label: 09 2025–2026` · `data-screen-label: 09`

**Layout:** era archetype, identical geometry to slide 4.

**Headline:** 2025–2026
**Subtitle:** production stacks, standards, and security

**FIGURE:** `timeline_era5` — era 5 lit.

**Plain-language line:**

```
The hard part is no longer capability. It is control.
```

**Content** — `What happened`:

```
Agents SDKs; Claude Code; Codex        — agents as products
MCP → Agentic AI Foundation            — Dec 2025            ← bracketed
A2A v1.0                               — under the Linux Foundation
Tool poisoning, prompt injection       — least privilege
```

> `Codex` survives here on purpose. `cleanup/CLEANUP.md` §1.1 removed Codex everywhere it appeared
> as part of a working setup, but kept it on this slide: editing a history slide to match one
> person's toolchain would be revisionist.

**Callout** — `The problem it opened`:

```
The question is no longer autonomy. It is control: inspectable, composable, secure, useful.
```

**VERBATIM** — citation footnote:

```
AAIF formed 2025-12-09 (MCP, goose, AGENTS.md) · A2A v1.0.0 tagged 2026-03-12, v1.0.1 2026-05-28 · verified 2026-07-29
```

**Speaker notes (as delivered):**

> 11:45–12:30
>
> Which brings us roughly to now. Two things characterise the last eighteen months.
>
> First, the infrastructures — agent SDKs from the major labs, coding agents as real products, long-running tasks, real capability.
> Second, the standards. In December 2025 the Linux Foundation formed the Agentic AI Foundation, and MCP was donated into it — alongside OpenAI's AGENTS.md project. Three organisations who compete with each other putting their agent plumbing into a neutral home. The agent-to-agent protocol hit version 1.0 with cryptographically signed agent cards, so one agent can verify another's identity.
>
> In parallel, the security literature caught up — tool poisoning, prompt injection, privilege escalation through agent tooling.
>
> So the problem today is not "how autonomous can we make it." IT'S HOW DO WE KEEP IT INSPECTABLE, COMPOSABLE, AND SECURE WHILE IT DOES REAL WORK.

---

## Slide 10 — The shift

`data-label: 10 The shift` · `data-screen-label: 10`

**Layout:** before/after. Headline only, no subtitle. Two equal panels either side of a 120px arrow
column at `top: 300px`; a centred two-line payoff at `top: 800px`. Left panel hairline-bordered and
entirely muted; right panel carries the 3px cyan top rule and is set in ink at weight 600.

**Headline:** The shift that this whole talk rests on

**FIGURE:** `pivot_environments` — the two panels and the arrow.

**Content** — left panel, then right panel, with a 44px `→` between them:

```
2020–2023
Make the prompt better.
Prompt engineering, few-shot examples, magic phrasing.
```

```
2024–2026
Make the environment better.
Interfaces, tools, memory, rules, orchestration, review.
```

**STRUCTURAL:** the two 44px statements are the same size; only weight and colour separate them.
The past is *lighter*, not smaller.

Bottom block, centred:

```
The model became a component.
Everything you are about to see is scaffolding around a component you do not control.
```

**Speaker notes (as delivered):**

> 12:30–12:45
>
> So here is the whole history in one slide.
>
> Between roughly 2023 and 2025, the field moved from MAKE THE PROMPT BETTER to MAKE THE ENVIRONMENT BETTER.
>
> THE MODEL BECAME A COMPONENT. The rest of this talk is about scaffolding around the only component we don't control.

---

## Block style notes

- Every era slide is the same slide with one chip lit. Nothing else moves.
- The plain-language line is the primary content and sits above the `What happened` list, set two
  steps larger than the list items. The list is evidence for it, not a replacement.
- Exactly **one** item per era carries the cyan bracket. Two would say nothing.
- Citation footnotes are pinned to the same baseline on all five era slides and stop short of the
  right frame (`right: 500px`) so they never collide with the gold callout.
- Slide 8 keeps both shell transcripts, but they are demoted: 23px mono, muted, under a label that
  says they are illustrative. They are evidence that the plain-language rows above them are not a
  simplification, per `cleanup/CLEANUP.md` §1.2.

---

# Figure specs as built

## How to read this file

- **VERBATIM** — quoted from a real file, a real error message, or official documentation.
  Reproduced character for character. Do not fix spelling, expand abbreviations, or tidy syntax.
- **STRUCTURAL** — a layout property that carries meaning. Restyle freely, preserve the property.
- Lit = `#8BCED8` fill with an ink label at weight 600. Dimmed = `#FAF8FB` with a `#D8CEDC` hairline
  and a `#5C5560` label at weight 400 — *lighter, not darker*.

## `timeline_era1` … `timeline_era5` — slides 4, 5, 6, 7, 9

One rail, five placements, one chip lit each time.

Geometry, identical on all five slides:

- container at `left: 128px; right: 128px; top: 300px`
- a 2px `#5C5560` rail drawn behind the chips at `top: 41px`, inset `left: 208px; right: 208px`
- a five-column grid, `column-gap: 56px`
- each chip: full column width, 84px tall, `border-radius: 9999px`, `padding: 0 32px`, era label
  32px inside it, and a 26px description beneath it capped at 380px with matching 32px padding

Chip labels and descriptions:

```
2017–2020    foundation models become general-purpose text engines
2022         instruction following and reasoning prompts
2023         the first agent boom
2024         agent-computer interfaces and stateful orchestration
2025–2026    production stacks, standards, and security
```

**STRUCTURAL:** rail geometry is identical across all five slides. The lit chip's description also
switches from muted to ink — the description is part of the lit state, not just the chip.

Each era slide additionally carries its plain-language line, its `What happened` list with one
bracketed item, its gold `The problem it opened` callout, and its dated citation footnote. All of
that content is on the slide entries above.

## `aci_interface` — slide 8

**Must communicate:** the same model, in two different workplaces, and that the difference is the
workplace.

Two panels at `top: 300px`, `1112px` each, 80px gutter, `align-items: stretch`. Left = hairline box,
40px padding. Right = 3px `#1E646E` top rule, no border, 40px padding. Each panel, top to bottom:

1. a 20px uppercase muted panel label
2. three rows in `grid-template-rows: repeat(3, 88px)`, hairline above rows 2 and 3, 32px ink text
3. the label `What that looks like in practice`
4. the transcript strip: `#F2EDF4`, `border-radius: 0 8px 8px 0`, a 3px left rule — `#90453C` on the
   left panel, `#1E5F90` on the right — mono 23px muted, one `white-space: pre` line per line
5. a 26px caption at `margin-top: auto`, muted on the left and ink on the right

Payoff band at `bottom: 168px`, full frame width: `#F6E75F` with a 3px `#665C00` left rule,
`border-radius: 0 12px 12px 0`, `padding: 32px 40px`, text at 44px ink.

## `pivot_environments` — slide 10

Two panels in a `1fr 120px 1fr` grid, `align-items: stretch`, with a 44px muted `→` centred in the
middle column. Left panel hairline-bordered; right panel with the 3px cyan top rule. Each panel:
a 20px uppercase muted date range, a 44px statement, a 32px supporting line capped at 960px.

**STRUCTURAL:** both statements are 44px. Left is weight 400 muted; right is weight 600 ink.

The closing block at `top: 800px` is centred text: a 76px line and a 44px muted line capped at
1700px.

---
