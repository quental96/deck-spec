> **Scrubbed copy.** This revision brief is from the delivered package. References to the speaker's own
> unpublished projects and images have been generalised; the revision *method* is unchanged. Slide
> numbers are those of the first draft unless a section says otherwise.

# Revision pass — Beyond the Model

A first version of this deck exists and is good. This file is the revision brief: what to change,
where, and why. Everything not named here stays as built.

**Keep `DESIGN.md` exactly as it is.** Palette, type scale, spacing, archetypes, lit-vs-dimmed —
none of that is in question. This pass is about *comprehensibility*, not style.

## Why these changes

The audience is researchers, not software engineers. Tested against that audience, the first
version has one root cause behind almost every problem: it explains the system in the vocabulary of
the people who build it — shell commands, config files, two competing CLI vendors — rather than the
vocabulary of the people who need to use it. Four consequences, and this pass fixes all four:

1. Two products are being taught at once (Claude Code and Codex) when one would do.
2. Terminal syntax is load-bearing on slides where the *idea*, not the syntax, is the point.
3. Several slides are text in a box where a schematic would carry more.
4. One section walks through my personal setup where it should be teaching a pattern.

There is also a new closing section, because the story of how this deck got made turned out to be
the best single demonstration of the thing the talk is arguing.

---

# 1. Global changes

## 1.1 One product, two surfaces: CLI vs app

**Remove Codex everywhere it appears as part of a working setup.** Replace the
Claude-Code-versus-Codex framing with **Claude Code (terminal) versus the Claude app (desktop and
web)**. Same account, same layers, two different places to meet them. That contrast teaches the
Interface layer far better than a vendor comparison, and it halves what the room has to hold.

Codex appears in five places. Handle them differently:

| Where | Now | Change to |
|---|---|---|
| Slide 9, `timeline_era5` | `Agents SDKs; Claude Code; Codex` | **Keep as is.** This is a factual timeline of the field, and editing a history slide to match my toolchain would be revisionist. It is one word in a list. |
| Slide 12, `stack_substrate` | `~/.codex/config.toml` excerpt beside the Claude one | Replace with the Claude app equivalent — see §3.1 |
| Slide 19 (was 20), `two_levels` | `claude   # or codex`, twice | Drop `# or codex`. See §4.1 |
| Everywhere else | — | Remove |

## 1.2 Terminal content gets a plain-language layer

Not deletion — **translation**. The rule for every slide carrying commands, file paths, or config
syntax:

> The plain-language statement is the primary content, set at readable size. The real syntax may
> stay, smaller and de-emphasised, as evidence that the plain-language version is not a
> simplification. Never the other way around.

Someone who has never opened a terminal must be able to follow the slide from the large text
alone. Someone who lives in a terminal should still see the real thing and believe it.

Where this applies, in priority order: **slide 8** (the worst offender — §2.2), slides 12–15
(§3.1), slide 19 (§4.1), slide 21 (§4.4), slide 32 (§5.2).

Two vocabulary fixes throughout the deck:

- **"repository"** → on first use, write **repository (or just: project folder)**. In all later
  prose use **project**. Researchers in this room have projects; many do not have repos.
- **"the second brain"** → this planning level has three names in circulation and the room will
  meet all three eventually. Name all three once, on slide 19, then pick one and stay with it.
  See §4.1.

## 1.3 More schematics, less text-in-a-box

Several slides currently use a monospace block as their main visual. A monospace block is not a
figure; it is a paragraph wearing a costume. On the following slides, promote a small diagram to
the primary visual and demote the text block to supporting evidence:

- Slides **12, 13, 14, 15** — right-hand column (§3.1)
- Slide **8** — both panels (§2.2)
- Slide **32** (was 34) — the two code boxes (§5.2)

Where a new figure is needed, it is specified in the relevant section below.

## 1.4 One correctness fix

`blackbox_vs_stack` (slide 2) says "nine stacked bars" and then lists eight — `Research` is
missing. Add it at the top, above `Orchestration`. Nine bars, matching the stack used on slides
11–17. The count is stated aloud in the script and is the whole title of block 2.

