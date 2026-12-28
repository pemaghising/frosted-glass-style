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
Replace `{COLOUR}` with a plain colour name and hex, `{OBJECT}` with one or two sentences: the shapes, how they stand, which part is coloured. Attach the recoloured `ref-lens.jpg`.

```
Use the reference only for its material, light, background and calm minimal feeling; do not copy its objects.
A new picture: {OBJECT}
Thick clear polished optical glass with crisp thin edges and true refraction, smooth milky white frosted glass that softly blurs what is behind it, solid {COLOUR} glass as the one accent. Soft white studio highlights, seamless very pale {COLOUR}-tinted white background, bright daylight, soft contact shadows. Few large simple shapes, precise, premium, physically believable. All surfaces are plain: nothing engraved, nothing printed.
The whole object stays in the right 42 percent of the frame, with clear space above, below and to its right; the left side is completely empty.
No dark areas, no other colours, no glow, no text, no numbers, no logo, no people.
```

- Headline elsewhere: change the placement sentence. Single object for a card: square, "floats alone, centred, wide empty margin on all sides".
- "Which one stands out": make the others clear or frosted and only one coloured and taller.
- Exact shape needed (a logo form): attach a sheet with the reference on the left and the flat shape on the right, and say which half is for what.

## Fix a render
Edit the image, one change at a time: "Change only one thing: ... Everything else stays exactly the same: camera, positions, light, background."

## Generator
Use the image tool the user names or the project already uses. The approved renders were made with the `gemini-image` skill (`"name@ref.png=idea"`); the user does not want Nano Banana 2.1. Never upload confidential client files.
