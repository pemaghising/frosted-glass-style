# Frosted glass style

One style, two editions of the skill. Both are called `lfglass`; the default colour is green `#038e43`.

- `SKILL.md`: Claude Code. Icons are drawn by `scripts/icons.py`, illustrations use a prompt recipe.
- `gemini/app-skill.md`: Gemini app. Everything is made with Nano Banana, no scripts. Never name it `SKILL.md`: Gemini CLI would install it over the main skill.
- `scripts/pack_gemini.py` builds `dist/lfglass-gemini.zip`. Run it after every change to `gemini/app-skill.md`, and commit the zip.

The illustration prompt is in `references/illustrations.md`, `gemini/app-skill.md` and `gemini/chat-prompt.txt` (pasted into a Gemini chat, no reference images): change them together.
Gemini lessons (2026-12-30): the skill must be one file and must draw as its first step, or Gemini answers "no tool calls are remaining". Never write "Nano Banana" inside a picture prompt: it draws bananas. Never put scripts in the zip: on 2026-12-30 a work Gemini account refused the skill because it held `cutout.py`.
Gemini limits: name 64 characters, description 1,024, `SKILL.md` at the top of the zip.
`docs/` holds the README pictures only.
This repo is meant for sharing: no private or client details.
The README download link points to the latest GitHub release: after a new zip, publish a release with `dist/lfglass-gemini.zip` and `dist/release/single/SKILL.md` attached under the same file names. `dist/release/single/SKILL.md` is a built, uncommitted copy for Gemini accounts that refuse a zip: edit `gemini/app-skill.md` instead.