## 1.5 Speaker notes travel with the slides

The speaker notes now live in the deck itself, so they are part of this pass rather than something
handled elsewhere. Four things:

- **Deleted slides:** remove the notes for old slide 19 and old slide 33 along with the slides.
  One idea from old slide 33 must survive in speech — see §5.1.
- **Renumbering:** every surviving note stays attached to its own slide. Use §7 to check nothing
  has drifted onto a neighbour.
- **Changed slides:** where this pass changes what is *on* a slide, the note must stop describing
  the old version. That affects slides 8, 12, 13, 14, 15, 19, 20, 21 and 32.
- **The three new slides** have no notes yet. Draft them from §6.6, which gives the substance and
  the rough duration for each.

Everything else in the notes is unchanged. They are a script written to be spoken at roughly 150
words per minute — match that register rather than writing bullet points.

---

# 2. History (slides 4–10)

The era slides are dense and evenly weighted, which means nothing stands out. Two changes.

## 2.1 Every era gets one plain sentence and one highlighted item

Each of `timeline_era1` … `timeline_era5` currently carries a "What happened" list of three or four
equal-weight items. Change both parts:

**Add** a single plain-language line per era, above the list, explaining what changed *for someone
who does not build software*. Set it larger than the list items. Use these exactly:

```
era1  2017–2020   Computers got good at language. You could now ask in words instead of coding.
era2  2022        Asking in words started working well enough that everyone tried it at once.
era3  2023        People stopped asking for answers and started asking for work to be done.
era4  2024        The realisation: give it a proper workspace, not a cleverer question.
era5  2025–2026   The hard part is no longer capability. It is control.
```

**Mark exactly one item in each "What happened" list as the one that mattered** — a lit treatment,
a marker, extra weight, your call, but visually unmistakable and consistent across all five
figures. The others stay legible but recede. The ones to mark:

```
era1  GPT-3 — prompting becomes the interface
era2  ChatGPT — LLMs go mainstream
era3  Toolformer / ReAct — reason, act, observe
era4  SWE-agent — the Agent-Computer Interface
era5  MCP → Agentic AI Foundation (Dec 2025)
```

Everything else on these figures — the rail geometry, the "problem it opened" callouts, the
verbatim citation footnotes — is unchanged. **The rail must still be geometrically identical across
all five.**

## 2.2 Slide 8 is the priority fix in this block

Slide 8 is the hinge of the whole talk — *a purpose-built interface beats a better prompt* — and it
is currently unreadable to a non-programmer. Both panels are raw shell transcripts, and one of them
turns on knowing what `sed -i` does.

Keep the two-panel structure and the payoff line. Replace the *primary* content of each panel with
plain capability statements. Keep the shell text as a small, de-emphasised strip at the bottom of
each panel, labelled `what that looks like in practice` — it is the evidence, not the lesson.

**Left panel — `WITHOUT A PURPOSE-BUILT INTERFACE`.** Three rows, each a plain statement:

```
Reads an entire 900-line file to change one line of it
Makes the change blind — nothing tells it whether the edit applied
Runs the tests, gets 4,000 lines of output, and no verdict
```

Then the existing shell block, small and dimmed, under `what that looks like in practice` —
**VERBATIM**, unchanged:

```
$ cat src/very_long_file.py
# ...900 lines scroll past...
$ sed -i 's/foo/bar/' file.py
# did that even apply?
$ python -m pytest
# 4000 lines of output
```

Caption, unchanged: *The agent burns context reading noise, edits blind, and cannot tell whether it
succeeded.*

**Right panel — `WITH ONE`.** Same three-row treatment, deliberately parallel to the left so the
comparison reads across:

```
Opens only the 100 lines around the part it needs
Edits by line number — and the tool refuses an edit that would break the file
Runs one test and reports back: one failure, here it is
```

Then, small and dimmed under `what that looks like in practice` — **VERBATIM**, unchanged:

