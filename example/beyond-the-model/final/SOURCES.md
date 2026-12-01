# Sources — as delivered

Every external claim that appears on a **delivered** slide, with where it came from and when it was
checked. Carried forward from `../initial/SOURCES.md` *(not carried into this repository)* and pruned to the deck that exists: entries for
deleted slides are gone, and the claims the build added are listed at the end with an honest note on
which of them are unsourced.

All checks performed **2026-07-29** unless noted. The rule was unchanged: **primary sources only** for
dates — arXiv metadata, GitHub release tags and API, official docs, official press releases. Where a
secondary blog and a primary source disagreed, the primary source won and the blog claim was dropped.

Four slides carry a citation footnote: 4, 5, 6 and 9. Those four footnotes are the only citations
visible to the audience, and they are quoted verbatim in `02_history.md`.

---

## Papers — verified against the arXiv API

Queried `https://export.arxiv.org/api/query?id_list=<id>`; dates are arXiv v1 submission dates, titles
and first authors as returned.

| Claim | Slide | arXiv ID | v1 date | Title (as returned) | First author |
|---|---|---|---|---|---|
| Transformer | 4 | 1706.03762 | 2017-06-12 | Attention Is All You Need | Ashish Vaswani |
| GPT-3 / few-shot prompting | 4 | 2005.14165 | 2020-05-28 | Language Models are Few-Shot Learners | Tom B. Brown |
| Chain-of-thought | 5 | 2201.11903 | 2022-01-28 | Chain-of-Thought Prompting Elicits Reasoning in Larg… | Jason Wei |
| InstructGPT / RLHF | 5 | 2203.02155 | 2022-03-04 | Training language models to follow instructions with… | Long Ouyang |
| ReAct | 6 | 2210.03629 | 2022-10-06 | ReAct: Synergizing Reasoning and Acting in Language… | Shunyu Yao |
| Toolformer | 6 | 2302.04761 | 2023-02-09 | Toolformer: Language Models Can Teach Themselves to… | Timo Schick |
| SWE-agent / ACI | 7, 8 | 2405.15793 | 2024-05-06 | SWE-agent: Agent-Computer Interfaces Enable Automate… | John Yang |
| OpenHands | 7 | 2407.16741 | 2024-07-23 | OpenHands: An Open Platform for AI Software Develope… | Xingyao Wang |

Note the ReAct date: **October 2022**, though its influence lands in 2023. Slide 6 places it in the
2023 era and its speaker notes say so out loud — *"the ReAct paper is October 2022, but its influence
lands through 2023"* — rather than misdating the paper. The slide-6 footnote gives the ID without a
year for the same reason.

Named on a slide without a footnote citation, deliberately: **BERT** (Devlin et al. 2018) and
**GPT-2** (Radford et al. 2019) on slide 4, given as author-and-year only; **Reflexion** and
**AutoGen · MetaGPT · CrewAI** on slide 6; **Agent S** on slide 7. Each is a name the audience can
search, and none of them carries a dated claim.

---

## Dates on the era footnotes

| Claim | Slide | Value | Source |
|---|---|---|---|
| LangChain open-sourced | 5 | Oct 2022 | project history |
| ChatGPT | 5 | 2022-11-30 | OpenAI announcement |
| AutoGPT | 6 | 2023-03-30 | repository history |
| CrewAI first PyPI release | 6 | Dec 2023 | PyPI release history |
| MCP announced | 7 | 2024-11-25 | Anthropic announcement |

---

## Standards and governance — slide 9

