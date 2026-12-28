---
name: frosted-glass-style
description: Frosted glass icons and clear-glass 3D illustrations in any brand colour. Icons - 36 ready ones, one solid brand-colour object behind one frosted pane, as PNG or SVG. Illustrations - large calm renders of clear, milky frosted and one solid coloured glass on a very pale background, for heroes, section pages and slides. Use when the user asks for "our glass icons", "frosted glass icons", "3D glass illustration", "the style from the pitch deck", or wants that look in another project or colour. For chunky inflated jelly icons with a thick shell use glass-jelly-icons instead.
---

# Frosted glass style

One brand colour, everything else clear or milky. Ask for the brand hex if the project does not show it. `S` below is this skill's folder. Mac and Windows, needs `uv`.

Look at `assets/icons-sheet.png` (icons) and `assets/ref-lens.jpg` (illustrations) before making anything new.

## Which one

| Need | Use |
|---|---|
| Cards, lists, features, table rows, 32-160 px | Icon |
| Hero, section page, cover, one per page | Illustration |
| Dense page, or a page that already has an illustration | Icons only, or nothing |

Do not put 3D glass on every page: it stops looking special.

## Icons

```bash
uv run --script S/scripts/icons.py --color "#2563eb" --out assets/icons --svg --sheet security ai speed
```

- `--list` shows all names; no names makes all 36. `--size 512` is the PNG size. SVGs can sit inline together on one page.
- Look at `sheet.png` before using them, then delete it from the project.
- The script derives every tone from the brand hex. Signs on the glass get darker by themselves when the brand colour is too light (yellow, lime).
- Best on white or a very pale tint. On dark backgrounds put them on a light card.
- One size per group. No tile, circle or border behind them: the glass pane is the container.

**New icon:** read `references/new-icon.md`.

## Illustrations

Read `references/illustrations.md` for the prompt recipe. Three ways, cheapest first:

1. An existing render fits: recolour it, free and exact.
   `uv run --script S/scripts/recolor.py S/assets/ref-steps.jpg --color "#2563eb" --out hero.png`
2. New object: recolour `assets/ref-lens.jpg` to the brand colour first, attach it as the style reference, use the recipe.
3. One detail is wrong in a good render: edit that render and name the single change.

## Check before showing

- One solid coloured idea per picture; everything else clear or milky
- The object explains the title by itself
- Plain surfaces: nothing engraved, no text, no logo
- Soft light, one soft shadow, no glow, no dark areas
- Room for the headline, nothing cramped
- Show the picture to the user before placing it
