# 6. Revising

Revise a deck by writing a revision brief against the package, then applying it. Template:
[`../templates/REVISION.template.md`](../templates/REVISION.template.md). The example's brief is
[`example/beyond-the-model/cleanup/CLEANUP.md`](../example/beyond-the-model/cleanup/CLEANUP.md).

## Start from the audience, not from taste

Test the first version against the people who will watch it, and look for **one root cause** behind most of
the problems. The example's was: it explained the system in the vocabulary of those who build it, not of
those who must use it. Four consequences followed, and the brief fixed all four:

1. Two competing products were taught at once where one would do.
2. Terminal syntax was load-bearing where the *idea* was the point.
3. Several slides were text in a box where a schematic would carry more.
4. One section walked through the author's setup where it should have taught a pattern.

## The shape of a revision brief

- **Why**, in a short paragraph, and which file stays untouched. The example kept `DESIGN.md` exactly as it
  was: the pass was about comprehension, not style.
- **Global changes**: rules that apply across the deck (a plain-language layer, a vocabulary fix, a
  correctness fix, notes that travel with their slides).
- **Per-block changes**, by slide label, each giving the new copy exactly and the structural property to keep.
- **A renumbering check**, so every note stays attached to its own slide after cuts and insertions.
- **What to leave alone**, stated explicitly.

## Habits that kept it honest

- Do not rewrite history to match your tools. A slide that lists a competitor's product in a timeline is a
  fact about the field; leave it.
- Translate, do not delete. Make the plain statement primary and keep the real syntax, smaller, as evidence.
- Hold the geometry of the motifs while content changes.
- When a revision introduces slides with no notes yet, draft the notes from the brief and say how long each is.

Next: [after delivery](07-after-delivery.md).
