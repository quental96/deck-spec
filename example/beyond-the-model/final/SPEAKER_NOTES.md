# Speaker notes — Beyond the Model (as delivered)

The notes actually carried in the deck, transcribed verbatim from each slide's
`data-speaker-notes` attribute in `Beyond the Model.dc.html`.

**The deck is the source of truth, not this file.** The notes travel with the slides — that is
`cleanup/CLEANUP.md` §1.5, and it is how the delivered deck stores them. This file is a consolidated
copy for rehearsal, and the same text also appears under its own slide in the block files. If the
deck and this file ever disagree, the deck is right.

**These are cue notes, not a script.** The first version in `../initial/SPEAKER_NOTES.md` *(not carried into this repository)* was 6,360
words of continuous prose written to be spoken at 150 wpm. What shipped is different in kind: 3,578 words
across the 39 slides that were delivered, plus 631 words on the four that were not. Do not compute a
running time from the word count — at 150 wpm these notes would run about 24 minutes against slots
that span 41:45. The gap is speaking around the slides, which is what the notes are for.

Sentences in CAPITALS are the ones to land. They are capitalised in the deck itself, not added here.

---

## Timing

Slots are the deck's own, verbatim. Three things about them are worth knowing before you rehearse:

- **There is an unclosed 90-second gap.** Slide 31 ends at 37:45 and slide 32 opens at 39:15. That
  window belonged to the arbiter-loop slide, which `cleanup/CLEANUP.md` §5.1 deleted; the remaining
  slots were never re-timed around it. Either the gap absorbs an overrun or the timings after it run
  90 seconds early.
- **Slides 29 and 29b share the slot** 35:30–36:30. 29b was added after the timings were set.
- **The coda carries no slots at all.** Slides 34a, 34, 35, 36 and 37 were added the morning of the
  talk. Budget roughly 30s / 30s / 75s / 45s and whatever the close needs.

Four slides are marked `data-deck-skip` in the deck — they were cut from the live delivery, not
removed from the file. Their notes are kept below so the slides can be restored.

**Cut on the day:** 08 (Agent-Computer Interface), 20 (Five commands), 23 (AGENTS.md rules),
31 (What it did not do).

**Never cut:** 02, 17, 18, 33, and the whole of block 7. Slides 18 and 33 are worth overrunning.

Note that slide 08 and slide 31 were both on the first version's "never cut" list and were cut
anyway. That is the honest record of what happened, not a recommendation.

| Slide | Title | Slot | Words | |
|---|---|---:|---:|---|
| 01 | Title | 0:00–0:50 | 85 |  |
| 02 | Two mental models | 0:50–3:00 | 196 |  |
| 03 | Where we are going | 3:00–4:45 | 51 |  |
| 04a | How we got here | — | 27 |  |
| 04 | 2017–2020 | 4:45–6:15 | 165 |  |
| 05 | 2022 | 6:15–7:30 | 136 |  |
| 06 | 2023 | 7:30–9:00 | 187 |  |
| 07 | 2024 | 9:00–10:15 | 100 |  |
| 08 | Agent-Computer Interface | 10:15–11:45 | 205 | `[CUT]` |
| 09 | 2025–2026 | 11:45–12:30 | 134 |  |
| 10 | The shift | 12:30–12:45 | 47 |  |
| 11a | The nine layers | — | 24 |  |
| 11 | Nine layers | 12:45–14:45 | 137 |  |
| 12 | Substrate | 14:45–16:15 | 81 |  |
| 13 | Context | 16:15–18:00 | 47 |  |
| 14 | Action | 18:00–19:30 | 156 |  |
| 15 | Coordination | 19:30–20:45 | 184 |  |
| 16 | Research | 20:45–21:30 | 130 |  |
| 17 | Where the leverage is | 21:30–22:15 | 93 |  |
| 18 | The routing rule | 22:15–22:45 | 72 |  |
| 19a | How to set it up | — | 24 |  |
| 19 | Two levels | 22:45–24:15 | 174 |  |
| 20 | Five commands | 24:15–25:30 | 151 | `[CUT]` |
| 21 | Permission modes | 25:30–27:30 | 118 |  |
| 22 | Minimal skeletons | 27:30–28:15 | 66 |  |
| 23 | AGENTS.md rules | 28:15–28:45 | 113 | `[CUT]` |
| 24a | What it actually did | — | 13 |  |
| 24 | [project 1: the control layer] | 28:45–30:30 | 83 |  |
| 25 | [project 2] | 30:30–32:15 | 141 |  |
| 26 | Same data, three ways | 32:15–33:15 | 49 |  |
| 27 | Additive by construction | 33:15–34:00 | 55 |  |
| 28 | [project 3] | 34:00–35:30 | 94 |  |
| 29 | [project 3: the output] | 35:30–36:30 | 26 |  |
| 29b | [project 3: the final object] | 35:30–36:30 | 8 |  |
| 30 | The workflow underneath | 36:30–37:15 | 48 |  |
| 31 | What it did not do | 37:15–37:45 | 162 | `[CUT]` |
| 32a | Where it breaks | — | 9 |  |
| 32 | Cost and context | 39:15–40:15 | 138 |  |
| 33 | Safeguards | 40:15–41:45 | 204 |  |
| 34a | and one more thing | — | 38 |  |
| 34 | The accident | — | 48 |  |
| 35 | The rebuild | — | 103 |  |
| 36 | All nine | — | 87 |  |

