#!/usr/bin/env python3
"""Generate every diagram for the "Beyond the Model" deck as SVG.

Palette and rules: DESIGN.md ("Goodsell Light"; in this repository see
  ../../../final/DESIGN.md), sampled from a molecular painting by David Goodsell
  (the image is not in this repository). Three tiers per hue:
  .ink (>=4.5:1, text) / .line (>=3:1, marks) / .fill (areas only, never text).
  Cyan is reserved for the LIT state and means nothing else anywhere in the deck.

All figures are 2560x1440 with a TRANSPARENT background, drawn for the pale
#FAF8FB page ground. These are reference renders / per-figure fallbacks — the
deck itself is redrawn by Claude Design from the block-file specs.

Usage:  python3 make_diagrams.py [outdir]
Then:   rsvg-convert -w 2560 in.svg -o out.png
"""
from __future__ import annotations

import sys
from pathlib import Path

W, H = 2560, 1440

# ---------------------------------------------------------------- palette
# Goodsell Light — see ../../DESIGN.md. Every value measured, not chosen.
# Three tiers per hue: .ink (>=4.5:1 text) / .line (>=3:1 marks) / .fill (areas only).
PAGE = "#FAF8FB"         # slide ground
SURFACE = "#F2EDF4"      # raised cards, code blocks
BAND = "#DCD0DF"         # divider grounds, emphasised fills
HAIRLINE = "#D8CEDC"     # 1.44:1 — decorative only, never load-bearing
INK = "#1A1618"          # primary text, 16.97:1
DIM = "#5C5560"          # secondary text, 6.80:1   (was MUTED)
FAINT = "#8E8796"        # 3.28:1 — meaning-bearing neutral strokes

# accent constants bind to the .ink tier so they are safe as BOTH text and strokes
CYAN = "#1E646E"         # the lit element, always
BLUE = "#1E5F90"         # Action family
GREEN = "#416536"        # Context family
GOLD = "#665C00"         # "the problem it opened", governance
VIOLET = "#7F4784"       # Research layer
RUST = "#90453C"         # failure, refusal, withheld

# .fill tier — areas and lit bands ONLY. Never text, never strokes under 2px.
CYAN_FILL = "#8BCED8"
BLUE_FILL = "#67A6D5"
GREEN_FILL = "#6C9E5C"
GOLD_FILL = "#F6E75F"
VIOLET_FILL = "#A66FAB"
RUST_FILL = "#9E544B"

# legacy aliases so the one-off figures keep working, now pointing at safe tiers
BLUE = CYAN
SAGE = GREEN
PALE = DIM
NAVY = INK
SURFACE_HI = BAND

SANS = "Noto Sans, DejaVu Sans, Helvetica, sans-serif"
MONO = "DejaVu Sans Mono, Liberation Mono, monospace"

# ---------------------------------------------------------------- primitives


def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def rr(x, y, w, h, r=12, fill="none", stroke="none", sw=2, dash=None, op=1.0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' opacity="{op}"' if op != 1.0 else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" ry="{r}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}{o}/>')


def txt(x, y, s, size=32, fill=INK, anchor="start", weight="400", family=SANS,
        ls=None, op=1.0):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    l = f' letter-spacing="{ls}"' if ls else ""
    o = f' opacity="{op}"' if op != 1.0 else ""
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}"{a}{l}{o}>{esc(s)}</text>')


def wrap(x, y, s, size=28, fill=DIM, width=40, lh=1.42, family=SANS, weight="400",
         anchor="start"):
    """Crude word-wrap at `width` characters, emitted as tspans."""
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        if len(cur) + len(w_) + 1 <= width:
            cur = (cur + " " + w_).strip()
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    out = [f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
           f'font-weight="{weight}" fill="{fill}"{a}>']
    for i, ln in enumerate(lines):
        dy = 0 if i == 0 else size * lh
        out.append(f'<tspan x="{x}" dy="{dy:.1f}">{esc(ln)}</tspan>')
    out.append("</text>")
    return "".join(out), len(lines)


