# What changed — `initial/` → `cleanup/` → delivered

Three generations of this talk exist in the repository:

| | What it is | Slides |
|---|---|---|
| `../initial/` | the first version's source: a brief, six content blocks, a design system, a 6,360-word script, a sources ledger, and 42 pre-rendered PNGs | 36 |
| `../cleanup/CLEANUP.md` | a 709-line revision brief: what to change, where, and why | → 37 |
| `final/` | this folder — the deck that was actually delivered on 2026-07-30 | 37 numbered, 44 sections |

*In this repository `initial/` holds only the first version's brief, README and figure-generator script, and the delivered deck itself is not included; references below to the other `initial/` files and to its PNGs describe the delivered package.*

This file records what happened between them, so that reading `../initial/` and finding it does not
match the slides is not confusing. It is organised by `CLEANUP.md` section, because that brief is the
hinge.

---

## Summary

`CLEANUP.md` had ten sections. **Eight landed essentially in full.** One landed differently from how it
was specified. One is unfinished — it named a follow-up the author was explicitly not asking for, and
that follow-up was not done.

Beyond the brief, the build added three things nobody asked for and dropped one thing the brief
protected.

---

## What `CLEANUP.md` asked for, and what happened

| § | Asked for | Landed? |
|---|---|---|
| 1.1 | one product, two surfaces: Claude Code (terminal) vs the Claude app; remove Codex from every working setup, keep it on the slide-9 history | **Yes.** Codex appears exactly once in the delivered deck, on slide 9's `What happened` list, where the brief said to leave it. The app is named on slide 12 (a model picker) and slide 21 (approvals work differently). |
| 1.2 | a plain-language layer as the *primary* content, real syntax demoted beneath it | **Yes,** and it is the most visible change in the deck. Slides 8, 12, 13, 14, 15, 19, 21 and 32 all follow the pattern: schematic or table first, one plain-language line, then the excerpt at 23px muted under a label saying where it lives. |
| 1.2 | "repository" → **project**; name all three names for the second brain once, then commit to one | **Yes.** Slide 19's panel header reads `also called: a second brain · an LLM wiki · a research hub` and the rule beneath says `Implement inside the target project.` |
| 1.3 | more schematics, less text-in-a-box | **Yes.** Slides 13, 14 and 15 each gained a small diagram they did not have: the `AGENTS.md` → work-session barrier, the Tools ← Skills relation, and the three hook event rows. |
| 1.4 | the one correctness fix — `blackbox_vs_stack` said nine bars and listed eight; add `Research` | **Yes.** Slide 2's right panel has nine bars, `Research` at the top. |
| 1.5 | speaker notes travel with the slides; rewrite the notes for the changed slides | **Yes,** and further than asked. Notes now live in each slide's `data-speaker-notes` attribute, and they were not just rewritten but re-registered: the 6,360-word written script became 4,209 words of first-person cue notes. |
| 2.1 | one plain sentence per era, one item marked as the one that mattered | **Yes,** all five lines verbatim as specified, and exactly one bracketed item per era. |
| 2.2 | slide 8 rebuilt — plain capability rows primary, shell transcripts demoted | **Yes,** all six rows verbatim as specified, both transcripts kept, payoff line unchanged. Then the slide was cut on the day. |
| 3.1 | slides 12–15 restructured into schematic + plain line + demoted excerpt | **Yes.** All four verbatim details landed: `~/.claude/settings.json` with `opus[1m]`, the `AGENTS.md` headings with the *Out Of Scope is the section that does the work* caption, `TOOLS`/`SKILLS`, and the three hook names with `hub = control plane / project = execution plane`. |
| 3.2 | mark app availability accurately; Governance-as-permission-modes is CLI-only | **Yes.** Slide 21 carries `terminal only — the app handles approvals differently` and no app equivalent was invented. |
| 3.3 | delete slide 19 and the `stack_families` figure | **Yes.** Gone. The families survive as the stack's left-hand rail. |
| 3.4 | slide 18 untouched, still the most important slide | **Yes.** Unchanged. |
| 4.1 | generalise `two_levels`; three names, numbered steps, commands demoted, the no-code case stated | **Yes,** including the explicit line *The same split works with no code involved…* verbatim. |
| 4.2 | `skeletons` left root `research-hub/` → `planning-project/` | **Yes.** |
| 4.3 | replace `custom_layers` with a two-dimensional `commitment_axis` plot | **No — see below.** |
| 4.4 | `permission_dial` keeps every verbatim string, row order and the `bypassPermissions` danger marking; add a plain line and the terminal-only marker | **Yes,** all of it. |
| 5.1 | delete slide 33 (`arbiter_loop`); move `roadmap_5` to whichever slide opens the block | **Yes.** The figure is gone and the divider (32a) opens the block. |
| 5.2 | slide 32's two code boxes → plain instructions; keep the bar and the warning | **Yes.** Both boxes are 32px prose now; the bar keeps its `schematic — proportions illustrative, not measured` label and the bottom line is unchanged. |
| 5.3 | slide 33 unchanged, *probably* stays *probably*, project stays unnamed | **Yes** to all three. |
| 6 | a new closing section: three slides between safeguards and the close | **Yes** — 34a, 34, 35, 36, with the close as 37. |
| 6.1 | no sixth station; all five shown complete plus an off-rail `and one more thing` | **Yes,** and the delivered divider goes further: it also drops the oversized station number that every other divider carries. |
| 6.2 | the accident slide: bicycle image as supplied, two lines, the only comic slide, must not pre-empt the payoff | **Yes in substance, different image — see below.** |
| 6.3 | the rebuild slide: headline, subtitle, a four-stage `deck_pipeline`, *The draft was gone. The inputs were not.*, and not framed as a backup story | **Yes,** every string verbatim as specified. |
| 6.4 | reuse the nine-bar stack, all nine lit, each bar annotated with its role in making the deck | **Yes** — slide 36. |
| 6.5 | `close_thesis` becomes slide 37, unchanged, still last | **Believed yes.** Not verified — the slide could not be retrieved. See `README.md`. |
| 7 | renumbering: 36 → 37 slides | **Yes,** exactly as tabulated. |
| 8 | what must not change | **Held, with one exception — see below.** |
| 9 | re-time from an actual word count | **Not done.** The delivered slots still carry the old timings, including a 90-second hole where the deleted arbiter slide used to be. See `SPEAKER_NOTES.md` → Timing. |
| 10 | *explicitly not instructions* — the author's own note that `make_diagrams.py` was stale | **Still stale,** as expected. It renders two deleted figures and none of the four new ones. It no longer feeds the deck at all. |