**Agentic AI Foundation (AAIF)** — formed **2025-12-09** by the Linux Foundation. Anchor project
contributions: Model Context Protocol (Anthropic), goose (Block), AGENTS.md (OpenAI). Those three are
what the slide footnote names in its parenthesis.
Source: <https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation>
(also mirrored at <https://aaif.io/press/>).

**A2A (Agent-to-Agent)** — verified from the GitHub API for `a2aproject/A2A`, not from blogs:

| Fact | Value | Source |
|---|---|---|
| repo created | 2025-03-25 | GitHub API `created_at` |
| `v1.0.0` tag published | **2026-03-12** | GitHub API `/releases` |
| `v1.0.1` tag published | 2026-05-28 | GitHub API `/releases` |
| v1.0 headline features | multi-protocol bindings and version negotiation; multi-tenancy on a single endpoint; **signed Agent Cards** for cryptographic identity verification | <https://a2a-protocol.org/latest/announcing-1.0/> |

The slide's speaker notes use the signed-Agent-Cards fact — *"so one agent can verify another's
identity"* — and nothing else from that list.

> **Discarded claim, and this is the one to know if you are challenged.** Several secondary articles
> date A2A v1.0 to *2026-04-09* and assert "150+ production organisations, 22,000+ GitHub stars, SDKs
> in five languages". The official v1.0 announcement states none of that, and the GitHub release tag
> is 2026-03-12. **The slide cites the tag date and makes no adoption claim.** If anyone quotes the
> April date at you, that is where the discrepancy comes from.

The star count that appeared in `../initial/SOURCES.md` *(not carried into this repository)* (25,093 as of 2026-07-29) is **not** on any
delivered slide and is therefore no longer a claim this deck makes.

---

## Claude Code behaviour — slides 12, 20, 21, 33

Local version at the time of checking: **Claude Code 2.1.220** (`claude --version`).

### Permission modes — slide 21

Six modes are documented. The slide shows **four** and names the other two as outside the dial.

| Mode | Runs without asking | On the slide? |
|---|---|---|
| `default` | reads only | yes — row 1 |
| `acceptEdits` | reads, file edits, and `mkdir` `touch` `rm` `rmdir` `mv` `cp` `sed` in scope | yes — row 2, abbreviated to `mkdir/mv/cp/rm/sed` |
| `plan` | reads, plus classifier-approved commands when auto mode is available | yes — row 3, the marked one |
| `auto` | everything, with background classifier safety checks | yes — row 4 |
| `dontAsk` | only pre-approved tools | named as outside the cycle, `(CI)` |
| `bypassPermissions` | everything | named as outside the cycle, `(containers only)` |

- `default` is **labelled "Manual"** in the CLI, `claude --help`, the VS Code and JetBrains
  extensions, and the desktop app; its config value remains `default`. The slide carries this as
  `reads only  (shown as Manual)`.
- Sources: <https://code.claude.com/docs/en/permission-modes>,
  <https://code.claude.com/docs/en/permissions>

**Two places the slide simplifies the documented behaviour. Know both before you present it.**

1. **The cycle.** The slide says `default -> acceptEdits -> plan -> auto`. The docs say `Shift+Tab`
   cycles `default → acceptEdits → plan`, with optional modes slotting in **after** `plan` —
   `bypassPermissions` first and `auto` last — when they are available. So the slide's four-step
   cycle is what a user with auto available and bypass unavailable sees, not the general rule. If
   somebody's terminal cycles differently, that is why.
2. **`plan` "reads only".** The slide says `reads only; proposes, never edits`. The docs are more
   precise: plan mode reads, and may also run classifier-approved commands where auto mode is
   available. "Never edits" is correct; "reads only" is a simplification.

**Protected paths** — writes are never auto-approved except in `bypassPermissions` (and in planning
sessions with bypass available). The slide lists eight: `.git`, `.claude`, `.vscode`, `.mcp.json`,
`.bashrc`, `.zshrc`, `.gitconfig`, `.npmrc`. The documented set is larger — also `.config/git`,
`.idea`, `.husky`, `.cargo`, `.devcontainer`, `.yarn`, `.mvn`, `.gitmodules`, `.profile`, `.envrc`,
`.claude.json` and others, with `.claude/worktrees` excepted. `permissions.allow` rules do **not**
pre-approve protected-path writes.
Source: <https://code.claude.com/docs/en/permission-modes#protected-paths>

### Auto mode — slide 21's fourth row, and the notes

A separate classifier reviews actions before they run. Blocked by default includes `curl | bash`,
force push, `git reset --hard`, `terraform destroy`, mass cloud deletion, and printing a live
credential into the transcript. Two details worth having ready:

1. **Boundaries you state in conversation are honoured but are not durable.** If you say "don't push",
   the classifier blocks matching actions even where default rules would allow them — but boundaries
   are re-read from the transcript each time, so **compaction can lose them**. For a hard guarantee,
   use a `deny` rule.
2. The classifier sees user messages, tool calls and CLAUDE.md, but **tool results are stripped**, so
   hostile file or web content cannot manipulate it directly.

Source: <https://code.claude.com/docs/en/permission-modes#eliminate-prompts-with-auto-mode>

### Slash commands — slide 20

`/model`, `/init`, `/plan`, `/status` and `/help` are documented built-ins.
Source: <https://code.claude.com/docs/en/commands>

**`/effort` is not in the command list `../initial/SOURCES.md` *(not carried into this repository)* verified**, and it appears on two
delivered slides — as a table row on slide 20 and as one of the "two decisions, two commands" on
slide 12. Re-verify it against `/help` on the machine you present from before claiming it from the
podium. The same applies to `"effortLevel"` in the `settings.json` excerpt on slide 12: `opus[1m]` was
verified, `effortLevel` was not.

`/feedback`, on slide 33, is likewise not in the verified list. It is the right advice regardless —
file the request IDs — but check the command name.

### Skills and always-on context — slide 18's `Why` column

Custom commands have merged into skills: `.claude/commands/deploy.md` and
`.claude/skills/deploy/SKILL.md` both produce `/deploy` and behave the same way; existing `commands/`
files keep working. **A skill's body loads only when used**, so long reference material costs almost
nothing until needed — unlike CLAUDE.md content, which is always in context. That asymmetry is exactly
what slide 18's `Why` column claims, row by row.
Source: <https://code.claude.com/docs/en/slash-commands>

---

## Claims the build added

Six things are on a delivered slide that `../initial/SOURCES.md` *(not carried into this repository)* never covered, because the slides
carrying them did not exist when it was written.

| Claim | Slide | Status |
|---|---|---|
| `hermes/openclaw` as alternative front ends | 15 | **Unsourced.** Named in a 26px aside and in the notes as "worth knowing", with no version, date or capability claim attached. That is about as safely as it can be said, but nothing in this package verifies either project exists as described. Check before you say it. |
| `"SessionStart"` `"PermissionRequest"` `"Stop"` hook names | 15 | Local — from `~/.claude/settings.json` on the presenting machine. Re-derive rather than trust. |
| `/effort`, `effortLevel` | 12, 20 | See above. Unverified. |
| The API error text | 33 | **Primary, and the strongest evidence in the deck.** Quoted character for character from the error as received, including `Opus 5 (1M context)'s`. Do not tidy it. |
| The `deck_pipeline` chain: Notion → Claude Code → seven markdown files → `claude.ai/design` | 35 | First-hand account of the rebuild. Not externally sourceable and does not need to be. |
| A triangle count on the final-object slide | 29b | Local — reported by the importer for the exported file. **Placeholder in this repository**; re-derive your own. |

---

## Where the post-cutoff gap was filled

The model that wrote the first draft has a May 2026 knowledge cutoff and the talk was 2026-07-30, so
June–July 2026 was searched explicitly. What that surfaced and how the delivered deck treats it:

- **A2A v1.0 and its `v1.0.1` patch** — on slide 9, dated from GitHub tags.
- **WebMCP, OSI (Open Semantic Interchange), ACP (IBM/AGNTCY)** — found in secondary coverage only.
  **On no slide.** They survive as a one-line mention in the slide-9 speaker notes' territory so a
  question can be answered without asserting specifics from the podium.
- Nothing else from June–July 2026 changes the argument.

---

## Local claims — verified against the machine, not the web

Every number on slides 24 to 30 was re-derived from git and the filesystem rather than recalled. The
delivered package kept the exact commands in a provenance file that is **not carried into this
repository**. The delivered figures describe private research and are **not reproduced** here; the
kinds of figure the delivered slides claimed were:

```
[a file count and a line count for the control layer]        slide 24
[seven repositories, named]                                  slide 24
[a line count for a quickly built tool]                      slide 25
[line counts for the backend and the frontend]               slide 27
[input and output dimensions, as printed by the tool]        slide 28
[output counts and verified properties]                      slide 28
[a count for the final object]                               slide 29b
[a count of lines removed in a cleanup pass]                 slide 31
```

If any of these is ever edited, re-derive it. Do not adjust a number to fit a line.

---

## Not sourced externally, and deliberately so

The speaker's own working notes — a private notebook holding the historical pass, the taxonomy, the CLI
guide, the safeguards-benchmarking page and the meetup ideas page — are the **skeleton** of this talk,
not citations. Slide 35 names four of them as stage 1 of the rebuild chain. Where they conflicted with
current official docs, as with the permission modes, the docs won and the correction is noted above.

---