Slide 37 (Close) is absent from the table: its notes could not be retrieved. See `README.md`
→ "The one gap in this package".

---

## Block 1 — Framing (0:00 → 4:45)

### Slide 01 — Title · 0:00–0:50

Hi everyone, I'm Quentin Tallon — I've been working in computational biology and cryo-electron tomography here at Scripps for a little over a year now.

My background is deep learning, but most of my work has been applied AI research, and so naturally, I'm very interested by this new agentic AI field. And so this talk is going to dive into what lies beyond the model in these new systems, and how you can utilize that to really boost their performance.

### Slide 02 — Two mental models · 0:50–3:00

I want to start by describing two very different mental models.

On the left: you type something in, something happens in a box you can't see, an answer comes out. Maybe you've learned some tricks about how to phrase the input. But fundamentally the interesting part is inside the box, the box belongs to somebody else, and progress just means waiting for a better box.
On the right is what is actually running when one of these tools works well for somebody. And this is my interpretation, obviously terminology and concepts are constantly evolving. Nine layers. And the model — the thing all the news is about, the thing with the version number — is the bottom one.

Here is the claim the rest of this talk defends. TWO PEOPLE USING THE EXACT SAME MODEL, ON THE SAME DAY, ON THE SAME PROBLEM, GET WILDLY DIFFERENT RESULTS — AND ESSENTIALLY ALL OF THAT DIFFERENCE LIVES IN THE OTHER EIGHT LAYERS. Not in the prompt. In the layers.

This changes what you should do with your time. The highest-return thing available to you is not tracking model releases. It's building the other adaptable layers you actually control.

### Slide 03 — Where we are going · 3:00–4:45

Five parts.

First, a little bit of history.
Second, the framework itself: those nine layers, grouped into four families.
Third, what to actually do. Four concrete suggestions.
Fourth, outputs. A couple projects from my own work, with real results.
And fifth, where it breaks.

Let's start with how we got here.

## Block 2 — How we got here (4:45 → 12:45)

### Slide 04a — How we got here

The rhythm of this chapter is going to be: WHAT HAPPENED, AND WHAT NEEDED FIXING. Every era solves the previous era's problem and opens a new one.

### Slide 04 — 2017–2020 · 4:45–6:15

An interesting starting point is in 2017, with the Transformer. The paper is called "Attention Is All You Need" and the contribution is architectural: an attention-only model, much more parallelisable than the recurrent models before it - scale became possible.

Then 2018 and 2019: BERT shows that a large pretrained model can be fine-tuned for many tasks with almost no architectural change, and GPT-2 makes open-ended generation feel qualitatively different. The key idea is REUSABLE FOUNDATION — you stop training a model per task.

Then 2020, GPT-3. "Language Models are Few-Shot Learners" showed that a large enough model can do a task FROM A NATURAL-LANGUAGE DESCRIPTION AND A COUPLE OF EXAMPLES, WITH NO GRADIENT UPDATES AT ALL.

That is the pre-agent moment. THE PROGRAMMING INTERFACE BECAME TEXT. And the instant that happened, a new engineering problem appeared: how do you tell a general-purpose model what to do, how do you get it enough context, and how do you know whether to trust what comes back?

