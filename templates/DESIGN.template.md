# DESIGN.md — <talk title>

```yaml
version: <1.0>
name: <design system name>
description: <one line>
canvas: <WxH, a projected canvas>
token_roots: [colors, type, space, radius, elevation, slide]
```

## 1. Colors

### Ground ramp
<Each ground value, its token name, and what it is for.>

### Pigment tiers
<Per hue: a text value, a stroke value (lines of 2px or more), a fill value (area fills only). Record each
value's measured contrast against the page.>

### Semantic assignment
<For each strong colour, its one job and what it never does.>

## 2. Typography

<Font stack with a fallback; the scale as named tokens; heading rules; the principles you hold.>

## 3. Layout

<Canvas, margins, spacing scale, what whitespace is for.>

## 4. Elevation

<Shadows, or the decision to use none.>

## 5. Shapes

<Radii and the repeated shapes, such as a left-ruled block.>

## 6. Slide archetypes

| Archetype | Count | Slides |
|---|---|---|
| `{slide.<name>}` | <n> | <ids> |

## 7. Recurring motifs

<Each motif's geometry, and the rules for lit, dimmed and neutral states.>

## 8. Diff against the previous version

| # | Spec said | Build did | Verdict |
|---|---|---|---|

## 9. Known gaps

<What this system does not cover: motion, dark variant, print values, categorical palettes, localisation.>
