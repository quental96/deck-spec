# 3. The design system

`DESIGN.md` is the second file you paste into the tool. It names every value the deck is allowed to use
so the tool never has to guess. Template: [`../templates/DESIGN.template.md`](../templates/DESIGN.template.md).

## What to specify

1. **Colour.** A ground ramp (the page and its tints), then pigments in tiers. The example used three:
   a text tier, a stroke tier for lines of at least 2px, and a fill tier for area fills only. Measure the
   contrast of each against the page. The example found fills as low as 1.20:1, which is why a fill used as
   text is invisible from the back of a room.
2. **Meaning for colour.** Give each strong colour one job. In the example, one cyan meant "this is the lit
   element" and nothing else, which is why highlight worked. Say what each colour never does.
3. **Type.** The font stack, a scale with named tokens, and the rules for headings. Specify sizes for a
   projected canvas (the example used 2560x1440), not for a laptop.
4. **Layout.** The canvas, margins, spacing scale, and what whitespace is for.
5. **Elevation and shape.** Shadows (the example used none), radii, and the repeated shapes such as a
   left-ruled block.
6. **Archetypes.** A short list of slide types (divider, era, two-panel, screenshot, code, honest), each
   with a count and the slides it covers. Twelve covered 43 sections in the example.
7. **Motifs.** The recurring figures, their geometry, and the rule for lit, dimmed and neutral states.
8. **Known gaps.** What the system does not cover (motion, dark variant, print, categorical palettes). A
   named gap stops the tool inventing a value.

## Lit and dimmed

On a pale ground, lower contrast means *lighter*. Lit is the accent fill with an ink label; dimmed is the
page ground with a hairline and a muted label. Dimmed must stay legible: the room has to see the whole
shape to see which part is highlighted.

## Version it, and diff it

When the build departs from the spec, record the departure rather than hide it. The example ended with an
eight-row diff (font substitutions, a shadow token never used, a spacing value added) and a verdict on each:
fold into the spec, or revert. That table is how the design system improves between talks.

Next: [the blocks](04-the-blocks.md).