### Slide 05 — 2022 · 6:15–7:30

2022 is when we start getting answers.

First, RLHF — the InstructGPT work. Making the base model bigger did not make it better at following what the user actually wanted. Those turn out to be different axes. That's the first hint that capability and usefulness are not the same thing.

Second, chain-of-thought prompting. What's important isn't the trick — it's that THE REASONING PROCEDURE BECAME A DESIGN OBJECT. Something you build, not something you wait for.

Third, LangChain appears and starts wiring models into applications. The first serious attempt at scaffolding.

And then in November, ChatGPT, and suddenly everybody cares.

But the problem this era opens: PROMPTING WORKS, AND IT IS DESPERATELY BRITTLE. The same request phrased slightly differently gives a different answer. You cannot build a research workflow on something that behaves differently on Tuesday.

### Slide 06 — 2023 · 7:30–9:00

2023 is the first agent boom: enormous enthusiasm followed by a lot of disappointment — which is where a good deal of the skepticism today still comes from.

Tool use becomes central. Toolformer looks at models learning when to call an external API. ReAct formalises the loop everything now uses: reason, act, observe, repeat. (Small aside if anyone checks: the ReAct paper is October 2022, but its influence lands through 2023.)

Then AutoGPT, March 2023: give it a goal, let it decompose, browse, write files, loop. Genuinely electrifying for about three weeks. And then it exposed every failure mode at once — infinite loops, confident hallucination, enormous cost, and a complete inability to stay focused.

Reflexion is the interesting response: agents improving by writing verbal reflections into memory rather than by updating weights. Learning without training. Then the multi-agent frameworks arrive.

The problem this opens: CAN WE GET FROM CHATBOT TO WORKER? The honest 2023 answer: yes, but only if we solve memory, tool access, supervision, state, and safety. Which is to say — only if we build the eight layers. They just didn't have names yet.

### Slide 07 — 2024 · 9:00–10:15

2024 is when it gets serious, and it's the year the framing changes.

SWE-agent / OpenHands present platforms where agents work the way a developer does: editing code, using a terminal, browsing, in a sandbox. Agent S goes after graphical computer use with hierarchical planning. Reasoning models become a major direction — spending compute at inference time, not only at training time.

And in November, MCP — an open protocol for connecting assistants to tools and data. A good first standard we desperately need.

The problem this opens: AGENTS NEED REAL INTERFACES, STABLE STATE, AND EXECUTION SANDBOXES. NOT BETTER PROMPTS.

### Slide 08 — Agent-Computer Interface · 10:15–11:45 `[CUT]`

**Not delivered.** This slide is marked `data-deck-skip` in the deck. The notes are kept so the slide can be restored.

The SWE-agent claim was not "we have a better model" and not "we found a better prompt." It was that agents need THEIR OWN INTERFACE — an Agent-Computer Interface, deliberately echoing human-computer interface.

Without a purpose-built interface: it reads an entire nine-hundred-line file to change one line of it. It makes the change blind — nothing tells it whether the edit applied. It runs the tests, gets four thousand lines of output, and no verdict. Every one of those is a bad interaction, and none of them are the model's fault.
With one: it opens only the hundred lines around the part it needs. It edits by line number, and THE TOOL REFUSES AN EDIT THAT WOULD BREAK THE FILE — so a whole category of failure never reaches the transcript. It runs one test and reports back: one failure, here it is.

Same model. Substantially more capable agent.
BUILD A BETTER WORKPLACE FOR THE AGENT, NOT A BETTER PROMPT.
Why this matters for a research audience: "is the model good enough for my work?" is usually the wrong question. The right question is "have I given it a decent way to interact with my work?" And that second one is entirely in your hands.

### Slide 09 — 2025–2026 · 11:45–12:30

Which brings us roughly to now. Two things characterise the last eighteen months.

First, the infrastructures — agent SDKs from the major labs, coding agents as real products, long-running tasks, real capability.
Second, the standards. In December 2025 the Linux Foundation formed the Agentic AI Foundation, and MCP was donated into it — alongside OpenAI's AGENTS.md project. Three organisations who compete with each other putting their agent plumbing into a neutral home. The agent-to-agent protocol hit version 1.0 with cryptographically signed agent cards, so one agent can verify another's identity.

