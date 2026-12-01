# 5. Building the deck

The build is a conversation with the design tool in a fixed order.

## The order

1. **Paste the brief and the design system together.** The tool now knows the argument, the audience, the
   constraints and the visual vocabulary.
2. **Paste the block files one at a time**, in order. Each is self-contained, so a block can be redone
   alone. Check each block against its slide specs before pasting the next.
3. **Check the motifs across placements.** A shape that shifts by a few pixels between slides destroys
   the effect it exists for. Compare placements, not slides.
4. **Check the fixed material** from the brief: verbatim strings, structural properties, numbers and images.

The example's closing slide is a picture of this very process.

## Things to expect

- **The tool will improve what you wanted preserved.** That is why the brief has a fixed-versus-open
  section. Re-read it when a slide looks better but differs.
- **Large files do not come back whole.** The example's deck was larger than 256 KiB, and the call that
  reads a file back returned at most that, cutting off inside a slide near the end. See
  [chapter 7](07-after-delivery.md) for how to avoid it: keep decks in pieces under the limit.
- **Treat the first build as a draft to test, not to ship.**

## When something goes wrong

If the deck is damaged or lost, rebuild from the package: the brief and design system, then the blocks.
The example's author rebuilt the deck in an afternoon this way, two days before the talk, and the slide
that tells the story is the strongest in the deck.

Next: [revising](06-revising.md).
