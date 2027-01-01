<!-- diagram-design-profile
name: Coach Editorial
slug: coach-editorial
source-url: none
created: 2026-12-23
updated: 2026-12-23
notes: Light editorial Navy/Terracotta theme for coach-studio teaching diagrams with Vietnamese diacritic support.
-->
# Style Guide

**The single source of truth for colors, typography, and tokens.** Every diagram draws from this — not from hex values inlined in other reference files. If you want to change the visual skin of Diagram Design, change this file.

This is the `coach-editorial` profile: warm light paper (`#faf9f6`), deep navy ink (`#1b365d`), terracotta focal accent (`#b34a1c`), and slate secondary tones. Designed for clean, print-ready educational diagrams and slides with full Vietnamese diacritic support.

---

## Tokens

### Semantic roles

Every token is referred to by **semantic role**, not by its hex value. Type references (`type-*.md`) and SKILL.md say `accent`, not `#b34a1c`.

| Role | Purpose | Default (light) | Default (dark) |
|---|---|---|---|
| `paper` | Page background, default node fill | `#faf9f6` (warm paper) | `#161e2b` (deep slate) |
| `paper-2` | Diagram container bg, secondary fill | `#f1efea` | `#212b3d` |
| `ink` | Primary text, primary stroke | `#1b365d` (editorial navy) | `#f4f3ef` (warm white) |
| `ink-strong` | High-contrast text on warm accent fills | `#111111` | `#111111` |
| `muted` | Secondary text, default arrow stroke | `#3d4f68` | `#c7d0dd` |
| `soft` | Sublabels, boundary labels | `#52627a` | `#99a9bf` |
| `rule` | Hairline borders | `rgba(27,54,93,0.14)` | `rgba(244,243,239,0.14)` |
| `rule-solid` | Stronger borders, baselines | `#b6c2d2` | `rgba(182,194,210,0.28)` |
| `accent` | Focal / 1–2 max per diagram | `#b34a1c` (terracotta) | `#ee8b58` (soft terracotta) |
| `accent-tint` | Fill for accent-bordered boxes | `rgba(179,74,28,0.08)` | `rgba(238,139,88,0.12)` |
| `link` | HTTP/API calls, external arrows | `#1e4e8c` | `#7db0ef` |

> **Brand palette source:** Derived from `coach-studio/theme/editorial-clean.json` (`paper #FAF9F6`, `navy #1B365D`, `accent #B34A1C`). All text tokens are tuned to clear 4.5:1 WCAG contrast on both light and dark `paper`.

### Contrast contract

Every token must clear the threshold for each role it plays, against the background it actually sits on, in both skins.

| Use | Minimum vs. its actual background |
|---|---|
| Regular text, including any `soft`, `link`, or `accent` used as text | 4.5:1 |
| Large text (24px+, or 18.7px+ at weight 600+) | 3:1 |
| Essential non-text marks: lines, arrows, borders, focus outlines, data points | 3:1 against the adjacent color |
| Decorative rules and translucent tints (`rule`, `rule-solid`, `paper-2`, `accent-tint`, fills at opacity) | No minimum, but never the only carrier of meaning |

### Inversion rule (light → dark)

Any `rgba(27,54,93, X)` in light becomes `rgba(244,243,239, X)` in dark. Same opacities, RGB flipped. The accent brightens from `#b34a1c` to `#ee8b58` to preserve legibility on `#161e2b`.

### Series palette (multi-series chart types only)

A small set of desaturated, editorial-tone colors for chart types that genuinely need to distinguish multiple overlapping entities (currently: **radar**). The "1-focal" rule still holds — `accent` is reserved for the focal series; the palette below covers the rest.

| Token | Light | Dark | Notes |
|---|---|---|---|
| `series-1` | `#2d6a56` (forest sage) | `#7cc2a8` | Non-focal series |
| `series-2` | `#2c5b8a` (steel navy) | `#7fb2e3` | Non-focal series |
| `series-3` | `#8f651d` (ochre) | `#deb369` | Non-focal series |
| `series-4` | `#7e4f3f` (umber) | `#d19a86` | Non-focal series |
| `series-5` | `#5f5273` (muted plum) | `#b2a4c7` | Non-focal series |

Fills sit at `0.18` opacity light, `0.22` dark; strokes use the full color.

### Terminal skin (opt-in alternate)

| Token | Hex | Purpose |
|---|---|---|
| `terminal-page` | `#0a0a0a` | Page background behind the window |
| `terminal-paper` | `#141414` | Window body, node fill |
| `terminal-bar` | `#1b1b1b` | Titlebar strip |
| `terminal-border` | `#2b2b2b` | Window border, hairlines |
| `terminal-ink` | `#f5f5f5` | Primary text, primary stroke |
| `terminal-muted` | `#9a9a9a` | Secondary text, sublabels, ring stroke |
| `terminal-soft` | `#5c5c5c` | Tertiary — inactive dots, spokes |
| `terminal-accent` | `#ff5a36` | The one accent — focal station, prompt sign, active dot |
| `terminal-accent-tint` | `rgba(255,90,54,0.12)` | Fill for accent-bordered boxes |

---

## Typography

| Role | Family | Size | Weight | Usage |
|---|---|---|---|---|
| `title` | Noto Serif | 1.75rem | 400 | Page H1 (supports Vietnamese diacritics) |
| `node-name` | Geist (sans) | 12px | 600 | Human-readable labels |
| `sublabel` | Geist Mono | 9px | 400 | Port, protocol, URL, field type |
| `eyebrow` | Geist Mono | 7–8px | 500, tracked 0.18em, uppercase | Type tags, axis labels |
| `arrow-label` | Geist Mono | 8px | 400, tracked 0.06em | Arrow annotations |
| `callout` | Noto Serif *italic* | 14px | 400 | Editorial asides only |

### Font stack

```html
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif:ital@0;1&family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500;600&family=Noto+Sans+KR:wght@400;500;600&family=Noto+Serif+KR:wght@400&family=Noto+Sans+TC:wght@400;500;600&family=Noto+Serif+TC:wght@400&display=swap" rel="stylesheet">
```

### Font source

Font source: `web`