In parallel, the security literature caught up — tool poisoning, prompt injection, privilege escalation through agent tooling.

So the problem today is not "how autonomous can we make it." IT'S HOW DO WE KEEP IT INSPECTABLE, COMPOSABLE, AND SECURE WHILE IT DOES REAL WORK.

### Slide 10 — The shift · 12:30–12:45

So here is the whole history in one slide.

Between roughly 2023 and 2025, the field moved from MAKE THE PROMPT BETTER to MAKE THE ENVIRONMENT BETTER. 

THE MODEL BECAME A COMPONENT. The rest of this talk is about scaffolding around the only component we don't control.

## Block 3 — The nine layers (12:45 → 22:45)

### Slide 11a — The nine layers

Next up is my description of these systems through nine layers. And again, these aren't strict definitions, everyone should have their own flexible interpretations.

### Slide 11 — Nine layers · 12:45–14:45

Here they are, bottom to top.

RUNTIME — which model, running where. TOKEN — what stays in context and what gets thrown away. KNOWLEDGE — what it remembers and can retrieve. GOVERNANCE — what it's allowed to do, and when it has to ask. TOOL — what it can reach and execute. SKILL — the reusable procedures it can invoke. INTERFACE — how you and it actually meet. ORCHESTRATION — how work gets routed, monitored, resumed. And RESEARCH at the top — hypotheses, literature, experiment planning.

I group them into four families, and I'll take them a family at a time. 

One framing note. They're all present in every session you have ever run, whether you configured them or not. IF YOU HAVEN'T CONFIGURED THEM, YOU'RE USING SOMEBODY'S DEFAULTS. That's the whole reason to know their names.

### Slide 12 — Substrate · 14:45–16:15

Substrate is Runtime and Token: which model, how it runs, and what stays in front of it.

Two commands reach both of them. /model chooses which model runs this session. /effort is how hard it thinks before it answers. This is what everyone seems to argue about, but its actually where we have the less control.

The Token layer is the one people underestimate. Everything competes for the same window: performance degrades as the window fills with material nobody is using. 

### Slide 13 — Context · 16:15–18:00

Context is Knowledge and Governance, and if you take one block away today, take this one.

Every project you work in should have an AGENTS.md with clear rules and base knowledge. And if you're scaling it, think about more detailed memory folders.

You write this down once.

### Slide 14 — Action · 18:00–19:30

Action is Tool and Skill, and there's an important distinction here: TOOLS ARE WHAT IT CAN REACH. SKILLS ARE HOW TO USE THEM WELL. A skill uses a tool.

I like to use four short documents per piece of work — what, how, the steps, and the proof. In one of my projects that's a specs folder with one directory per feature: feature.md saying what and why, plan.md saying how and what could break, tasks.md breaking it into checkable steps, validation.md recording that it worked. Six of those folders right now, plus a templates folder. Not clever prompting — a written-down procedure that gets followed every time.

MCP gives an agent access to GitHub. That's capability — it can now read issues and pull requests. A skill is a written procedure that says how YOU want a review done in this project: what to look at first, what counts as a blocker, what to leave alone.

### Slide 15 — Coordination · 19:30–20:45

Coordination is Interface and Orchestration.

Interface, in one sentence: the same workspace, reached from a terminal, an editor, a browser or a phone — and it remembers. That matters more than it sounds, because the thing you're working on is a long-running task and you want to check on it from wherever you are.

And it does not have to be this one vendor's front door. If you want to look around, hermes and openclaw are two others worth knowing — same layers underneath, different way in.

One thing to look at here is hooks — small commands that fire on session events — and the real setting names are underneath if anyone wants them. That's how state survives instead of evaporating when you close the terminal.

Orchestration is how work gets routed, and I'll keep it to one sentence because I'm going to SHOW it to you in fifteen minutes: THE HUB IS THE CONTROL PLANE, THE PROJECT IS THE EXECUTION PLANE. Planning happens in one place, implementation in another, and keeping those separate is most of what makes the whole thing tractable.

### Slide 16 — Research · 20:45–21:30

And then the top layer, which is the one this room actually cares about.

There's real work happening here now. Multi-agent systems that propose and critique hypotheses. Literature agents that answer questions with citations you can actually follow. Overnight loops that take a research idea, run an experiment, keep the result if it improved something, discard it if it didn't, and leave you a log to read in the morning.