def line(x1, y1, x2, y2, stroke=FAINT, sw=2, dash=None, cap="round", op=1.0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linecap="{cap}"{d} opacity="{op}"/>')


def arrow(x1, y1, x2, y2, stroke=BLUE, sw=3, dash=None, mid=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{sw}" stroke-linecap="round"{d} marker-end="url(#ah-{mid or "t"})"/>')


def defs():
    heads = {"t": BLUE, "g": GOLD, "d": DIM, "s": SAGE}
    m = []
    for k, c in heads.items():
        m.append(f'<marker id="ah-{k}" viewBox="0 0 10 10" refX="9" refY="5" '
                 f'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                 f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{c}"/></marker>')
    return "<defs>" + "".join(m) + "</defs>"


def svg(body: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}">{defs()}{body}</svg>')


def heading(s, sub=None):
    o = [txt(120, 130, s, 62, INK, weight="600")]
    if sub:
        o.append(txt(120, 186, sub, 30, DIM))
    return "".join(o)


def chip(x, y, s, size=24, fill=BLUE, pad=18, h=44):
    w_ = len(s) * size * 0.62 + pad * 2
    return (rr(x, y, w_, h, h / 2, fill="none", stroke=fill, sw=2)
            + txt(x + w_ / 2, y + h * 0.68, s, size, fill, anchor="middle",
                  family=MONO)), w_


def code_box(x, y, w, lines, size=26, title=None, accent=BLUE):
    """Monospace block with a left accent rule."""
    lh = size * 1.55
    head = 52 if title else 0
    h = head + len(lines) * lh + 44
    out = [rr(x, y, w, h, 14, fill=SURFACE, stroke=HAIRLINE, sw=1.5),
           f'<rect x="{x}" y="{y+10}" width="4" height="{h-20}" fill="{accent}"/>']
    if title:
        out.append(txt(x + 30, y + 40, title, 24, accent, weight="600",
                       family=MONO, ls="1.5"))
    for i, ln in enumerate(lines):
        out.append(txt(x + 30, y + head + 34 + i * lh, ln, size,
                       INK if not ln.startswith("#") else DIM, family=MONO))
    return "".join(out), h


# ---------------------------------------------------------------- motif 1: stack
LAYERS = [
    ("Runtime", "which model, where it runs", "substrate"),
    ("Token", "what stays in context", "substrate"),
    ("Knowledge", "what it remembers and retrieves", "context"),
    ("Governance", "what it may do, and when to ask", "context"),
    ("Tool", "what it can reach and execute", "action"),
    ("Skill", "reusable procedures it can invoke", "action"),
    ("Interface", "how you and it meet", "coordination"),
    ("Orchestration", "how work is routed and resumed", "coordination"),
    ("Research", "hypotheses, literature, experiments", "research"),
]
FAMILY_COLOR = {"substrate": DIM, "context": GREEN, "action": BLUE,
                "coordination": INK, "research": VIOLET}
# The lit band is ALWAYS cyan.fill — "lit" and "which family" are two orthogonal
# signals, so the family hue lives in the left rule and the bracket, never the fill.
# (Assigning the fill per-family made Substrate and Coordination barely light up:
# their neutral tints sit 1.41:1 from the page.)
FAMILY_LABEL = {"substrate": "SUBSTRATE", "context": "CONTEXT", "action": "ACTION",
                "coordination": "COORDINATION", "research": "RESEARCH"}


def stack_fig(title, sub=None, lit_families=(), notes=None, show_families=False,
              right_col=None, vendor_split=False):
    """The nine-layer stack, bottom-to-top, with an optional lit family."""
    body = [heading(title, sub)]
    x, w = 150, 1180
    bh, gap = 108, 14
    y0 = 1330 - bh
    for i, (name, desc, fam) in enumerate(LAYERS):
        y = y0 - i * (bh + gap)
        lit = (fam in lit_families) if lit_families else False
        col = FAMILY_COLOR[fam]
        if lit_families and not lit:
            # dimmed = page ground + hairline + muted label. Lighter, NOT darker,
            # and at full opacity — DESIGN.md forbids dimming by transparency.
            fill, stroke, tc, dc, op = PAGE, HAIRLINE, DIM, DIM, 1.0
        elif lit_families and lit:
            fill, stroke, tc, dc, op = CYAN_FILL, col, INK, INK, 1.0
        else:
            fill, stroke, tc, dc, op = SURFACE, col, INK, DIM, 1.0
        body.append(rr(x, y, w, bh, 10, fill=fill, stroke=stroke, sw=3 if lit else 1.8, op=op))
        body.append(f'<rect x="{x}" y="{y+8}" width="6" height="{bh-16}" fill="{col}" '
                    f'opacity="1"/>' if (lit or not lit_families) else
                    f'<rect x="{x}" y="{y+8}" width="6" height="{bh-16}" fill="{HAIRLINE}"/>')
        body.append(txt(x + 34, y + 46, name, 36, tc, weight="600", op=op))
        body.append(txt(x + 34, y + 84, desc, 25, dc, op=op))

    # family brackets on the left
    if show_families or lit_families:
        seen = {}
        for i, (_, _, fam) in enumerate(LAYERS):
            seen.setdefault(fam, []).append(i)
        for fam, idxs in seen.items():
            top = y0 - max(idxs) * (bh + gap)
            bot = y0 - min(idxs) * (bh + gap) + bh
            lit = (fam in lit_families) if lit_families else True
            col = FAMILY_COLOR[fam] if lit else FAINT
            bx = x - 34
            body.append(line(bx, top + 6, bx, bot - 6, col, 4 if lit else 2))
            body.append(f'<text x="{bx-22}" y="{(top+bot)/2}" font-family="{SANS}" '
                        f'font-size="21" font-weight="700" fill="{col}" '
                        f'text-anchor="middle" letter-spacing="2.5" '
                        f'transform="rotate(-90 {bx-22} {(top+bot)/2})">'
                        f'{FAMILY_LABEL[fam]}</text>')

    if vendor_split:
        # brace showing what the vendor ships vs what you build
        vx = x + w + 70
        y_runtime_bot = y0 + bh
        y_runtime_top = y0
        body.append(rr(vx, y_runtime_top, 14, y_runtime_bot - y_runtime_top, 7,
                       fill=FAINT))
        t, n = wrap(vx + 40, y_runtime_top + 46,
                    "The vendor ships this. It changes under you every few months.",
                    28, DIM, width=26)
        body.append(t)
        y_you_top = y0 - 8 * (bh + gap)
        y_you_bot = y0 - 1 * (bh + gap) + bh
        body.append(rr(vx, y_you_top, 14, y_you_bot - y_you_top, 7, fill=CYAN))
        t2, _ = wrap(vx + 34, (y_you_top + y_you_bot) / 2 - 60,
                     "You build this. It is yours, it is portable, and it is where "
                     "the leverage actually is.", 30, INK, width=25)
        body.append(t2)

    if right_col:
        rx = x + w + 90
        ry = 300
        for kind, payload in right_col:
            if kind == "code":
                title_, lines = payload
                b, hh = code_box(rx, ry, 990, lines, 25, title_)
                body.append(b)
                ry += hh + 34
            elif kind == "text":
                t, n = wrap(rx, ry + 30, payload, 30, DIM, width=38)
                body.append(t)
                ry += n * 44 + 40
            elif kind == "head":
                body.append(txt(rx, ry + 34, payload, 34, INK, weight="600"))
                ry += 66

    if notes:
        body.append(txt(150, 1400, notes, 26, DIM, family=MONO))
    return svg("".join(body))


# ---------------------------------------------------------------- motif 2: timeline
ERAS = [
    ("2017–2020", "foundation models become\ngeneral-purpose text engines",
     ["Transformer — attention is all you need", "BERT, GPT-2 — reusable pretrained bases",
      "GPT-3 — prompting becomes the interface"],
     "How do we tell a general model what to do,\ngive it enough context, and trust its output?"),
    ("2022", "instruction following\nand reasoning prompts",
     ["InstructGPT / RLHF — bigger ≠ more obedient", "Chain-of-thought — reasoning as a design object",
      "LangChain — wiring LLMs into applications", "ChatGPT — LLMs go mainstream"],
     "Prompting works, but it is brittle.\nWe need repeatable procedures and context management."),
    ("2023", "the first agent boom",
     ["Toolformer / ReAct — reason, act, observe", "AutoGPT — goals, decomposition, loops",
      "Reflexion — verbal self-correction in memory", "AutoGen · MetaGPT · CrewAI — multi-agent"],
     "Can we go from chatbot to worker?\nOnly if we solve memory, tools, supervision, state, safety."),
    ("2024", "agent-computer interfaces\nand stateful orchestration",
     ["SWE-agent — the Agent-Computer Interface", "OpenHands — agents work like developers",
      "Agent S — graphical computer use", "MCP — an open protocol for tools and data"],
     "Agents need real interfaces, stable state and\nexecution sandboxes — not just better prompts."),
    ("2025–2026", "production stacks,\nstandards, and security",
     ["Agents SDKs; Claude Code; Codex", "MCP → Agentic AI Foundation (Dec 2025)",
      "A2A v1.0 under the Linux Foundation", "Tool poisoning, prompt injection, least privilege"],
     "The question is no longer autonomy. It is control:\ninspectable, composable, secure, useful."),
]


ERA_CITES = [
    "Vaswani et al. 2017 (arXiv:1706.03762) · Devlin et al. 2018 · Radford et al. 2019 · Brown et al. 2020 (arXiv:2005.14165)",
    "Ouyang et al. 2022 (arXiv:2203.02155) · Wei et al. 2022 (arXiv:2201.11903) · LangChain open-sourced Oct 2022 · ChatGPT 2022-11-30",
    "Schick et al. 2023 (arXiv:2302.04761) · Yao et al. ReAct (arXiv:2210.03629) · AutoGPT 2023-03-30 · CrewAI first PyPI release Dec 2023",
    "Yang et al. SWE-agent 2024 (arXiv:2405.15793) · Wang et al. OpenHands (arXiv:2407.16741) · MCP announced 2024-11-25",
    "AAIF formed 2025-12-09 (MCP, goose, AGENTS.md) · A2A v1.0.0 tagged 2026-03-12, v1.0.1 2026-05-28 · verified 2026-07-29",
]


def timeline_fig(lit_idx, title=None, sub=None, extra=None):
    era_t, era_sub, beats, problem = ERAS[lit_idx]
    extra = extra or ERA_CITES[lit_idx]
    body = [heading(title or f"{era_t}", sub or era_sub.replace("\n", " "))]

    # the rail
    ry = 430
    x0, x1 = 150, W - 150
    body.append(line(x0, ry, x1, ry, FAINT, 3))
    n = len(ERAS)
    seg = (x1 - x0) / n
    for i, (t, s, _, _) in enumerate(ERAS):
        cx = x0 + seg * (i + 0.5)
        lit = i == lit_idx
        r = 22 if lit else 13
        if lit:
            body.append(f'<circle cx="{cx}" cy="{ry}" r="{r}" fill="{CYAN_FILL}" '
                        f'stroke="{CYAN}" stroke-width="3"/>')
        else:
            body.append(f'<circle cx="{cx}" cy="{ry}" r="{r}" fill="{FAINT}"/>')
        body.append(txt(cx, ry - 56, t, 34 if lit else 27,
                        INK if lit else DIM, anchor="middle",
                        weight="700" if lit else "400", family=MONO))
        # era subtitle under the rail, two lines
        for j, ln in enumerate(s.split("\n")):
            body.append(txt(cx, ry + 56 + j * 30, ln, 22, DIM, anchor="middle"))

    # beats for the lit era
    bx = 150
    by = 640
    body.append(txt(bx, by, "What happened", 30, BLUE, weight="700", ls="3"))
    for i, b in enumerate(beats):
        yy = by + 70 + i * 74
        body.append(f'<circle cx="{bx+11}" cy="{yy-11}" r="6" fill="{BLUE}"/>')
        body.append(txt(bx + 42, yy, b, 34, INK))

    # the problem it opened
    px = 1330
    body.append(txt(px, by, "The problem it opened", 30, GOLD, weight="700", ls="3"))
    lines = problem.split("\n")
    bh_ = 52 * len(lines) + 56
    body.append(rr(px - 34, by + 30, 1010, bh_, 12, fill=GOLD_FILL))
    body.append(rr(px - 34, by + 30, 6, bh_, 3, fill=GOLD))
    for j, ln in enumerate(lines):
        body.append(txt(px + 4, by + 92 + j * 52, ln, 34, INK))

    if extra:
        body.append(line(150, 1290, W - 150, 1290, FAINT, 1.5, op=0.6))
        body.append(txt(150, 1345, extra, 22, FAINT, family=MONO))
    return svg("".join(body))


# ---------------------------------------------------------------- one-off figures
def fig_blackbox():
    body = [heading("Two mental models",
                    "Most researchers are still holding the one on the left")]
    # left: black box
    lx, ly = 190, 420
    body.append(txt(lx, ly - 60, "THE BLACK BOX", 28, DIM, weight="700", ls="4"))
    body.append(rr(lx, ly, 900, 560, 18, fill=SURFACE, stroke=FAINT, sw=2, dash="10 8"))
    body.append(rr(lx + 300, ly + 190, 300, 180, 14, fill=INK, stroke=FAINT, sw=2))
    body.append(txt(lx + 450, ly + 296, "?", 110, DIM, anchor="middle", weight="700"))
    body.append(txt(lx + 60, ly + 120, "prompt", 34, INK, family=MONO))
    body.append(arrow(lx + 200, ly + 108, lx + 292, ly + 230, DIM, 3, mid="d"))
    body.append(arrow(lx + 610, ly + 280, lx + 760, ly + 380, DIM, 3, mid="d"))
    body.append(txt(lx + 700, ly + 450, "answer", 34, INK, family=MONO))
    t, _ = wrap(lx, ly + 620, "Everything interesting is inside the model. "
                "Progress means waiting for a better model.", 30, DIM, width=42)
    body.append(t)

    # right: the stack
    rx, ry2 = 1370, 420
    body.append(txt(rx, ry2 - 60, "THE ACTUAL SYSTEM", 28, BLUE, weight="700", ls="4"))
    names = ["Orchestration", "Interface", "Skill", "Tool",
             "Governance", "Knowledge", "Token", "Runtime  ← the model"]
    cols = [GOLD, GOLD, BLUE, BLUE, SAGE, SAGE, PALE, PALE]
    bh = 62
    for i, (nm, c) in enumerate(zip(names, cols)):
        y = ry2 + i * (bh + 10)
        last = i == len(names) - 1
        body.append(rr(rx, y, 900, bh, 9,
                       fill=SURFACE_HI if last else SURFACE,
                       stroke=c, sw=2.5 if last else 1.8))
        body.append(f'<rect x="{rx}" y="{y+7}" width="5" height="{bh-14}" fill="{c}"/>')
        body.append(txt(rx + 28, y + 42, nm, 30,
                        INK if not last else PALE, weight="600" if last else "400"))
    t2, _ = wrap(rx, ry2 + 620, "The model is one layer of nine. The other eight "
                 "are yours to design — and they are why two people get very "
                 "different results from the same model.", 30, INK, width=42)
    body.append(t2)
    return svg("".join(body))


def fig_roadmap(active=None):
    body = [heading("Where we are going", "Four ideas and some receipts")]
    stops = ["How we got here", "The nine layers",
             "How to set it up", "What it actually did", "Where it breaks"]
    x0, x1 = 180, W - 180
    y = 700
    seg = (x1 - x0) / len(stops)
    body.append(line(x0 + 40, y, x1 - 40, y, FAINT, 3))
    for i, s in enumerate(stops):
        cx = x0 + seg * (i + 0.5)
        lit = (active == i)
        col = CYAN if lit else FAINT
        body.append(f'<circle cx="{cx}" cy="{y}" r="{26 if lit else 16}" fill="{col}"/>')
        body.append(txt(cx, y - 70, f"0{i+1}", 30, col, anchor="middle",
                        weight="700", family=MONO))
        t, _ = wrap(cx, y + 90, s, 32, INK if lit else DIM, width=16, anchor="middle")
        body.append(t)
    return svg("".join(body))


def fig_aci():
    body = [heading("The 2024 insight that reframed everything",
                    "SWE-agent: agents need their own interface, not just better prompts")]
    ly, w_, h_ = 400, 940, 700
    # left: generic shell
    body.append(txt(190, ly - 50, "A GENERIC SHELL", 28, DIM, weight="700", ls="4"))
    body.append(rr(190, ly, w_, h_, 16, fill=SURFACE, stroke=FAINT, sw=2))
    b, _ = code_box(230, ly + 50, w_ - 80,
                    ["$ cat src/very_long_file.py", "# ...900 lines scroll past...",
                     "$ sed -i 's/foo/bar/' file.py", "# did that even apply?",
                     "$ python -m pytest", "# 4000 lines of output"], 24)
    body.append(b)
    t, _ = wrap(230, ly + 470, "The agent burns context reading noise, edits blind, "
                "and cannot tell whether it succeeded.", 29, DIM, width=40)
    body.append(t)

    # right: purpose-built ACI
    rx = 1430
    body.append(txt(rx, ly - 50, "AN AGENT-COMPUTER INTERFACE", 28, BLUE,
                    weight="700", ls="4"))
    body.append(rr(rx, ly, w_, h_, 16, fill=SURFACE, stroke=BLUE, sw=2.5))
    b2, _ = code_box(rx + 40, ly + 50, w_ - 80,
                     ["open src/parser.py 120", "# shows 100 lines, with numbers",
                      "edit 132:135", "# re-lints, refuses if syntax breaks",
                      "run_tests tests/test_parser.py", "# 1 failure, summarised"],
                     24, accent=BLUE)
    body.append(b2)
    t2, _ = wrap(rx + 40, ly + 470, "Bounded output, line-addressed edits, and a "
                 "guardrail that rejects a broken edit before it lands.", 29, INK, width=40)
    body.append(t2)

    body.append(txt(W / 2, 1330, "Build a better workplace for the agent, not a better prompt.",
                    40, GOLD, anchor="middle", weight="600"))
    return svg("".join(body))


def fig_pivot():
    body = [heading("The shift that this whole talk rests on")]
    y = 460
    body.append(rr(200, y, 940, 300, 16, fill=SURFACE, stroke=FAINT, sw=2))
    body.append(txt(240, y + 80, "2020–2023", 28, DIM, family=MONO, weight="700"))
    t, _ = wrap(240, y + 150, "Make the prompt better.", 46, DIM, width=24)
    body.append(t)
    t, _ = wrap(240, y + 230, "Prompt engineering, few-shot examples, magic phrasing.",
                27, FAINT, width=42)
    body.append(t)

    body.append(rr(1420, y, 940, 300, 16, fill=SURFACE_HI, stroke=BLUE, sw=3))
    body.append(txt(1460, y + 80, "2024–2026", 28, BLUE, family=MONO, weight="700"))
    t, _ = wrap(1460, y + 150, "Make the environment better.", 46, INK, width=24)
    body.append(t)
    t, _ = wrap(1460, y + 230, "Interfaces, tools, memory, rules, orchestration, review.",
                27, PALE, width=42)
    body.append(t)
    body.append(arrow(1180, y + 150, 1390, y + 150, BLUE, 5))

    body.append(txt(W / 2, 1000, "The model became a component.", 56, INK,
                    anchor="middle", weight="600"))
    t, _ = wrap(W / 2, 1080, "Everything you are about to see is scaffolding "
                "around a component you do not control.", 34, DIM, width=62, anchor="middle")
    body.append(t)
    return svg("".join(body))


def fig_routing():
    body = [heading("The most portable thing in this talk",
                    "Where does this piece of knowledge belong?")]
    rows = [
        ("A permanent rule for this repo", "AGENTS.md / CLAUDE.md", SAGE,
         "read every session, costs context every session"),
        ("A workflow you repeat", "a skill", BLUE,
         "loaded only when it is relevant"),  # Skill layer = Action family
        ("Access to an external tool or dataset", "MCP", BLUE,
         "capability, not instruction"),  # Tool layer = Action family too
        ("One-off steering, just for now", "a prompt or slash command", PALE,
         "do not enshrine it"),
    ]
    y = 380
    for i, (cond, dest, col, why) in enumerate(rows):
        yy = y + i * 200
        body.append(rr(160, yy, 1080, 150, 14, fill=SURFACE, stroke=FAINT, sw=1.8))
        t, _ = wrap(200, yy + 62, cond, 34, INK, width=34)
        body.append(t)
        body.append(arrow(1270, yy + 75, 1400, yy + 75, col, 4,
                          mid={SAGE: "s", BLUE: "t", GOLD: "g", PALE: "d"}.get(col, "d")))
        body.append(rr(1430, yy, 700, 150, 14, fill=SURFACE_HI, stroke=col, sw=2.5))
        body.append(txt(1470, yy + 66, dest, 36, INK, weight="600", family=MONO))
        body.append(txt(1470, yy + 112, why, 24, DIM))
    body.append(txt(160, 1330,
                    "Getting this wrong is the single most common way these setups rot.",
                    32, GOLD, weight="600"))
    return svg("".join(body))


def fig_two_levels():
    body = [heading("Where you launch decides what you get",
                    "Two levels, and they are not interchangeable")]
    # second brain
    body.append(rr(180, 360, 960, 620, 18, fill=SURFACE, stroke=GOLD, sw=2.5))
    body.append(txt(220, 430, "SECOND BRAIN", 28, GOLD, weight="700", ls="4"))
    t, _ = wrap(220, 490, "Plan across projects.", 42, INK, width=26)
    body.append(t)
    b, _ = code_box(220, 540, 880,
                    ["cd planning-project", "claude   # or codex", "", "> what matters this week?",
                     "> which project owns this?", "> is this paper-shaped yet?"], 25, accent=GOLD)
    body.append(b)
    t, _ = wrap(220, 920, "Notes, queues, decisions, deadlines. Almost no code.",
                27, DIM, width=44)
    body.append(t)

    # repo
    body.append(rr(1420, 360, 960, 620, 18, fill=SURFACE, stroke=BLUE, sw=2.5))
    body.append(txt(1460, 430, "REPO ROOT", 28, BLUE, weight="700", ls="4"))
    t, _ = wrap(1460, 490, "Implement one thing.", 42, INK, width=26)
    body.append(t)
    b, _ = code_box(1460, 540, 880,
                    ["cd my-project", "claude   # or codex", "", "> add the export option",
                     "> run the narrow test", "> show me the diff"], 25, accent=BLUE)
    body.append(b)
    t, _ = wrap(1460, 920, "Code, tests, specs, validation. Repo rules apply.",
                27, DIM, width=44)
    body.append(t)

    body.append(arrow(1150, 660, 1410, 660, PALE, 4, dash="12 10", mid="d"))
    body.append(txt(1280, 620, "dispatch", 24, PALE, anchor="middle", family=MONO))
    body.append(arrow(1410, 760, 1150, 760, PALE, 4, dash="12 10", mid="d"))
    body.append(txt(1280, 810, "report back", 24, PALE, anchor="middle", family=MONO))

    body.append(txt(W / 2, 1150, "Plan across projects in the second brain. "
                    "Implement inside the target repo.", 40, INK, anchor="middle",
                    weight="600", family=MONO))
    body.append(txt(W / 2, 1230, "Do not use the planning level to edit ten repos at once.",
                    30, DIM, anchor="middle"))
    return svg("".join(body))


def fig_custom_layers():
    body = [heading("Four places to put customization",
                    "In increasing order of commitment")]
    rows = [
        ("1", "Slash commands", "Steer the current session", "/status  /plan  /diff  /compact", PALE),
        ("2", "Project memory", "Always-on repo instructions", "AGENTS.md   CLAUDE.md", SAGE),
        ("3", "Skills", "Reusable workflows, loaded on demand", ".claude/skills/<name>/SKILL.md", BLUE),
        ("4", "MCP", "External tools and data", "github · notion · filesystem · browser", GOLD),
    ]
    y = 340
    for i, (n, name, purpose, ex, col) in enumerate(rows):
        yy = y + i * 230
        body.append(rr(180, yy, 2200, 180, 16, fill=SURFACE, stroke=col, sw=2))
        body.append(f'<rect x="{180}" y="{yy+10}" width="7" height="{160}" fill="{col}"/>')
        body.append(f'<circle cx="{268}" cy="{yy+90}" r="40" fill="none" stroke="{col}" stroke-width="2.5"/>')
        body.append(txt(268, yy + 104, n, 40, col, anchor="middle", weight="700", family=MONO))
        body.append(txt(350, yy + 74, name, 40, INK, weight="600"))
        body.append(txt(350, yy + 128, purpose, 28, DIM))
        body.append(txt(1420, yy + 106, ex, 30, col, family=MONO))
    body.append(txt(180, 1340, "Start at 1. Only move down when you have repeated "
                    "yourself three times.", 30, GOLD, weight="600"))
    return svg("".join(body))


def fig_permission_dial():
    body = [heading("Permission modes are a safety dial",
                    "Six of them, and the one you want for science is not the default")]
    modes = [
        ("plan", "reads only; proposes, never edits", "exploring before you change anything", GOLD),
        ("default", "reads only  (shown as Manual)", "getting started, sensitive work", SAGE),
        ("acceptEdits", "edits + mkdir/mv/cp/rm/sed", "iterating on code you review after", BLUE),
        ("auto", "everything, with a classifier check", "long tasks, fewer interruptions", PALE),
        ("dontAsk", "only pre-approved tools", "locked-down CI and scripts", DIM),
        ("bypassPermissions", "everything, no checks", "throwaway containers only", RUST),
    ]
    y = 300
    for i, (m, runs, best, col) in enumerate(modes):
        yy = y + i * 132
        body.append(rr(150, yy, 2260, 112, 12, fill=SURFACE, stroke=col, sw=2))
        body.append(f'<rect x="150" y="{yy+9}" width="6" height="94" fill="{col}"/>')
        body.append(txt(186, yy + 68, m, 36, col, weight="600", family=MONO))
        body.append(txt(830, yy + 68, runs, 30, INK))
        body.append(txt(1660, yy + 68, best, 28, DIM))
    body.append(txt(830, y - 24, "RUNS WITHOUT ASKING", 21, DIM, weight="700", ls="3"))
    body.append(txt(1660, y - 24, "BEST FOR", 21, DIM, weight="700", ls="3"))

    b, _ = code_box(150, 1105, 1180,
                    ["Shift+Tab cycles:", "  default -> acceptEdits -> plan",
                     "  bypassPermissions and auto slot in after plan",
                     "  dontAsk never appears: --permission-mode dontAsk"],
                    25, "HOW YOU SWITCH", BLUE)
    body.append(b)
    b2, _ = code_box(1400, 1105, 1010,
                     ["never auto-approved in any normal mode:",
                      "  .git  .claude  .vscode  .mcp.json",
                      "  .bashrc  .zshrc  .gitconfig  .npmrc",
                      "your shell and repo state are safe by default"],
                     25, "PROTECTED PATHS", GOLD)
    body.append(b2)
    return svg("".join(body))


def fig_skeletons():
    body = [heading("A minimal setup worth copying",
                    "Two skeletons; resist adding to them")]
    b, _ = code_box(180, 330, 1050,
                    ["planning-project/", "  AGENTS.md", "  ROADMAP.md", "  QUEUE/",
                     "    inbox.md", "    now.md", "    next.md", "  DECISIONS/",
                     "  FEATURES/", "  PAPERS/"], 30, "PLANNING LEVEL", GOLD)
    body.append(b)
    b2, _ = code_box(1330, 330, 1050,
                     ["repo/", "  AGENTS.md", "  docs/specs/", "    <feature>/",
                      "      feature.md", "      plan.md", "      tasks.md",
                      "  .claude/skills/", "  tests/", "  src/"], 30,
                     "IMPLEMENTATION LEVEL", BLUE)
    body.append(b2)
    t, _ = wrap(180, 1130, "Planning artifacts answer what and why. Repo artifacts "
                "answer how and whether it worked. Keep the two from leaking into "
                "each other and both stay small.", 32, DIM, width=76)
    body.append(t)
    return svg("".join(body))


def fig_agents_md():
    body = [heading("The AGENTS.md rules that matter for science",
                    "Four lines that prevent most of the damage")]
    b, _ = code_box(180, 320, 1400,
                    ["## Rules", "",
                     "- Prefer small, focused changes.",
                     "- Inspect before editing.",
                     "- Do not add dependencies without approval.",
                     "- Do not modify raw data, secrets, or",
                     "  generated results unless asked.",
                     "- Preserve reproducibility.",
                     "- Keep scientific assumptions explicit.",
                     "- Run the smallest relevant test first.",
                     "- If tests cannot run, explain why."], 30, "AGENTS.md", SAGE)
    body.append(b)
    notes = [
        ("Do not modify raw data", "the one that saves your dataset", RUST),
        ("Preserve reproducibility", "the one that saves your paper", GOLD),
        ("Keep assumptions explicit", "the one that saves your conclusions", BLUE),
        ("Smallest relevant test first", "the one that saves your afternoon", SAGE),
    ]
    ny = 400
    for i, (k, v, c) in enumerate(notes):
        yy = ny + i * 190
        body.append(rr(1680, yy, 700, 150, 12, fill=SURFACE, stroke=c, sw=2))
        t, _ = wrap(1710, yy + 54, k, 30, INK, width=28, family=MONO)
        body.append(t)
        t, _ = wrap(1710, yy + 110, v, 26, c, width=34)
        body.append(t)
    return svg("".join(body))


def fig_hub_fanout():
    # Scrubbed: the delivered figure named the speaker's own project repositories.
    # Replace the placeholders below with your own.
    body = [heading("[your control-layer project]", "[N] markdown files. Zero lines of code.")]
    cx, cy = 640, 760
    body.append(rr(cx - 330, cy - 190, 660, 380, 18, fill=SURFACE_HI, stroke=GOLD, sw=3))
    body.append(txt(cx, cy - 120, "THE HUB", 30, GOLD, anchor="middle", weight="700", ls="4"))
    for i, ln in enumerate(["What matters now?", "Why does it matter?",
                            "Where should it live?", "What is done enough?"]):
        body.append(txt(cx, cy - 50 + i * 56, ln, 32, INK, anchor="middle"))
    repos = ["[repo %d]" % (k + 1) for k in range(7)]
    rx = 1760
    for i, r in enumerate(repos):
        yy = 330 + i * 138
        body.append(rr(rx, yy, 620, 100, 12, fill=SURFACE, stroke=BLUE, sw=1.8))
        body.append(txt(rx + 30, yy + 62, r, 32, INK, family=MONO))
        body.append(arrow(cx + 340, cy, rx - 20, yy + 50, FAINT, 2, mid="d"))
    body.append(txt(cx - 330, cy + 300, "specified → in progress → blocked → validated",
                    28, PALE, family=MONO))
    body.append(txt(cx - 330, cy + 356, "and one field that matters most:", 26, DIM))
    body.append(txt(cx - 330, cy + 410, "dispatch readiness: can an agent take", 28, GOLD, family=MONO))
    body.append(txt(cx - 330, cy + 452, "the next step right now?", 28, GOLD, family=MONO))
    return svg("".join(body))


def fig_additive_arch():
    # Scrubbed: the delivered figure described the speaker's own pipeline and tool.
    body = [heading("Why [the new tool] did not break [the pipeline]",
                    "Additive by construction — it reads, it never writes")]
    # maintained pipeline
    body.append(rr(180, 340, 900, 720, 18, fill=SURFACE, stroke=SAGE, sw=2.5))
    body.append(txt(220, 410, "MAINTAINED PIPELINE", 26, SAGE, weight="700", ls="3"))
    for i, ln in enumerate(["[source directory]  — [what it does]",
                            "[manifests]  — [what they record]",
                            "[primary data file]  — [format]",
                            "[large output file]  — [size]"]):
        body.append(txt(220, 490 + i * 70, ln, 29, INK, family=MONO))
    body.append(txt(220, 800, "untouched by [the new tool]", 27, SAGE))
    body.append(rr(220, 840, 820, 170, 12, fill="none", stroke=SAGE, sw=1.5, dash="8 8"))
    t, _ = wrap(250, 890, "No maintained script was modified. [The new tool] imports "
                "[what] and reads [what].", 26, DIM, width=44)
    body.append(t)

    body.append(arrow(1100, 700, 1290, 700, BLUE, 4))
    body.append(txt(1195, 660, "reads", 24, BLUE, anchor="middle", family=MONO))

    body.append(rr(1310, 340, 1070, 720, 18, fill=SURFACE_HI, stroke=BLUE, sw=2.5))
    body.append(txt(1350, 410, "THE NEW TOOL (ADDITIVE)", 26, BLUE, weight="700", ls="3"))
    for i, ln in enumerate(["[backend]  — [N lines]", "[frontend]  — [N lines]",
                            "[2D rendering]  — [what it does]",
                            "[3D rendering]  — [what it does]"]):
        body.append(txt(1350, 490 + i * 70, ln, 29, INK, family=MONO))
    b, _ = code_box(1350, 800, 990,
                    ["# the trick that makes it fast",
                     "[technique 1]",
                     "[technique 2]",
                     "[a thing it deliberately never opens]"], 25, None, BLUE)
    body.append(b)
    return svg("".join(body))


def fig_pipeline_strip():
    # Scrubbed: the delivered figure showed one of the speaker's own tools and its real status bar.
    body = [heading("[project 3's name]", "[what goes in] becomes [what comes out]")]
    stages = [("[stage 1]", "[gloss]"), ("[stage 2]", "[gloss]"),
              ("[stage 3]", "[gloss]"), ("[output]", "[the guarantee it carries]")]
    y = 520
    x0 = 200
    bw, gapx = 440, 130
    for i, (nm, sub) in enumerate(stages):
        x = x0 + i * (bw + gapx)
        last = i == len(stages) - 1
        body.append(rr(x, y, bw, 230, 16, fill=SURFACE_HI if last else SURFACE,
                       stroke=BLUE if last else PALE, sw=3 if last else 2))
        body.append(txt(x + bw / 2, y + 100, nm, 40, INK, anchor="middle", weight="600"))
        body.append(txt(x + bw / 2, y + 158, sub, 27, DIM, anchor="middle", family=MONO))
        if i < len(stages) - 1:
            body.append(arrow(x + bw + 24, y + 115, x + bw + gapx - 24, y + 115, BLUE, 4))
    body.append(txt(W / 2, 900, "every export is checked: [the properties you actually check]",
                    32, SAGE, anchor="middle", family=MONO))
    b, _ = code_box(200, 970, 2160,
                    ["# [what the tool reported, live, on real input]",
                     "[input file and its dimensions]   ->   [output dimensions]",
                     "[output counts]   [the verified properties and their values]"],
                    28, "VERIFIED ON THIS MACHINE", GOLD)
    body.append(b)
    return svg("".join(body))


def fig_spec_flow():
    body = [heading("The workflow underneath all four projects",
                    "Boring, written down, and the reason any of it is reproducible")]
    steps = [("feature.md", "what and why", SAGE), ("plan.md", "how, and what could break", SAGE),
             ("tasks.md", "ordered, checkable", BLUE), ("implement", "in the owning repo", BLUE),
             ("validate", "metrics, tests, output", GOLD), ("sync", "back to the hub", GOLD)]
    y = 480
    x0, bw, gapx = 160, 340, 44
    for i, (nm, sub, col) in enumerate(steps):
        x = x0 + i * (bw + gapx)
        body.append(rr(x, y, bw, 240, 14, fill=SURFACE, stroke=col, sw=2.2))
        body.append(f'<rect x="{x}" y="{y+8}" width="6" height="224" fill="{col}"/>')
        body.append(txt(x + 26, y + 80, nm, 32, INK, weight="600", family=MONO))
        t, _ = wrap(x + 26, y + 132, sub, 25, DIM, width=20)
        body.append(t)
        if i < len(steps) - 1:
            body.append(arrow(x + bw + 6, y + 120, x + bw + gapx - 6, y + 120, FAINT, 3, mid="d"))
    body.append(txt(160, 900, "Only sync at a meaningful checkpoint:", 32, INK))
    for i, ln in enumerate(["status changed", "a blocker appeared or cleared",
                            "a branch or PR exists", "the outcome changed"]):
        body.append(f'<circle cx="{200}" cy="{960 + i*62 - 10}" r="6" fill="{GOLD}"/>')
        body.append(txt(232, 960 + i * 62, ln, 30, DIM))
    t, _ = wrap(1300, 960, "If none of those changed, the hub does not need an update. "
                "That one rule is what stops a planning repo from filling up with "
                "implementation chatter.", 30, PALE, width=48)
    body.append(t)
    return svg("".join(body))


def fig_didnt_do():
    # Scrubbed: the delivered cards were four real failures from the speaker's own projects.
    body = [heading("What it did not do",
                    "Four things from these same [N] repos, and none of them are the model's fault")]
    items = [
        ("[Failure 1 - a result that was wrong for a long time without anyone noticing.]",
         "[What was wrong, with the real before-and-after figures - re-derive them.]",
         "[The lesson: what the fix was, and why it was not a better model.]",
         RUST),
        ("[Failure 2 - the output looked more real than it was.]",
         "[What accumulated, and what it looked like to a reader.]",
         "[The lesson: what you did about it.]", RUST),
        ("[Failure 3 - the planning layer over-grew too.]",
         "[What a cleanup pass removed, with the real count.]",
         "A control plane is not exempt from the discipline it imposes.", RUST_FILL),
        ("[Failure 4 - it could not verify something about itself.]",
         "[What the environment could not confirm.]",
         "Verification needs a real environment, not a claim in a log.", RUST_FILL),
    ]
    y = 290
    for i, (claim, detail, lesson, col) in enumerate(items):
        yy = y + i * 268
        body.append(rr(150, yy, 2260, 240, 14, fill=SURFACE, stroke=col, sw=2))
        body.append(f'<rect x="150" y="{yy+10}" width="7" height="220" fill="{col}"/>')
        t, _ = wrap(196, yy + 58, claim, 36, INK, width=62, weight="600")
        body.append(t)
        t2, n2 = wrap(196, yy + 112, detail, 26, DIM, width=104)
        body.append(t2)
        t3, _ = wrap(196, yy + 112 + n2 * 37 + 16, lesson, 27, col, width=112)
        body.append(t3)
    return svg("".join(body))


def fig_arbiter():
    body = [heading("Verification is the new bottleneck",
                    "The thing that judges the work must not be able to do the work")]
    cx, cy = 700, 780
    for i, (nm, ang) in enumerate([("optimizer", -1), ("optimizer", 0), ("optimizer", 1)]):
        yy = cy - 200 + i * 200
        body.append(rr(240, yy, 520, 150, 14, fill=SURFACE, stroke=BLUE, sw=2))
        body.append(txt(270, yy + 62, ["stage A", "stage B", "stage C"][i], 34, INK, weight="600"))
        body.append(txt(270, yy + 110, "can edit its own code", 25, DIM))
        body.append(arrow(790, yy + 75, 1180, cy + 60, BLUE, 2.5))
    body.append(rr(1220, cy - 40, 620, 230, 16, fill=SURFACE_HI, stroke=GOLD, sw=3))
    body.append(txt(1250, cy + 30, "the arbiter", 40, GOLD, weight="700"))
    body.append(txt(1250, cy + 90, "runs the whole pipeline", 28, INK))
    body.append(txt(1250, cy + 136, "NO edit access, on purpose", 28, RUST, family=MONO))
    body.append(arrow(1870, cy + 75, 2280, cy + 75, GOLD, 4, mid="g"))
    t, _ = wrap(1900, cy - 60, "accept or revert", 32, INK, width=18)
    body.append(t)
    t, _ = wrap(240, 1190, "A change that improves one stage's own metric only counts "
                "if the end-to-end number holds. Reverting is a valid outcome. If the "
                "arbiter wants to 'just fix' something, that is a request, not an edit.",
                32, DIM, width=76)
    body.append(t)
    return svg("".join(body))


def fig_context_budget():
    body = [heading("Cost and context are engineering problems",
                    "Both are yours to manage; neither is the model's fault")]
    # bar: what fills a context window
    segs = [("repo files you actually need", 26, BLUE),
            ("files read 'just in case'", 22, FAINT),
            ("tool output nobody re-reads", 30, RUST),
            ("the conversation", 14, SAGE),
            ("your instructions", 8, GOLD_FILL)]
    x0, y, total_w, bh = 200, 420, 2160, 130
    x = x0
    for label, pct, col in segs:
        w_ = total_w * pct / 100
        body.append(rr(x, y, w_ - 6, bh, 8, fill=col, op=0.85 if col != FAINT else 0.5))
        if pct >= 14:
            body.append(txt(x + w_ / 2, y + bh / 2 + 10, f"{pct}%", 32, INK,
                            anchor="middle", weight="700", family=MONO))
        x += w_
    x = x0
    for i, (label, pct, col) in enumerate(segs):
        w_ = total_w * pct / 100
        ty = y + bh + 56 + (i % 3) * 74
        t, _ = wrap(x, ty, label, 26, INK if col != FAINT else DIM, width=24)
        body.append(t)
        body.append(line(x, y + bh + 8, x, ty - 30, col if col != FAINT else DIM, 1.5, op=0.5))
        x += w_
    body.append(txt(200, y - 72, "A CONTEXT WINDOW, HONESTLY ACCOUNTED", 26, DIM,
                    weight="700", ls="4"))
    b, _ = code_box(200, 800, 1050,
                    ["# before you compact, always",
                     "summarize the goal, files changed,",
                     "commands run, test results,",
                     "open problems, exact next step"], 27, "COMPACTION HYGIENE", GOLD)
    body.append(b)
    b2, _ = code_box(1310, 800, 1050,
                     ["# spend the cheap model where",
                      "# the task is genuinely cheap",
                      "local model  -> renames, greps",
                      "frontier     -> design, debugging"], 27, "ROUTE BY DIFFICULTY", BLUE)
    body.append(b2)
    body.append(txt(200, 1330, "Context rot is real at any window size. A bigger "
                    "window is not a strategy.", 32, PALE, weight="600"))
    return svg("".join(body))


def fig_safeguards():
    body = [heading("The failure mode nobody warns you about",
                    "Provider safeguards can flag legitimate biology, and the block is sticky")]
    b, _ = code_box(180, 300, 2200,
                    ["API Error: Opus 5 (1M context)'s safeguards flagged this message.",
                     "Our intentionally broad safeguards allow us to deliver more",
                     "capabilities faster, but can sometimes flag legitimate coding,",
                     "cybersecurity, and biology tasks."], 27,
                    "WHAT IT LOOKS LIKE  (verbatim)", RUST)
    body.append(b)
    # matrix
    y = 660
    body.append(txt(180, y, "What we tried", 34, INK, weight="600"))
    rows = [("original project folder", "not safe", RUST),
            ("filenames scrubbed, contents intact", "probably not safe", GOLD),
            ("neutral folder, expected to be clean", "flagged anyway", RUST),
            ("scripts only, no domain content", "safe", SAGE)]
    for i, (what, res, col) in enumerate(rows):
        yy = y + 60 + i * 100
        body.append(rr(180, yy, 1300, 80, 10, fill=SURFACE, stroke=FAINT, sw=1.5))
        body.append(txt(210, yy + 52, what, 30, INK, family=MONO))
        body.append(rr(1510, yy, 380, 80, 10, fill=SURFACE, stroke=col, sw=2))
        body.append(txt(1700, yy + 52, res, 27, col, anchor="middle", weight="600"))
    t, _ = wrap(1960, y + 100, "Describing the work in purely mathematical terms "
                "bought a few prompts. The more detail, the more likely the flag.",
                27, DIM, width=30)
    body.append(t)
    b2, _ = code_box(180, 1120, 2200,
                     ["Keep the request IDs. File them with /feedback — false positives are traceable.",
                      "Keep a fallback model. Once triggered, the session is done regardless of content.",
                      "Do not assume the fault is your prompt. It cost us a day before we worked that out."],
                     28, "WHAT TO ACTUALLY DO", GOLD)
    body.append(b2)
    return svg("".join(body))


def fig_close():
    body = []
    body.append(txt(W / 2, 480, "The model is a component.", 92, INK,
                    anchor="middle", weight="700"))
    body.append(txt(W / 2, 610, "The layers are the system.", 92, BLUE,
                    anchor="middle", weight="700"))
    body.append(line(W / 2 - 400, 700, W / 2 + 400, 700, FAINT, 2))
    for i, ln in enumerate([
        "Write the rules down where the agent reads them.",
        "Build the interface before you blame the prompt.",
        "Let something with no edit access grade the work.",
        "Keep a planning level that contains no code.",
    ]):
        body.append(txt(W / 2, 800 + i * 74, ln, 38, PALE, anchor="middle"))
    body.append(txt(W / 2, 1180, "Everything on these slides is a markdown file. "
                    "That is the whole trick.", 34, GOLD, anchor="middle", weight="600"))
    return svg("".join(body))


# ---------------------------------------------------------------- build
def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    out.mkdir(parents=True, exist_ok=True)
    figs = {}

    # intro
    figs["blackbox_vs_stack"] = fig_blackbox()
    figs["roadmap"] = fig_roadmap()
    for i in range(5):
        figs[f"roadmap_{i+1}"] = fig_roadmap(active=i)

    # history
    for i in range(5):
        figs[f"timeline_era{i+1}"] = timeline_fig(i)
    figs["aci_interface"] = fig_aci()
    figs["pivot_environments"] = fig_pivot()

    # taxonomy
    figs["stack_full"] = stack_fig(
        "Nine layers", "The model is one of them", show_families=True,
        notes="knowledge · governance · interface · runtime · token · tool · skill · orchestration · research")
    fam_detail = {
        "substrate": ("Substrate", "What runs the reasoning, and what stays in front of it",
                      [("head", "On this laptop, right now"),
                       ("code", ("~/.claude/settings.json", ['{ "model": "opus[1m]",',
                                                             '  "effortLevel": "high" }'])),
                       ("code", ("~/.codex/config.toml", ['model = "gpt-5.6-sol"',
                                                          'model_reasoning_effort = "medium"'])),
                       ("text", "Two different vendors, two config files, same job. "
                                "Plus a local model for work that does not need a frontier one.")]),
        "context": ("Context", "What it knows, and what it is allowed to do",
                    [("head", "On this laptop, right now"),
                     ("code", ("AGENTS.md, in every repo", ["## In Scope", "## Out Of Scope",
                                                            "## Definition Of Done",
                                                            "## Hub Sync Rule"])),
                     ("text", "Out Of Scope is the section that does the work. An agent "
                              "that knows what not to touch is worth more than one that "
                              "is merely capable."),
                     ("code", ("per-project memory", ["~/.claude/projects/<repo>/memory/"]))]),
        "action": ("Action", "What it can reach, and the procedures it can invoke",
                   [("head", "On this laptop, right now"),
                    ("code", ("a real spec folder", ["docs/specs/mosaic-intake/",
                                                     "  feature.md", "  plan.md",
                                                     "  tasks.md", "  validation.md"])),
                    ("text", "Tools are capability. Skills are how to use them well. "
                             "Confusing the two is why people install twenty MCP servers "
                             "and get worse results."),
                    ("code", ("MCP", ["tools the agent may call, declared once"]))]),
        "coordination": ("Coordination", "How you meet it, and how work gets routed",
                         [("head", "On this laptop, right now"),
                          ("code", ("~/.claude/settings.json — hooks", ['"SessionStart"',
                                                                        '"PermissionRequest"',
                                                                        '"Stop"'])),
                          ("text", "The same workspace reached from a terminal, an editor, "
                                   "a browser and a phone. Hooks fire on session events so "
                                   "state survives between them."),
                          ("code", ("the hub rule", ["hub = control plane",
                                                     "repo = execution plane"]))]),
    }
    for fam, (t, s, rc) in fam_detail.items():
        figs[f"stack_{fam}"] = stack_fig(t, s, lit_families=(fam,), right_col=rc)
    figs["stack_research"] = stack_fig(
        "Research", "The layer this room actually cares about",
        lit_families=("research",),
        right_col=[("head", "What people are building here"),
                   ("text", "Multi-agent co-scientists that propose and critique hypotheses. "
                            "Literature agents that answer with citations you can check. "
                            "Overnight loops that run an experiment, keep the win, discard "
                            "the rest, and leave you a log."),
                   ("text", "None of it works without the eight layers underneath. That is "
                            "the whole argument of this talk, and it is why the research "
                            "layer sits on top rather than off to the side.")])
    figs["stack_control"] = stack_fig(
        "Where the leverage actually is", "One layer is rented. Eight are yours.",
        vendor_split=True)
    figs["stack_families"] = stack_fig(
        "Four families, nine layers", "Substrate · Context · Action · Coordination",
        show_families=True)
    figs["routing_rule"] = fig_routing()

    # recommendations
    figs["two_levels"] = fig_two_levels()
    figs["custom_layers"] = fig_custom_layers()
    figs["permission_dial"] = fig_permission_dial()
    figs["skeletons"] = fig_skeletons()
    figs["agents_md_annotated"] = fig_agents_md()

    # success
    figs["hub_fanout"] = fig_hub_fanout()
    figs["additive_arch"] = fig_additive_arch()
    figs["pipeline_strip"] = fig_pipeline_strip()
    figs["spec_flow"] = fig_spec_flow()
    figs["didnt_do"] = fig_didnt_do()

    # limits + close
    figs["arbiter_loop"] = fig_arbiter()
    figs["context_budget"] = fig_context_budget()
    figs["safeguards"] = fig_safeguards()
    figs["close_thesis"] = fig_close()

    for name, s in figs.items():
        (out / f"{name}.svg").write_text(s)
    print(f"wrote {len(figs)} svg files to {out}")
    for n in sorted(figs):
        print(" ", n)


if __name__ == "__main__":
    main()
