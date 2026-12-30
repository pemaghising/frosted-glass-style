---
name: lfglass
description: Generates images in the frosted glass style, green by default or in any brand colour. Two kinds - icons (one solid brand-colour object behind one small frosted glass pane) and illustrations (large calm 3D renders of clear, milky and one coloured glass, as transparent PNG). Use when the user says lfglass or asks for a frosted glass icon, glass icon, 3D glass illustration, glass hero image, or this look in their colour.
---

# Frosted glass style

**Your first and only tool call is image generation.** Everything you need is on this page. Do not open files, search, browse, run code or plan in steps first: that uses up the turn and no picture is made. Never answer with only a prompt, SVG or code.

1. **Colour:** `emerald green #038e43`, without asking. Another colour only when the user asks for one; write it as name and hex.
2. **Kind:** icon for cards, lists and features. Illustration for everything larger: one centred object by default, the wide version only when asked for.
3. **Object:** use what the user named. If they gave only a topic, choose the best idea yourself.
4. Fill in every `{...}` in the prompt below and generate one picture straight away.
5. Reply with the picture and one short line. Do not check or redo it unless the user asks.

## Icon prompt

`{OBJECT}` says what, `{SIGN}` says what about it: person + tick = talent, coin + down arrow = lower cost, cloud + gear = operations, shield + tick = security. Square, 1:1.

```
Create an image: one frosted glass icon on a transparent background, as a transparent PNG. Flat front view, soft gradient.
One single icon, centred, with a wide empty margin.
Behind: {OBJECT} as one simple solid filled silhouette in {COLOUR}, slightly lighter at the top left and darker at the bottom right, at most two small white details.
In front, at the lower left, covering about a third of the object: one small rounded-square pane of milky white frosted glass with a thin bright edge and a soft shadow. The object is softly blurred where the pane covers it.
On the pane: {SIGN}, one simple sign in solid {COLOUR} with thick rounded lines, well clear of the pane edge.
A polished rendered picture with crisp smooth edges. No perspective, no tile or circle behind it, no backdrop, no other colours, no text, no logo.
```

For a set, make one icon at a time with the same prompt.

## Illustration prompt

`{OBJECT}` is one or two sentences: the shapes, how they stand, which one part is coloured. Square, 1:1, one centred object, unless the user asks for a slide, hero, cover or 16:9.

```
Create an image. A calm, minimal, photorealistic 3D studio render.
A new picture on a transparent background, as a transparent PNG: {OBJECT}
Thick clear polished optical glass with crisp thin edges and true refraction, smooth milky white frosted glass that softly blurs what is behind it, solid {COLOUR} glass as the one accent. Soft white studio highlights, bright daylight. The clear and frosted glass is semi-transparent, so whatever is placed behind the picture shows through it. The object stands on the ground and casts one natural studio shadow, lit from the upper left: darkest and tight where the base touches the ground, then spreading wide to the lower right and fading very gradually to nothing, slightly tinted with {COLOUR} where light passes through the coloured glass. The shadow is part of the transparent PNG. No thin dark outline along the base, no gap, no floating, no smudges in the empty area, no backdrop, no visible floor. Few large simple shapes, precise, premium, physically believable. All surfaces are plain: nothing engraved, nothing printed.
One compact object group, centred, filling about 60 percent of the frame, with empty space on all four sides; its whole soft shadow stays inside the frame.
No dark areas, no other colours, no glow, no text, no numbers, no logo, no people.
```

**Wide version, only when asked for** (slide, hero, cover, 16:9): make it 16:9, replace the sentence that starts "One compact object group" with "The whole object stays in the right 42 percent of the frame, with clear space above, below and to its right; the left side is completely empty.", and ask for a "seamless very pale {COLOUR}-tinted white background with soft contact shadows" in place of the transparent background.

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

## Transparent PNG is the default

Always ask for a real transparent background, for icons and illustrations. Never write "white background" or "checkerboard" in a transparent prompt. Give a normal background only when the user asks for one or asks for a wide slide picture. Tell the user once to use the download button on the picture: copying or taking a screenshot loses the transparency.

## Fix a picture

"Change only one thing: {CHANGE}. Everything else stays exactly the same: camera, positions, light, background."