```
open src/parser.py 120
# shows 100 lines, with numbers
edit 132:135
# re-lints, refuses if syntax breaks
run_tests tests/test_parser.py
# 1 failure, summarised
```

Caption, unchanged: *Bounded output, line-addressed edits, and a guardrail that rejects a broken
edit before it lands.*

Payoff line, unchanged and still the most prominent thing on the slide: **Build a better workplace
for the agent, not a better prompt.**

**STRUCTURAL:** the three rows must sit at the same three heights in both panels, so the eye
compares row against row. The right panel stays visibly calmer than the left.

---

# 3. The nine layers (slides 11–19)

## 3.1 The right-hand columns become concept diagrams

On slides 12–15 the right column is currently raw file content. Restructure each into three parts,
top to bottom:

1. **A small schematic** — the primary visual, showing the *shape* of the layer.
2. **One plain-language line** — what it means for your work.
3. **The real excerpt** — smaller, dimmed, under a heading like `on this laptop`. Keep every
   character VERBATIM; these are real files and are the credibility of the block.

The schematics, one per slide:

**Slide 12, Substrate.** Two panels labelled `TERMINAL` and `APP`, one setting travelling across
both. This replaces the Codex comparison and is where the CLI-versus-app framing gets introduced.

```
TERMINAL                          APP
~/.claude/settings.json           a model picker in the interface
{ "model": "opus[1m]",            the same choice, the same account,
  "effortLevel": "high" }         no file to edit
```

Plain line: *The same two decisions — which model, how hard it thinks — in two different places.*
Keep the existing local-model point as a third element: *plus a small model running on this machine
for work that does not need a frontier one.*

**Slide 13, Context.** A document feeding into a work session, with a barrier on one side. The
`AGENTS.md` heading list stays as the dimmed excerpt.

Plain line: *A short document in the project that the agent reads before it touches anything.*
Keep the caption exactly as it is — *Out Of Scope is the section that does the work* — it is the
line the slide exists for.

**Slide 14, Action.** Two clearly separated things with a labelled relationship: `TOOLS — what it
can reach` and `SKILLS — how to use them well`. The `docs/specs/mosaic-intake/` tree becomes the
dimmed excerpt.

Plain line: *Four short documents per piece of work: what, how, the steps, and the proof.*
Keep the caption unchanged.

**Slide 15, Coordination.** This has the deck's most jargon-heavy content — a JSON hooks block —
and needs the most work. Recast the hooks as plain event rows, primary:

```
when a session starts     restore where I left off
when it asks permission   log what it wanted and why
when it stops             save the state for next time
```

Then the JSON keys as the dimmed excerpt — **VERBATIM**:

```
~/.claude/settings.json — hooks
"SessionStart"
"PermissionRequest"
"Stop"
```

Keep `hub = control plane / repo = execution plane` as a second element, and apply §1.2's
vocabulary fix: **project = execution plane**.

Plain line: *The same workspace, reached from a terminal, an editor, a browser or a phone — and it
remembers.*

## 3.2 Add the app to the layers where it exists

Where a layer is genuinely reachable from the Claude app, say so — one short marker per layer, not
a whole second column. Be accurate: **Knowledge, Tool, Skill, Interface and Orchestration** all
exist in the app. **Governance in the permission-mode sense is CLI-only** — do not invent an app
equivalent. Slide 21 already carries that caveat (§4.4).

## 3.3 Delete slide 19

`stack_families`, the four-families recap. Slide 17 already does the summarising work and does it
better. It was already marked as the first cut in the script. Remove the slide; the figure is no
longer needed.

## 3.4 Slide 18 is unchanged, and stays the most important slide in the deck

`routing_rule` keeps its extra visual weight. Nothing in this pass touches it. Note that §4.3
changes slide 20 specifically so that it stops competing with this slide.

---

# 4. How to set it up (slides 19–23 after renumbering; 20–24 before)

Two problems in this block: it teaches my personal setup where it should teach a pattern, and its
second slide duplicates slide 18.

