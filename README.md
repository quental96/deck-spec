# deck-spec

**Keep a talk's deck as a spec in markdown, and let a design tool build it from that.**

A deck made this way can be destroyed and rebuilt in an afternoon, because the deck is a *render* of a
folder, not the only copy of the talk. This repo is the method, templates for each file the method
uses, and one complete worked example.

It was written down after the fact from a real talk: *Beyond the Model*, given at the Research AI
Enablement Meetup on 2026-07-30 and built with Claude Design. The method works for any presentation
and any subject; the example just happens to be about AI systems.

## The idea in four moves

1. **Specify.** Write the talk as a package of plain files: a brief (the argument, audience, structure),
   a design system, and the slides in blocks, each with its copy, its figure specs and its speaker notes.
2. **Build.** Give the brief and the design system to the design tool, then the blocks one at a time.
3. **Revise by brief.** Change the deck by writing a revision brief against the package, not by
   nudging slides, so the spec and the deck stay in step.
4. **Transcribe back.** After delivery, copy the deck as it was actually given back into the package.
   The deck is the source of truth; the package describes it faithfully and records where it differs
   from the plan.

## Where to start

| If you want to... | Read |
|---|---|
| understand the method | [`method/01-the-package.md`](method/01-the-package.md), then 02 to 07 in order |
| start a new talk | copy [`templates/`](templates/) into a folder, fill the brief first |
| see it all done once | [`example/beyond-the-model/`](example/beyond-the-model/README.md) |

## What is in this repo

```
method/        seven short chapters: the files, the brief, the design system, the blocks,
               building, revising, and what to do after the talk
templates/     a blank for each file in a package
example/       the delivered talk's package, with its lab-specific content replaced by marked placeholders
```

## Honest limits

- The method was extracted from one talk and one tool. Treat its numbers (37 slides, nine layers, seven
  blocks) as the example's, not as rules.
- The design tool's file-size limits and quirks recorded here were true when the talk was built; check them.
- The example is the real talk with private material removed. Where it says `[your project here]`, the
  original had the author's own projects and numbers, and nothing was invented to fill the gap.
