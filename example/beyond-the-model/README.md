# Example: *Beyond the Model*

The worked example for this repository's method: the Claude Design deck package for the talk
**Beyond the Model: What Really Makes AI Systems Powerful**, delivered by Quentin Tallon at the
Research AI Enablement Meetup, Scripps Research, on 2026-07-30.

It is the package of the **delivered** talk, transcribed from the deck after the fact, **scrubbed of
private content** for this public repository. Everything that teaches the method is intact: the brief,
the design system, the block files, the speaker notes, the sources, the revision brief, the changelog.
What is not here, and why:

- **Block 5's lab content is placeholders.** `final/05_success_stories.md` and the matching slides in
  `final/SPEAKER_NOTES.md`, `final/FIGURES.md` and `final/SOURCES.md` keep their *shape* — layouts,
  figure specs, speaker-note pattern, the cut markers — but the speaker's own unpublished research
  projects, their numbers and their screenshots are replaced by `[bracketed]` placeholders. No result
  here is real. Fill the block with your own projects, and re-derive every number.
- **Eight images are omitted** — seven show private or unpublished work, one is a third-party comic.
  `final/assets/OMITTED.md` and `final/FIGURES.md` say what each was for and where it was placed.
- **Colleagues' names, the Claude Design project id and private repository names are removed.** The
  speaker credit, the venue and the date stay.
- **`initial/` is partial.** Only the first version's brief, its README and its figure-generator script
  (scrubbed, and still runnable) are kept — not its draft slide files, its 37 SVGs and 37 PNGs, or its
  provenance file. The 15 MB of diagrams are not carried over.
- **Known gap, kept on purpose.** Slide 36 is partly reconstructed and slide 37 was never retrieved
  from the deck (a 256 KiB file-fetch cap); `final/README.md` → "The one gap in this package" names it.

## Reading order

`final/README.md` first (what each file is, the slide map, the gap), then `final/00_MASTER_PROMPT.md`
and `final/DESIGN.md`, then the block files.

## Which method document each file illustrates

| Method document | Illustrated by |
|---|---|
| `method/01-the-package.md` | `final/README.md` — the file set and each file's job |
| `method/02-the-brief.md` | `final/00_MASTER_PROMPT.md` (as delivered) and `initial/00_MASTER_PROMPT.md` (first version) |
| `method/03-the-design-system.md` | `final/DESIGN.md`, with its § 8 diff against the first version |
| `method/04-the-blocks.md` | `final/01_intro.md` … `final/07_how_this_deck_was_made.md`; block 5 shows the placeholder pattern |
| `method/05-building.md` | `final/00_MASTER_PROMPT.md` → "If you are giving this talk again"; `final/README.md` → "How to use this"; `final/07_how_this_deck_was_made.md` (the build chain, slide 35) |
| `method/06-revising.md` | `cleanup/CLEANUP.md` — the revision brief, and `final/CHANGES.md` — what landed |
| `method/07-after-delivery.md` | `final/` as a whole (the transcription), `final/CHANGES.md`, `final/SOURCES.md`, `final/SPEAKER_NOTES.md`, and `initial/assets/src/make_diagrams.py` for figures-as-code |

Slide numbers differ between versions (36 slides in `initial/`, 37 in `final/`); each file says which it
means.