## 4.1 Slide 19 (was 20) — teach the pattern, not my repo

`two_levels` currently reads as a tour of *my* research hub. Generalise it. The pattern is what
transfers; my instance of it already gets a whole slide in the next block (slide 24, the hub) and
does not need to appear twice.

**Name all three names for the planning level, once, then commit to one.** Put them on the panel
header:

```
THE PLANNING LEVEL
also called: a second brain · an LLM wiki · a research hub
```

Then use **second brain** for the rest of the deck. (`LLM wiki` is Karpathy's term for the same
idea and some of the room will have met it first; naming it costs one line and prevents the "is
that the same thing?" question.)

**Replace the command blocks with process steps.** Left panel, `THE PLANNING LEVEL` /
*Decide what matters.*:

```
1  open the planning project — notes, queues, decisions, deadlines
2  ask: what matters this week? which project owns it? is it paper-shaped yet?
3  leave with one job and the name of the project it belongs in
```

Small and dimmed beneath, under `in the terminal`:

```
cd research-hub
claude
```

Right panel, `THE IMPLEMENTATION LEVEL` / *Do one thing.*:

```
1  open the project that owns the work — code, data, tests, specs
2  ask for the one change, run the narrow test, read the diff
3  report the outcome back up to the planning level
```

Small and dimmed beneath, under `in the terminal`:

```
cd my-project
claude
```

**Make the non-code case explicit**, because most of this room does not primarily write code. Add a
third element, small, spanning the bottom:

```
The same split works with no code involved:
plan the paper at the planning level, draft the figure in the folder that holds the data.
```

Keep the `dispatch` / `report back` arrows between the panels — the loop is still the point. Keep
the rule in monospace, given prominence, unchanged except for one word: **Plan across projects in
the second brain. Implement inside the target project.**

## 4.2 Slide 22 (was 23) — neutral naming

`skeletons` uses my real directory names. Change the left tree's root from `research-hub/` to
`planning-project/` and keep the rest. The caption stays. This slide is still cut-eligible if time
runs short.

## 4.3 Slide 20 (was 21) — rebuild it so it stops repeating slide 18

This is the real problem in this block. Slide 18 is a four-row lookup table ending in
`AGENTS.md / skill / MCP / prompt`. Slide 21 is a four-row lookup table ending in
`slash commands / project memory / skills / MCP`. Same four destinations, same shape, fifteen
minutes apart. The room reads the second one as a slide they have already seen and stops paying
attention.

**Do not delete it — change what it is about.** Slide 18 answers *where does this belong?* Slide 20
should answer *what does it cost you?* That is the argument currently buried in a speaker note, and
it deserves the slide.

**New figure, replacing `custom_layers`. Working name `commitment_axis`.** Not a table. A
two-dimensional plot, or a ramp with a second dimension marked — anything that is visibly *not*
another lookup table.

The two axes:

- **How long it lasts** — one session → forever
- **What it costs you in context** — nothing → paid on every single session

Four items placed against those axes:

```
a prompt, or a slash command    lasts: this session      costs: nothing
a skill                         lasts: forever           costs: only when used
MCP                             lasts: forever           costs: its tool list, always
AGENTS.md / CLAUDE.md           lasts: forever           costs: every session, forever
```

The insight the placement must make visible: **a skill and an AGENTS.md rule last exactly as long
as each other, but one is free until you use it and the other is billed on every session you ever
run.** That is the whole reason to prefer a skill, and it is invisible in a four-row table.

Supporting line, small: *`.claude/commands/deploy.md` and `.claude/skills/deploy/SKILL.md` both
give you `/deploy`. The skill's body loads only when it runs.*

Bottom line, replacing the old one: *Start with a prompt. Promote it to a skill when you have
repeated yourself three times. Put it in AGENTS.md only if it must be true every single time.*

**STRUCTURAL:** two dimensions, visibly. If it collapses back into a single ordered list it has
become slide 18 again and the slide has failed.

## 4.4 Slide 21 (was 22) — mark it as terminal-only

`permission_dial` is the densest slide in the deck and a reference slide people photograph. Keep
every verbatim string, the row order, and the danger marking on `bypassPermissions`. Two additions
only:

- A plain-language line above the table: *How much it is allowed to do before it stops and asks
  you.*
- A small honest marker: `terminal only — the app handles approvals differently`. Do not fabricate
  an app column here.

---

# 5. Where it breaks (slides 32–33 after renumbering; 33–35 before)

## 5.1 Delete slide 33 — the arbiter loop

`arbiter_loop`, *Verification is the new bottleneck*. It is too abstract for the position it
occupies: it arrives straight after eight concrete screenshot-led slides and asks the room to
follow a three-agents-and-an-arbiter diagram with no instance in front of them. Cut the slide and
the figure.

**One thing must move.** Slide 33 carried the `roadmap_5` block divider. Attach `roadmap_5` to
whichever slide now opens this block — that is slide 32 (cost and context). If slide 32 is dropped
for time, `roadmap_5` moves to slide 33 (safeguards). The block must not open without its divider.

The idea itself is not lost: *whatever grades the work should not be able to do the work* stays in
the spoken script, and the close keeps *let something with no edit access grade the work* on a
slide.

## 5.2 Slide 32 (was 34) — plain language in the two boxes

Keep the stacked bar and its schematic labelling exactly as specified, including the warning that
its proportions are illustrative rather than measured. Only the two code boxes change — drop the
`#` comment syntax and set them as plain instructions:

```
BEFORE YOU CLEAR THE CONVERSATION        SPEND THE EXPENSIVE MODEL WHERE IT COUNTS
Ask for a summary first: the goal,       A small local model for renaming and
the files changed, the commands run,     searching. A frontier model for design
the test results, what is still open,    decisions and real debugging.
and the exact next step.
```

Bottom line unchanged: *Context rot is real at any window size. A bigger window is not a strategy.*

## 5.3 Slide 33 (was 35) — unchanged

The safeguards slide keeps every verbatim string, the four-row matrix with its precise wording
(*probably not safe* stays *probably*), the rust and green treatment, and the instruction not to
name the project. Nothing in this pass touches it.

---

# 6. New closing section — how this deck was made

Three new slides between the safeguards slide and the close. This is the coda, and it is the best
demonstration in the talk: the deck is itself an artifact of the system the deck describes.

**The timeline these slides depend on, and it is tight enough to be the point:**

```
Tuesday evening    the accident. First draft of this deck destroyed.
Wednesday afternoon   the whole thing rebuilt.
Thursday           this talk.
```

Use the day names on the slides. They are more vivid than a count of hours and the room can do the
arithmetic themselves.

## 6.1 The divider

**Do not add a sixth station to the roadmap rail.** The five-station geometry is identical across
six existing figures and that constancy is doing real work. Instead, a distinct coda treatment: the
full rail with all five stations shown as complete, and a single off-rail marker set apart from it:

```
and one more thing
```

Slide 3's five-part promise stays as it is. This section is better unannounced — the first slide of
it is a joke and the joke needs surprise.

## 6.2 New slide 34 — the accident

Almost no text. The image carries it and the speaker tells the story.

**Headline:** none.

**IMAGE:** a stick-through-a-bicycle-front-wheel image, **uploaded with this brief**. Use it as
supplied — full-bleed, or large and centred. Do not redraw it, and do not add a frame, a caption
box, or a drop shadow to it.

One line, bottom of the slide:

```
Tuesday evening, I put a stick through my own front wheel.
```

Then, smaller:

```
Broken laptop. First draft of this deck: gone.
```

**STRUCTURAL:** this is the only comic slide in the deck. Give it space and do not decorate it. The
next slide is the payoff and this one must not pre-empt it — in particular, do not put the rebuild,
the timeline, or any mention of recovery on this slide.

## 6.3 New slide 35 — what made the rebuild survivable

**Headline:** Rebuilt yesterday afternoon
**Subtitle:** Because it was never a deck. It was markdown in a project folder.

A three-beat timeline, small, along the top of the slide — this is what makes the headline land:

```
Tue evening  draft destroyed  →  Wed afternoon  rebuilt  →  Thu  this talk
```

**FIGURE:** `deck_pipeline` — full-bleed. A production chain, left to right, four stages. This
figure is the point of the whole section and should be the most carefully drawn new thing in the
pass.

```
1  THE SPEAKER'S NOTES              2  AN AGENT IN A TERMINAL
   Notion                          Claude Code, in this project folder
   the history document            reads the Notion pages directly
   the taxonomy document           re-derives every number from git
   the CLI guide                   and the filesystem, not from memory
   the meetup ideas page           renders 37 diagrams from one script
                                   renders the evidence images in Blender

3  SEVEN MARKDOWN FILES         4  A DESIGN TOOL IN A BROWSER
   a design system                 claude.ai/design
   a brief                         one block per message
   six content blocks              the slides you are looking at
   a speaker script
   a sources file
```

Then, given prominence as the line the section exists for:

```
The draft was gone. The inputs were not.
```

And beneath it, smaller:

```
Nothing in that chain is a proprietary file format. That is why one afternoon was enough.
```

**STRUCTURAL:** stages 1→2→3→4 read as one directed chain. Stage 3 is the pivot — the moment the
research becomes portable text — and should carry the most visual weight. Stage 4 is deliberately
the smallest box: the design tool is the last mile, not the work.

**Do not frame this as a backup story.** Nothing was restored from a copy. The draft was genuinely
lost; what survived was the speaker's notes, the projects the evidence comes from, and a pipeline that
could be run again. That distinction is the entire argument of the slide, and "I had a backup" is
the misreading to design against.

## 6.4 New slide 36 — the callback

The strongest way to close the argument: the nine-layer stack returns, one last time, annotated
with what each layer actually was in making this deck.

**Headline:** This talk used all nine
**Subtitle:** Which is the only reason it exists

**FIGURE:** reuse the nine-bar stack — **same bars, same positions, same geometry as slides
11–17.** All nine lit. Each bar annotated with one short phrase:

```
Research         this talk
Orchestration    seven blocks, built one message at a time
Interface        a terminal for the content, a browser for the slides
Skill            plan before writing; one template, six blocks
Tool             Notion, git, the filesystem, Blender
Governance       plan mode first; every number re-derived, never recalled
Knowledge        the speaker's own notes, read directly
Token            split into blocks so no single step carried the whole deck
Runtime          one model choice, made once, in one config file
```

**STRUCTURAL:** all nine lit, and the geometry identical to every earlier stack figure. The room
has watched the lit band travel up this shape for ten minutes; this is the first and only time the
whole thing is lit at once. That is the payoff, and it only works if the bars have not moved.

Bottom line:

```
The model was one line of that list.
```

## 6.5 The close is unchanged and stays last

`close_thesis`, now slide 37, keeps every word and keeps the most space of any slide in the deck.
Hold it through questions.

## 6.6 What to say over the three new slides

The substance for the notes on slides 34–36, per §1.5. Write them as script, at roughly 150 words
per minute, in the register of the existing notes. Total for the coda: about three minutes.

**Slide 34 — the accident. ~30 seconds, and mostly a pause.**

Tuesday evening, riding home, a branch went through the front wheel and I went over the
handlebars. I am fine. The laptop was not fine. Beat — and then: what was on it was the first
version of this deck. Let the room laugh; do not talk over it. Do not explain the point yet.

**Slide 35 — the rebuild. ~75 seconds, the substance of the coda.**

What was lost and what was not. The draft was gone — no backup, no recovery. What still existed was
everything the draft had been made *from*: the speaker's own notes in Notion, the projects that every
number in this talk was measured from, and a way of working that could simply be run again. So
Wednesday afternoon was enough: read the notes back out of Notion, re-derive every figure from the
projects themselves rather than from memory, re-render the diagrams from the one script that draws
them, re-run the applications for the screenshots, and hand the result to a design tool one section
at a time. Land on the distinction: **this is not a story about having a backup.** It is a story
about the difference between a deck and the thing a deck is generated from. Everything in that
chain was plain text or a repeatable step, and that is the only reason the arithmetic worked.

**Slide 36 — the callback. ~45 seconds, and it is the last thing before the close.**

Walk the nine bars, fast, one clause each — not a list read aloud, a recognition. The room has
watched this shape for ten minutes with one band lit at a time; this is the first time all nine are
lit, and it is because a bike accident forced a clean re-run of the whole system in one afternoon.
Then the last line, slowly: **the model was one line of that list.** Then straight into the close.

---

# 7. New slide numbering

Two deletions, three additions: **36 slides → 37**.

| Was | Now | |
|---|---|---|
| 1–18 | 1–18 | unchanged |
| **19** | — | **deleted** — families recap, §3.3 |
| 20 | 19 | two levels — rewritten, §4.1 |
| 21 | 20 | now the commitment axis, §4.3 |
| 22 | 21 | permission modes, §4.4 |
| 23 | 22 | skeletons, §4.2 |
| 24 | 23 | AGENTS.md rules — unchanged |
| 25–32 | 24–31 | success stories — unchanged |
| **33** | — | **deleted** — arbiter loop, §5.1 |
| 34 | 32 | cost and context, §5.2 — now carries `roadmap_5` |
| 35 | 33 | safeguards — unchanged |
| — | 34 | **new** — the accident |
| — | 35 | **new** — the rebuild pipeline |
| — | 36 | **new** — the nine-layer callback |
| 36 | 37 | close — unchanged, still last |

---

# 8. What must not change

- **`DESIGN.md` in full.** Palette, type scale, spacing, radius, elevation, archetypes, and the
  lit-vs-dimmed rules. This pass proposes no style changes at all.
- **Every string marked VERBATIM**, including the ones being demoted to dimmed evidence. They are
  quoted from real files, real error messages, and current official documentation. Do not fix
  spelling, expand abbreviations, or tidy syntax. `opus[1m]` is real.
- **The five screenshots and renders** of the speaker's own projects, used as supplied (the files are
  omitted from this repository; see `../final/assets/OMITTED.md`). Crop and scale only. No device frames, drop shadows, or
  browser chrome.