But here's why this layer is drawn on TOP rather than off to one side. NONE OF IT WORKS WITHOUT THE EIGHT LAYERS UNDERNEATH. An agent that can propose a brilliant hypothesis and cannot be trusted near your data, cannot resume after a crash, and cannot tell you what it actually ran is not a research tool. It's a demo.

### Slide 17 — Where the leverage is · 21:30–22:15

Before I do, one slide that is really the whole argument. 

Of these nine layers, ONE IS RENTED. The runtime. It changes under you every few months, you have no say in when, and your only real decisions are which vendor and how much reasoning effort.
THE OTHER EIGHT ARE YOURS. You build them. You own them. They're text files, so they're portable between vendors — when I switch between two different companies' tools, my AGENTS.md and my spec folders come with me unchanged. And they are where all of your leverage is.

### Slide 18 — The routing rule · 22:15–22:45

And if you take TWO things, take this one as well, because it's the most portable thing in the talk. When you learn something about your project, where do you put it?

Get this wrong and the setup rots the same way every time: everything ends up in one enormous always-on instruction file, which is expensive, and which the agent starts ignoring because it's mostly irrelevant to whatever you're doing right now.

## Block 4 — How to set it up (22:45 → 28:45)

### Slide 19a — How to set it up

Claude Code is what everyone should be using now, regardless of whether you're a programmer or not, because that is where true customization lies.

### Slide 19 — Two levels · 22:45–24:15

WHERE YOU START THE TOOL DECIDES WHAT YOU GET

I like to use two different levels. An easy pattern you can build in one afternoon with two folders.

The planning level. You'll meet three names for it: a second brain, an LLM wiki — that's Karpathy's term, and some of you will have met it first — and a research hub. You open it, you ask what matters this week, which project owns it, and is it paper-shaped yet; you leave with one job and the name of the project it belongs in. Notes, queues, decisions, deadlines. Almost no code.

The implementation level. You open the project that owns the work, you ask for the one change, you run the narrow test, you read the diff, and you report the outcome back up.

And to be explicit, THE SAME SPLIT WORKS WITH NO CODE INVOLVED. Plan the paper at the planning level; draft the figure in the folder that holds the data.

PLAN ACROSS PROJECTS IN THE SECOND BRAIN. IMPLEMENT INSIDE THE TARGET PROJECT.

### Slide 20 — Five commands · 24:15–25:30 `[CUT]`

**Not delivered.** This slide is marked `data-deck-skip` in the deck. The notes are kept so the slide can be restored.

You have picked where to launch. Commands are what to use next. There are a ton of these, you have to explore them to know which could be useful to you, but these are five commands I come back to often.

/model chooses which model runs this session. /effort is how hard it thinks before it answers. /init reads your project and writes you a first AGENTS.md, which means the highest-return file in this talk starts as one command rather than a blank page. /plan makes it propose and change nothing until you say so. /status tells you what you are actually running: which model, which mode, how much context is left.

Notice the right-hand column, because that is the point of putting this slide here: EVERY ONE OF THOSE REACHES A LAYER WITHOUT EDITING A FILE. Runtime twice. Knowledge and Governance from /init. Governance for a single prompt from /plan.

### Slide 21 — Permission modes · 25:30–27:30

This is the safety dial, and in plain terms the whole table answers one question: how much is it allowed to do before it stops and asks you.

One honest caveat, top right: this is the terminal. The app handles approvals differently and I am not going to pretend the two are the same dial.

Four modes, and you move between them with one keystroke — Shift+Tab. default reads only and prompts on first use of each tool. acceptEdits takes file edits and the common filesystem commands without asking. plan reads only: it proposes and never edits. auto does essentially everything, with a separate classifier checking each action.

THE MODE YOU WANT BEFORE TOUCHING SCIENTIFIC WORK IS PLAN. 

### Slide 22 — Minimal skeletons · 27:30–28:15

Two skeletons worth copying. On the planning side: an AGENTS.md, a roadmap, a queue split into inbox and now and next, a decisions folder. On the implementation side: an AGENTS.md, a specs folder, a skills folder, tests.

COPY THESE BUT KEEP THEM MINIMAL. Every one of these directories that exists without being used is context you're paying for and clutter the agent has to reason about.

### Slide 23 — AGENTS.md rules · 28:15–28:45 `[CUT]`

