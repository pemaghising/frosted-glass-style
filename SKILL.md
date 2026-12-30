---
name: lfglass
description: Frosted glass icons and clear-glass 3D illustrations, green by default or in any brand colour. Icons - 36 ready ones, one solid brand-colour object behind one frosted pane, as PNG or SVG. Illustrations - large calm renders of clear, milky frosted and one solid coloured glass on a very pale background, for heroes, section pages and slides. Use when the user says "lfglass" or asks for "our glass icons", "frosted glass icons", "3D glass illustration", or wants that look in another project or colour.
---

# Frosted glass style

One brand colour, everything else clear or milky. The default colour is green `#038e43`: use it without asking. Use another colour only when the user asks for one, then add `--color "<hex>"`. `S` below is this skill's folder. Mac and Windows, needs `uv`.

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
uv run --script S/scripts/icons.py --out assets/icons --svg --sheet security ai speed
```

- Another colour: `--color "#2563eb"`. `--list` shows all names; no names makes all 36. `--size 512` is the PNG size. SVGs can sit inline together on one page.
- Look at `sheet.png` before using them, then delete it from the project.
- The script derives every tone from the brand hex. Signs on the glass get darker by themselves when the brand colour is too light (yellow, lime).
- Best on white or a very pale tint. On dark backgrounds put them on a light card.
- One size per group. No tile, circle or border behind them: the glass pane is the container.

**New icon:** read `references/new-icon.md`.

## Illustrations

Read `references/illustrations.md` for the prompt recipe. Three ways, cheapest first:

1. An existing render fits: use it as it is for green. Another colour: recolour it, free and exact.
   `uv run --script S/scripts/recolor.py S/assets/ref-steps.jpg --color "#2563eb" --out hero.png`
2. New object: attach `assets/ref-lens.jpg` (recoloured first when the colour is not green) as the style reference, use the recipe.
3. One detail is wrong in a good render: edit that render and name the single change.

**Default result: one centred object as a transparent PNG** with its soft shadow, to place anywhere. Ask the image tool for the transparent background directly; Nano Banana 3 can do it.

- Check that the file is a PNG with an alpha channel. If the tool cannot do that, render on plain white with empty space on all sides and run:
  `uv run --script S/scripts/cutout.py render.png --out transparent.png`
- Always finish a transparent picture from the image tool with the shadow script. It removes the weak shadow and the smudges and adds one natural shadow on the ground; the object is not changed. Object meant to float: `--no-shadow`. Lighter or stronger: `--strength 0.7`.
  `uv run --script S/scripts/shadow.py picture.png --out final.png`
- The cutout script's glass is fully see-through and suits light backgrounds only. Gemini's own transparent PNG also works on dark pages.
- Make the wide 16:9 picture with a background and an empty side only when the user asks for a slide, hero, cover or 16:9.
- Icons from the script are already transparent.

## Check before showing

- One solid coloured idea per picture; everything else clear or milky
- The object explains the title by itself
- Plain surfaces: nothing engraved, no text, no logo
- Soft light, one soft shadow, no glow, no dark areas
- The whole object and its shadow are inside the frame; in a wide picture, room for the headline
- Show the picture to the user before placing it
