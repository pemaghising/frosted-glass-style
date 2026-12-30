# Glass illustrations

## Material: exactly three kinds of glass
1. **Clear:** thick polished optical glass, crisp thin edges in the brand colour, true refraction.
2. **Milky frosted:** smooth, softly blurs whatever is behind it.
3. **Solid brand colour:** the one accent. It marks the most important part.

## Idea first
Write two or three ideas in plain words and let the user choose before rendering. The object must explain the title.

| Title | Worked |
|---|---|
| Company | tower of clear floors on a coloured base |
| Services | rounded glass plates stepping up, front one coloured |
| Case studies | coloured shapes blurred behind a frosted panel, one sharp through a lens |
| Technology | glass cube coming apart into panes |
| Why us | five frosted panels with coloured signs around one coloured shape |
| Security | three shield plates, clear to coloured |
| AI | four-pointed star inside a clear sphere |

Rejected: engraved lines, circuit patterns, puzzle pieces, glow, rings around objects, many tiny particles, dark scenes.

## Prompt
Replace `{COLOUR}` with a plain colour name and hex (default `emerald green #038e43`), `{OBJECT}` with one or two sentences: the shapes, how they stand, which part is coloured. Attach `ref-lens.jpg`, recoloured first when the colour is not green.

```
Use the reference only for its material, light and calm minimal feeling; do not copy its objects or its background.
A new picture on a transparent background, as a transparent PNG: {OBJECT}
Thick clear polished optical glass with crisp thin edges and true refraction, smooth milky white frosted glass that softly blurs what is behind it, solid {COLOUR} glass as the one accent. Soft white studio highlights, bright daylight. The clear and frosted glass is semi-transparent, so whatever is placed behind the picture shows through it. The object stands on the ground and casts one natural studio shadow, lit from the upper left: darkest and tight where the base touches the ground, then spreading wide to the lower right and fading very gradually to nothing, slightly tinted with {COLOUR} where light passes through the coloured glass. The shadow is part of the transparent PNG. No thin dark outline along the base, no gap, no floating, no smudges in the empty area, no backdrop, no visible floor. Few large simple shapes, precise, premium, physically believable. All surfaces are plain: nothing engraved, nothing printed.
One compact object group, centred, filling about 60 percent of the frame, with empty space on all four sides; its whole soft shadow stays inside the frame.
No dark areas, no other colours, no glow, no text, no numbers, no logo, no people.
```

- **Default:** square 1:1, transparent PNG straight from the generator. Nano Banana 3 does this in the Gemini app; in the API set `response_format` to `"background": "transparent"` with `"mime_type": "image/png"`. Never write "white background" or "checkerboard" in this prompt.
- **Check the file:** it must be a PNG with an alpha channel. If the generator cannot do that, ask for a "seamless plain pure white background with soft contact shadows" instead and run `scripts/cutout.py`.
- **Wide with room for a headline**, only when the user asks for a slide, hero, cover or 16:9: replace the placement sentence with "The whole object stays in the right 42 percent of the frame, with clear space above, below and to its right; the left side is completely empty." and the transparent background with "seamless very pale {COLOUR}-tinted white background with soft contact shadows".
- "Which one stands out": make the others clear or frosted and only one coloured and taller.
- Exact shape needed (a logo form): attach a sheet with the reference on the left and the flat shape on the right, and say which half is for what.

## Fix a render
Edit the image, one change at a time: "Change only one thing: ... Everything else stays exactly the same: camera, positions, light, background."

## Generator
Use the image tool the user names or the project already uses. The approved renders were made with Nano Banana 3. Never upload confidential client files.