---

## The four real divergences

### 1. §4.3 — `commitment_axis` was never built

**The brief asked for:** a two-dimensional plot replacing `custom_layers`, axes *How long it lasts*
(one session → forever) against *What it costs you in context* (nothing → paid on every single
session), with four things placed on it — a prompt, a skill, MCP, `AGENTS.md`. The insight was that a
skill and an AGENTS.md rule last exactly as long as each other but one is free until used and the other
is billed on every session. §4.3 was explicit that it must not collapse into a single ordered list,
because then *"it has become slide 18 again and the slide has failed."*

**What shipped:** slide 20, **"Five commands to start with"** — a three-column table of `/model`,
`/effort`, `/init`, `/plan`, `/status`, with a column naming the layer each one reaches.

This is not a partial implementation of §4.3; it is a different slide answering a different question.
The brief's diagnosis was that slide 21 duplicated slide 18. The delivered deck fixes that by removing
the duplication rather than by re-drawing it — slide 20 now teaches commands, which slide 18 does not
cover at all, so there is nothing left to duplicate.

What survived of §4.3 is its promotion ladder, compressed into slide 20's bottom line:
*Type it first. Write it down only when you catch yourself typing it a third time.* The two-dimensional
insight about cost-versus-lifetime is not on any slide.

**If you rebuild this deck:** the §4.3 insight is genuinely good and is now unsaid. Slide 18's `Why`
column gestures at it (`read every session, costs context every session` versus `loaded only when it is
relevant`) but does not state it. Consider adding it to slide 18 rather than as a new slide.