- **The timeline rail geometry** across slides 4–9, and **the nine-bar stack geometry** across
  slides 11–17 and the new slide 36. Both are load-bearing.
- **Slides 2, 8, 17, 18, 31 and 37** are the argument. Slide 8 is being rewritten by §2.2 but its
  role and its payoff line are fixed.
- **The success-stories block (24–31)** is untouched by this pass.
- **Slide 33 (safeguards)** does not name the project.

---

# 9. Timing

The deck was measured at **42.4 min** of script in full, 38.3 with the five tier-1 cuts, 33.0 with
the tier-2 trims as well. This pass changes that:

```
−1.5 min   old slide 33 deleted
−0.4 min   old slide 19 deleted
+3.0 min   the new coda (slides 34–36)
```

So the full version now runs a little over **44 minutes**, tier-1 cuts land near **40**, and tier-1
plus tier-2 near **35**. That is drifting away from the 30-minute floor, so:

- **The coda is not cut-eligible.** Neither is anything in §8.
- The two slides to drop next, in order, are **32** (cost and context — already tier-1) and **26**
  (three ways — already tier-2). Together that is roughly another 2 minutes.
- Old slide 33 was a tier-2 trim. Deleting it outright removes that lever, which is why the numbers
  above are tighter than they look.

Re-time from an actual word count once the notes are written — the figures above are arithmetic on
the old measurements, not a fresh count.

---

# 10. Not instructions — my own follow-up

One item, and nothing in this section is for you: `assets/src/make_diagrams.py` still renders
`stack_families` and `arbiter_loop`, and does not render `commitment_axis` or `deck_pipeline`. Only
matters if I want local reference renders of the two new figures.
