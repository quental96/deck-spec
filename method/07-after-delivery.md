# 7. After delivery

The plan and the deck that was given will differ. Make the package describe the one that was given.

## Transcribe back

Copy the delivered deck into the package, block by block, so each slide's entry has its label, layout, copy,
verbatim strings, structural properties and notes as they really were. State at the top of the package:

- the date and venue it was delivered;
- that **the deck is the source of truth**, and the package a faithful transcription: if they disagree, the
  deck is right;
- that earlier versions exist and **neither describes what was presented**.

## Record what changed

`CHANGES.md` follows the revision brief section by section, with a verdict on each: landed in full, landed
differently, or not done. Then list what the build added that nobody asked for, and what it dropped that the
brief protected. The example's summary was: eight sections landed essentially in full, one landed
differently, one was left unfinished, three things were added, one protected thing was dropped.

## Keep the sources honest

`SOURCES.md` lists every external claim shown on a slide, where it came from, and when it was checked.
Prefer primary sources (for a paper, its arXiv record; for a release, its tag), and where a secondary blog
and a primary source disagree, drop the blog's claim. Note which claims are unsourced rather than leaving
them looking sourced.

## Name the gaps

If part of the deck could not be read back, say exactly which, and how to close the gap. The example's
file-read limit cut off inside slide 36, so its last six bars were reconstructed from the speaker notes and
marked `UNVERIFIED`, and its closing slide was marked `PENDING`. The package listed three ways to close
that gap. To avoid it: split the deck so no file exceeds the tool's read limit, or export the deck
directly.

## Fold the lessons into the next talk

Take the design-system diff and the revision brief's root cause and put them in the next brief. The
next talk should not have to repeat the audience test that this one learned from.

Back to [the README](../README.md).
