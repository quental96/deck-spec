> **Scrubbed copy, first version.** This is the brief for the *first* version of the deck, kept to show
> where the method started. Only this file, `README.md` and `assets/src/make_diagrams.py` are in this
> repository; the draft slide files, 37 SVGs, 37 PNGs and the provenance file are not. References to the
> speaker's own unpublished projects and images are generalised. The delivered deck diverges from this
> version — see `../final/CHANGES.md`.

# Beyond the Model — deck source package

Talk: **Beyond the Model: What Really Makes AI Systems Powerful**
Research AI Enablement Meetup, 2026-07-30. 36 slides. Measured at **42 min** of script; 38 with the five marked cuts, 33 with the tier-2 trims as well.

This is not a finished deck. It is the source you feed into **claude.ai/design** one block at a
time, plus the assets to upload and the script to rehearse from.

## Do this, in this order

Seven steps. **`DESIGN.md` and `00_MASTER_PROMPT.md` go together in the first message** — the
brief's closing instruction can't run without the system already in context, so sending them
separately just burns a turn on an acknowledgement. After that, **you only upload images twice**,
on block 1 and block 5.

| Step | Paste | Upload | What you get back |
|---|---|---|---|
| 1 | `DESIGN.md` **+** `00_MASTER_PROMPT.md` together | **nothing** | 3 slides applying the system (title, figure-plus-copy, code), plus its answers on the stack and the dark screenshots |
| 2 | *confirm the look* → `01_intro.md` | a background illustration and a lab mark (omitted here) | slides 1–3 |
| 3 | `02_history.md` | nothing | slides 4–10 |
| 4 | `03_taxonomy.md` | nothing | slides 11–19 |
| 5 | `04_recommendations.md` | nothing | slides 20–24 |
| 6 | `05_success_stories.md` | the 5 screenshots (see below) | slides 25–32 |
| 7 | `06_limits_and_close.md` | nothing | slides 33–36 |

The five screenshots and renders for step 7, all from `assets/` in the delivered package (omitted from
this repository). Those are evidence that the software runs and must be used as supplied.

The two images for step 3 were kept outside `assets/` (and are not in this repository).

### Why you do not upload my diagram renders

There are 37 reference renders in `assets/`. **Deliberately not part of the flow.** Sending them
anchors Claude Design to my drafts, which is the opposite of letting it choose a style. Each block
file already carries the full written spec for its own figures — what each must say, and which
properties carry meaning — so nothing is lost by withholding the pictures.

Keep them as a fallback. If one figure keeps coming back wrong after two tries, send that single
render with *"like this, but in your style"* — or just use mine for that one slide and move on.
Decide per figure; do not reopen the whole style question over one diagram.

### One source of truth

Each figure is specified in exactly one place: the block file that gets pasted. `DIAGRAM_CONTENT.md`
is a generated lookup table with no content in it, so there is no second copy to fall out of sync.
`assets/src/make_diagrams.py` holds its own copy of the text because it is a renderer — if you
change a spec and want my reference render to match, change it there too; if you do not care about
the render, ignore the script.

### Each block file is self-contained

Slide copy at the top, the full figure spec for that block at the bottom. Nothing in block 4 depends
on having seen block 2. That is what makes the sequential build work: Claude Design has exactly the
content for the slides in front of it and nothing else, so it cannot work ahead or bury detail.

Inside the block files: `FIGURE: <name>` means *redraw this* and the spec is at the bottom of that
same file. `SCREENSHOT: <file>` means *use the supplied file as-is*.

### If a block comes back wrong

Edit that one file and re-paste it. Do not regenerate the deck — that is the entire reason it is
split into blocks. The one thing to check across blocks rather than within one: the timeline
(slides 4–9) and the stack (slides 11–19) must not shift geometry between slides. Flip through them
in sequence; it will not show up on any single slide.

### Then rehearse

From `SPEAKER_NOTES.md`, not from the slides. It is a full script with measured timings, a two-tier
cut plan, and the expected questions with answers.

## Two decisions still yours

- **Slide 35 (safeguards)** describes the affected project as "a research
  project" and does not name it. Naming a project and a vendor issue at
  a public meetup is a disclosure choice — if you want it named, edit the slide yourself. (The
  delivered package kept the real name in a private comment; it is not carried into this repository.)
- **Slide 1's background image.** Use an image you own. Deriving a palette from an artwork raises no
  rights question; displaying the artwork does, so check attribution before showing one publicly.

## What is in here

```
DESIGN.md               paste FIRST — the design system: tokens, type scale, slide archetypes
00_MASTER_PROMPT.md     paste second — argument, structure, and the three constraint tiers
01..06_*.md             one file per block, self-contained: slide copy + that block's figure specs
DIAGRAM_CONTENT.md      a lookup index only: figure name -> which block file specs it
SPEAKER_NOTES.md        what to say, per slide, with cumulative timings + Q&A prep
SOURCES.md              every external claim, its primary source, and the date checked
assets/                 37 reference renders + 5 screenshots, all 2560×1440
  manifest.md           asset → slide, what it shows, exactly how it was produced (not in this repository)
  src/make_diagrams.py  the generator for every diagram; edit and re-run to change one
```

## If you need to change a diagram

All 37 diagrams come from one script, so a palette or wording change is a two-line edit:

```bash
cd assets/src
# edit make_diagrams.py
python3 make_diagrams.py .
cd .. && for f in src/*.svg; do rsvg-convert -w 2560 -h 1440 "$f" -o "$(basename "$f" .svg).png"; done
```

Diagrams are transparent PNGs drawn in the `DESIGN.md` palette for a pale ground. To check one
before uploading:

```bash
magick -size 2560x1440 xc:"#FAF8FB" assets/stack_full.png -composite /tmp/preview.png
```

## Things worth knowing before you present

**The design system is `DESIGN.md`, not this file.** Palette sampled from a molecular painting,
light ground, every colour value measured rather than chosen. The one rule most likely to be broken
in a redraw: the pigments have three tiers, and a `.fill` value used as text is invisible from the
back of the room — gold measures 1.20:1 against the page.

Three claims in this deck will get challenged, and all three are deliberate:

1. **A2A v1.0 is dated 2026-03-12**, from the GitHub release tag — not the April date in press
   coverage, which no primary source confirmed. No adoption figures are claimed. See `SOURCES.md`.
2. **There are six permission modes, not four**, and `default` displays as **Manual** in the CLI.
   This corrects the speaker's own CLI guide in Notion. Verified against current official docs.
3. **The counts on the success-stories slides** were over-counted in the original plan for this talk
   and corrected against the filesystem. (The delivered figures are not reproduced here.)

Everything numeric on a slide was re-derived from git or the filesystem on 2026-07-29; the
commands were at the bottom of `assets/manifest.md` (not in this repository). The one exception is the stacked bar on slide
34, which is a schematic — the speaker notes say so out loud.
