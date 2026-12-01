# 1. The package

A talk is a folder. Each file in it has one job, and nothing is said twice.

```
README.md          what this folder is, the slide map, what is verified, the known gaps
00_BRIEF.md        the deck's argument, audience, structure, and what is fixed versus open
DESIGN.md          the visual system: every colour, size, spacing value, archetype and motif
01_<block>.md      the slides, in blocks of about five to ten
...
SPEAKER_NOTES.md   every slide's notes, plus a timing table
FIGURES.md         every figure, where it is specified, and the raster images
SOURCES.md         every external claim shown on a slide, and how it was checked
CHANGES.md         how the plan, the revision and the delivered deck differ
assets/            only the images the deck really uses
```

Which of these exists at which stage:

| Stage | Files that exist |
|---|---|
| Before building | brief, design system, blocks, speaker notes, sources |
| After a revision pass | the same, plus a revision brief |
| After the talk | all of the above, rewritten to match the delivered deck, plus `CHANGES.md` |

## Why markdown in a folder

- **It survives the tool.** If the deck file is lost, damaged or too large to read back, the package
  rebuilds it. The example's author did exactly this two days before the talk.
- **It reviews like code.** A change to a figure or a number is a diff, so you can read what changed.
- **Each file is self-contained.** A block file carries its slide copy, its speaker notes and its figure
  specs, so you can paste one block into the tool without the others.

## Rules that apply to every file

- **One home per fact.** The argument lives in the brief; the palette lives in the design system; a
  number lives next to its source. Other files point at them.
- **Quote, do not paraphrase, anything the audience can check.** Commands, file contents, error messages
  and figures are copied character for character and marked as such (see chapter 4).
- **Say what you did not verify.** A gap you name is safer than a plausible line you invented.
- **Keep private material out of the package.** It gets pasted into a tool, read by others and often
  published. Use placeholders; never fill them with invented results.

Next: [the brief](02-the-brief.md).
