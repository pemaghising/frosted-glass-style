---
name: lfglass
description: Generates images in the frosted glass style, green by default or in any brand colour. Two kinds - icons (one solid brand-colour object behind one small frosted glass pane) and illustrations (large calm 3D renders of clear, milky and one coloured glass on a very pale background, for heroes, covers and slides). Use when the user says lfglass or asks for a frosted glass icon, glass icon, 3D glass illustration, glass hero image, or this look in their colour.
---

# Frosted glass style

Make the picture with Gemini's own image generation (Nano Banana). Do not answer with only a prompt, SVG or code unless the user asks for that.

## Steps

1. **Colour:** the default is `emerald green #038e43`. Use it without asking. Use another colour only when the user asks for one.
2. **Kind:** icon for cards, lists and features. Illustration for a hero, cover, section page or slide.
3. **Idea:** the user named an object: use it. They gave only a title or topic: offer two or three ideas in one line each and let them choose.
4. **Reference:** use the bundled image as the style reference: `icons-sheet.png` for icons, `ref-lens.jpg` for illustrations. If you cannot use the bundled image, generate from the prompt alone and tell the user that attaching it to the chat gives a closer match.
5. **Generate** one picture from the prompt below. Fill in every `{...}`. Write the colour as name and hex, for example `royal blue #2563eb`.
6. **Check** it against the list at the end. If something is wrong, edit that picture and name the single change.

The bundled references are green. For the default green, leave out the sentence "Replace all of its green with {COLOUR}." from the prompt. For any other colour keep it: no green may remain.

## Icon prompt

`{OBJECT}` says what, `{SIGN}` says what about it: person + tick = talent, coin + down arrow = lower cost, cloud + gear = operations, shield + tick = security. Square, 1:1.

```
Use the reference only for its style: flat front view, soft gradient, frosted pane, proportions. Replace all of its green with {COLOUR}. Do not copy the sheet: draw one single new icon.
One icon, centred, with a wide empty margin on a plain pure white background.
Behind: {OBJECT} as one simple solid filled silhouette in {COLOUR}, slightly lighter at the top left and darker at the bottom right, at most two small white details.
In front, at the lower left, covering about a third of the object: one small rounded-square pane of milky white frosted glass with a thin bright edge and a soft shadow. The object is softly blurred where the pane covers it.
On the pane: {SIGN}, one simple sign in solid {COLOUR} with thick rounded lines, well clear of the pane edge.
Crisp clean vector look. No perspective, no tile or circle behind the icon, no other colours, no text, no logo.
```

For a set, make one icon at a time with the same prompt. Use the first approved icon as an extra reference so size, weight and pane position match.

## Illustration prompt

`{OBJECT}` is one or two sentences: the shapes, how they stand, which one part is coloured. Wide, 16:9.

```
Use the reference only for its material, light, background and calm minimal feeling; do not copy its objects. Replace all of its green with {COLOUR}.
A new picture: {OBJECT}
Thick clear polished optical glass with crisp thin edges and true refraction, smooth milky white frosted glass that softly blurs what is behind it, solid {COLOUR} glass as the one accent. Soft white studio highlights, seamless very pale {COLOUR}-tinted white background, bright daylight, soft contact shadows. Few large simple shapes, precise, premium, physically believable. All surfaces are plain: nothing engraved, nothing printed.
The whole object stays in the right 42 percent of the frame, with clear space above, below and to its right; the left side is completely empty.
No dark areas, no other colours, no glow, no text, no numbers, no logo, no people.
```

- Headline elsewhere: change the placement sentence.
- Single object for a card: square, "floats alone, centred, wide empty margin on all sides".

Ideas that worked:

| Title | Object |
|---|---|
| Company | tower of clear floors on a coloured base |
| Services | rounded glass plates stepping up, front one coloured |
| Case studies | coloured shapes blurred behind a frosted panel, one sharp through a lens |
| Technology | glass cube coming apart into panes |
| Security | three shield plates, each with a clear pointed bottom tip, from clear at the back to coloured in front |
| AI | four-pointed star inside a clear sphere |

Avoid: engraved lines, circuit patterns, puzzle pieces, glow, rings, many tiny particles, dark scenes.

## Transparent PNG

When the user asks for a transparent picture or no background: first make the picture with the normal prompt, but centred, with wide empty space on all sides. Never ask the image generator for a transparent or checkerboard background: it paints a fake one.

Then run the bundled `cutout.py` on that picture (`python cutout.py picture.png --out picture-transparent.png`) and give the user the PNG. It keeps the glass see-through and the shadow soft. If you cannot run it here, say so plainly, give the normal picture, and link to https://github.com/pemaghising/frosted-glass-style where the script can be run on a computer.

It suits white, pale and light coloured backgrounds, not dark ones.

## Fix a picture

"Change only one thing: {CHANGE}. Everything else stays exactly the same: camera, positions, light, background."

## Check

- One brand colour; everything else clear, milky or white
- The object explains the idea by itself
- Nothing engraved, no text, no logo
- Icon: one object, one pane, one sign, white background
- Illustration: soft light, no glow, no dark areas, room for the headline