**Not delivered.** This slide is marked `data-deck-skip` in the deck. The notes are kept so the slide can be restored.

And if you do exactly one thing from this talk, do this one.

Eight lines. Prefer small focused changes. Inspect before editing. No new dependencies without approval. Don't modify raw data, secrets, or generated results. Preserve reproducibility. Keep scientific assumptions explicit. Run the smallest relevant test first. If tests can't run, explain why.

Four of those matter more than the rest. "Don't modify raw data" is the one that saves your dataset. "Preserve reproducibility" is the one that saves your paper. "Keep assumptions explicit" is the one that saves your conclusions. And "smallest relevant test first" is the one that saves your afternoon.

TEN MINUTES TO WRITE. HIGHEST-RETURN THING IN THIS ENTIRE TALK.

## Block 5 — What it actually did (28:45 → 37:45)

> **Scrubbed for this repository.** The delivered notes for slides 24–31 described the speaker's own
> unpublished research projects. They are replaced here by the *pattern* of each note — its timing, its
> rhythm, its capitalised emphasis, and the sentences that are generic — with `[bracketed]`
> placeholders where project content stood. Re-derive every figure you put in. The word counts in the
> table above are those of the delivered notes, not of these.

### Slide 24a — What it actually did

Now I'll show a couple of examples of my work with agentic systems.

### Slide 24 — [project 1: the control layer] · 28:45–30:30

[One sentence on what this control layer is for, and its size — re-derived.]

It exists to answer four questions: what matters now, why does it matter, where should the work live, and what does "done enough" mean. That last one is the one researchers are worst at.

Every active feature carries a DISPATCH READINESS flag. Can an agent take the next meaningful step right now, yes or no? THAT ONE FIELD IS THE DIFFERENCE BETWEEN A WISHLIST AND A QUEUE.

### Slide 25 — [project 2] · 30:30–32:15

[Time taken, and the size of the result — re-derived.]

[What you are looking at, in two or three sentences, and what it is for.]

I AM NOT A SPECIALIST IN [the field the tool belongs to]. [One concrete thing you have never done by hand.]

That's the point. This is what the eight layers buy you — specifically a written-down spec, a repository rule that protected the maintained code, and a validation step.

### Slide 26 — [project 2, more views] · 32:15–33:15

[What the second view lets you judge that the first cannot.]

[What the third view shows — progress, runs, scores — with figures re-derived.]

### Slide 27 — Additive by construction · 33:15–34:00

Additive by construction.

It imports the maintained source, it reads the maintained manifests, and it MODIFIES NO MAINTAINED SCRIPT. Which means if the new tool is wrong, the pipeline is unaffected, and I can throw the new tool away.

This was written in the repository's AGENTS.md before any of it was built. Governance layer, doing its job.

### Slide 28 — [project 3] · 34:00–35:30

Different kind of project. [One sentence: what it turns into what.]

[What it consists of — and that it was built in one sitting, if it was.]

Look at the status bar, enlarged at the bottom. [THE GUARANTEE YOU COULD NOT HAVE WRITTEN BY HAND.] I could not have written that from scratch in a week. The tests for it exist, they check the property that matters, and they pass.

### Slide 29 — [project 3: the output] · 35:30–36:30

[One or two sentences: the next feature that took the output further.]

### Slide 29b — [project 3: the final object] · 35:30–36:30

This is the [final object] itself.

### Slide 30 — The workflow underneath · 36:30–37:15

Same boring loop.

ONLY SYNC BACK AT A MEANINGFUL CHECKPOINT.

That one rule is why the control layer stays small. [Your re-derived size, before and after.] Without it, every planning system I've seen fills up with implementation chatter and stops being readable, which means it stops being read.

### Slide 31 — What it did not do · 37:15–37:45 `[CUT]`

**Not delivered.** This slide is marked `data-deck-skip` in the deck. The notes are kept so the slide can be restored.

Four things.

One. [A result that was wrong for a long time — say how long, and give the real before-and-after figure.]

Two. [Something that looked more real than it was, and how you narrowed it back.]

Three. The planning layer wasn't exempt either. [What a cleanup pass deleted.] A control plane is not exempt from the discipline it imposes.

Four. [What it could not confirm about its own work, and what the note said to do.]

## Block 6 — Where it breaks (37:45 → 41:45)

