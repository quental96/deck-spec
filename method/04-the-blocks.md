# 4. The blocks

The slides live in block files, each a self-contained group of about five to ten slides that share a job in
the argument. Template: [`../templates/BLOCK.template.md`](../templates/BLOCK.template.md).

## One block file

```
# Block N — <name> (slides ..., <time slot>)

<what this block's job is; which images it uses>

> Figure convention and the meaning of VERBATIM, so the file stands alone.

## Slide <id> — <title>
<data-label and screen label>
Layout:   <the archetype and the positions that matter>
Headline / Subtitle / Content:   <the copy, exactly>
FIGURE: or IMAGE:   <built on the slide, or a file from assets/>
STRUCTURAL:   <the properties that must survive a restyle>
Speaker notes (as delivered):   <the notes>

# Figure specs as built
<for each figure: what it must communicate, its exact text, its construction, and what is structural>
```

## Conventions that earn their keep

- **Give every slide a stable label** (`data-label: 12 Substrate`). Numbers shift when slides are cut;
  labels let a revision brief say where a change goes.
- **Use letter suffixes for insertions and dividers** (`4a`, `29b`) so adding a slide does not renumber the rest.
- **Separate `FIGURE:` from `IMAGE:`.** A figure is built natively and is open to redesign; an image is
  a file used as supplied.
- **Mark `VERBATIM` and `STRUCTURAL` inline**, where they apply, so the tool sees the constraint next to the thing.
- **Spec a shared motif once**, in one block, and reference it from the others.
- **Mark cuts in the file** (`data-deck-skip`, a `CUT` note). The slide stays in the package and is
  skipped when presenting or printing.

## Speaker notes

Keep them with the slide they belong to; the example stores them in each slide's `data-speaker-notes`.
Write cue notes, not a script: the example's first draft was 6,360 words of prose, and the version that
shipped was about a third of that, with the key sentences in capitals. Add a timing table in
`SPEAKER_NOTES.md` and say plainly where it does not add up.

Next: [building the deck](05-building.md).