### 2. §6.2 — the bicycle photograph became a cartoon

**The brief asked for:** a *"stick-through-a-bicycle-front-wheel image uploaded with the brief"*, used
as supplied.

**What shipped:** `meme.jpg` (omitted from this repository; third-party) — the widely-circulated
three-panel cartoon of a cyclist deliberately putting a stick through their own front wheel and going
over the handlebars. `500 × 680`, placed right of centre with no border.

Same joke, and arguably better staged: the cartoon is instantly legible from the back of a room in a way
a photograph of a damaged wheel would not be. The two caption lines are verbatim as §6.2 specified, and
the slide still does what §6.2 required — states the loss and nothing else.

One thing to flag: the cartoon is not original work. For a talk, fine. If this deck is ever published,
that is worth a second thought. See `FIGURES.md`.

### 3. §8 — `{elevation.capture}` was dropped

§8 froze `DESIGN.md` in full. One thing in it did not survive: the `{elevation.capture}` shadow that
`../initial/DESIGN.md` *(not carried into this repository)* § 5 reserved for the five photographic assets. The delivered deck has **zero**
`box-shadow` declarations. Captures get a 12px radius and a hairline border and nothing else.

This reads as a considered decision rather than an oversight — on this pale ground the hairline is
enough, and every capture is placed consistently. `DESIGN.md` in this folder records it as diff item 3
and recommends deleting the token rather than restoring the shadow.

### 4. Three things nobody asked for

| | What | Where it came from |
|---|---|---|
| **slide 29b, "Printed"** | a photograph of the finished 3D print beside a 44px statement of the triangle count | No brief. It turns slide 29's Cycles render from a plausible render into a demonstrably real object, which is the strongest thing it could do. |
| **slide 34a's missing station number** | every other divider opens with `01`–`05`; the coda divider has nothing | §6.1 said no sixth station. Dropping the number too is the same idea carried one step further. |
| **first-person notes** | the notes were not just rewritten per §1.5 but re-registered from written script to spoken cue notes | Follows from §1.5 in spirit. It does mean the delivered notes cannot be word-counted for timing the way the first version could. |

---

## Things that survived every pass

Worth knowing, because these are the load-bearing parts:

- **Slide 18, the routing rule.** Untouched from the first version. Still four condition → destination
  rows with a `Why` column, still the most portable thing in the talk.
- **Every VERBATIM string.** `opus[1m]`, the `AGENTS.md` section headings, the three hook names,
  `docs/specs/feature-name/`, all four permission-mode names plus the two outside the cycle, the eight
  protected paths, both shell transcripts on slide 8, the status-bar figures on slide 28 (placeholders in this repository), and the API error on
  slide 33 — character for character, including the demoted ones.
- **The API error, in full.** Four lines, unedited, at 28px mono. The largest quoted material in the
  deck.
- **Slide 33 does not name the project.** Held by §5.3 and §8, and held on the slide.
- **Geometry invariance.** All three motifs are byte-identical across their placements. Eight stack
  placements, seven roadmap placements, five era-rail placements, nothing moving.
- **The success-stories block.** §8 froze slides 24–31 and they are unchanged, apart from 29b being
  inserted.
- **`probably not safe` keeps its "probably".**

---

## And then four slides were cut anyway

The delivered deck marks four slides `data-deck-skip` — they are in the file but were not shown:

| Slide | Title | Note |
|---|---|---|
| 08 | The Agent-Computer Interface | On the first version's **never-cut** list. |
| 20 | Five commands | The slide that replaced §4.3. |
| 23 | AGENTS.md rules | Its own notes call it *"the highest-return thing in this entire talk"*. |
| 31 | What it did not do | Also on the never-cut list, and marked *worth overrunning*. |

`../initial/SPEAKER_NOTES.md` *(not carried into this repository)* nominated slides 5, 19, 23, 28 and 34 as the tier-1 cuts. Of those, only
23 was actually cut. That is the honest record of what a live 40-minute slot does to a plan, and it is
the single most useful thing in this file for anyone giving the talk again.

---