### Slide 32a — Where it breaks

Of course, there are still limits to these systems.

### Slide 32 — Cost and context · 39:15–40:15

Context. The proportions on that bar are a schematic, not a measurement. The pattern is real though: most of what's in a long session is tool output nobody will read again.

Before you clear the conversation, ASK FOR A SUMMARY FIRST: the goal, the files changed, the commands run, the test results, what is still open, and the exact next step. Otherwise you lose the thread and spend the next ten minutes rebuilding it.

Cost. Spend the expensive model where it counts: a small local model for renaming and searching, a frontier model for design decisions and real debugging. I'll be honest that I have not done a careful cost accounting, and I'd rather say that than give you a made-up number.

CONTEXT ROT IS REAL AT ANY WINDOW SIZE — A BIGGER WINDOW IS NOT A STRATEGY.

### Slide 33 — Safeguards · 40:15–41:45

Working on a research project, we started getting blocked. Not the model politely declining in conversation — the request rejected at the API, before it reached the model at all. Session over, start a new one.

Here's the actual error, quoted exactly.

So we tried to isolate it. The original project folder: not safe. Filenames scrubbed but contents intact: probably not safe — and I want to be precise, we never established that one conclusively. A neutral folder we fully expected to be clean: flagged anyway. Scripts only, with no domain content: fine. Describing the work in purely mathematical terms bought a few prompts, and then the more mathematical detail we gave, the more likely the flag became.

Three practical lessons, which are the real value of this slide. Keep the request IDs and file them with /feedback — false positives are traceable, and they only get fixed if they're reported. Keep a fallback model, because once it triggers, that session is finished regardless of what you send next. And the big one: DO NOT ASSUME THE FAULT IS YOUR PROMPT. We spent the better part of a day scrubbing filenames and rewriting descriptions on the assumption that we were doing something wrong.

## Block 7 — How this deck was made (41:45 → close)

### Slide 34a — and one more thing

To finish this talk, a little extra unplanned slides I decided to add this morning. I'm sure most of you can tell, these slides were made with Claude Design, and this is actually my first experiment with it.

### Slide 34 — The accident

Tuesday afternoon, riding home, I had a bike accident.

I am fine but my laptop is not fine.

What was on it was the first version of this deck. I had initially planned to use Claude Design to draft, and then manually edit every slide and add figures/tables.

### Slide 35 — The rebuild

What was lost and what was not. The draft was gone, but what still existed was everything the draft had been made from. My own notes in Notion. The projects that every number in this talk was measured from. And a way of working that could simply be run again.

So Wednesday afternoon was enough. Read the notes back out of Notion. Re-derive every figure from the projects themselves rather than from memory. Re-render the diagrams from the one script that draws them. Re-run the applications for the screenshots. Then hand the result to a design tool, one section at a time.

### Slide 36 — All nine

Research: this talk. Orchestration: seven blocks, one message at a time. Interface: a terminal for the content, a browser for the slides. Skill: plan before writing, one template for six blocks. Tool: Notion, git, the filesystem, Blender. Governance: plan mode first, and every number re-derived rather than recalled. Knowledge: the speaker's own notes, read directly. Token: split into blocks so no single step carried the whole deck. Runtime: one model choice, made once, in one config file.

And again: THE MODEL WAS ONE LINE OF THAT LIST.

---

## Slide 37 — Close

**PENDING** — not retrieved. See `README.md` → "The one gap in this package".

The close was specified as: hold the slide through questions. Nothing on it needs saying; it is the
thesis in text, and the room reads it.

---

## Questions to expect

Carried forward from `../initial/SPEAKER_NOTES.md` *(not carried into this repository)*, which prepared answers for six. The three most
likely, given what the delivered deck actually claims:

- **What does it cost?** Say plainly that you have not done a careful cost accounting — slide 32's
  notes already commit to that — and give the routing rule instead: small local model for renaming and
  searching, frontier model for design decisions and real debugging.
- **Which model?** Opus 5 with a 1M context for Claude Code. `opus[1m]` is on slide 12, verbatim.
- **Did you use this to make this talk?** Yes, and block 7 is the answer. Slide 36 lists all nine
  layers against what each one did.

The rest — reproducibility, security, and "is this reliable enough for real science" — are answered by
slides 31 and 33 if you have not cut them, and by the notes for those slides if you have.
