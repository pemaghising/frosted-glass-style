![lfglass: frosted glass icons and illustrations in your colour](docs/cover.jpg)

# lfglass

A skill that teaches your AI assistant one visual style: frosted glass. Ask in plain words and get icons and 3D illustrations that belong together.

```bash
npx skills add pemaghising/frosted-glass-style
```

## What it makes

| | Icons | Illustrations |
|---|---|---|
| **Look** | One solid object behind one frosted glass pane | Large, calm 3D renders of clear, milky and coloured glass |
| **Use for** | Cards, lists, features | Heroes, covers, section pages, slides |
| **You get** | 36 ready icons as transparent PNG or SVG, or a new one | A new picture in your colour, with or without a background |

Everything is green `#038e43` by default. Name another colour and the whole set follows it.

![Four glass illustrations: green steps, blue shields, a violet cube and an orange star in a sphere](docs/gallery.jpg)

### Transparent PNG, ready for any page

Ask for "transparent" and the background goes away. The glass stays see-through and the soft shadow stays with it.

![Glass illustrations without a background on white, blue, yellow and pink](docs/transparent.jpg)

## Install

### Claude Code, Cursor, Codex and other coding agents

You need [Node.js](https://nodejs.org).

```bash
npx skills add pemaghising/frosted-glass-style
```

Choose your agent when it asks, then start a new session.

### Gemini CLI

```bash
gemini skills install https://github.com/pemaghising/frosted-glass-style
```

### Gemini app (makes pictures with Nano Banana, no coding)

You must be 18 or over. Google offers skills on personal accounts first; work and school accounts may not have them yet.

1. **[Download lfglass-gemini.zip](https://github.com/pemaghising/frosted-glass-style/releases/latest/download/lfglass-gemini.zip)**. Do not unzip it.
2. Open [gemini.google.com](https://gemini.google.com) on a computer.
3. In the sidebar choose **Customize**, then **Skills**. If Customize is hidden, click **More** first.
4. Click **Create**, then **Upload**, click **files** and choose the zip.
5. Review it and click **Create**.

**Zip refused?** Some accounts only take PDF, CSV, PY, TXT and MD files. Download [SKILL.md](https://github.com/pemaghising/frosted-glass-style/releases/latest/download/SKILL.md) and upload that one file instead. It has the same instructions without the reference pictures.

**No download: install from a chat.** Open [this text](gemini/chat-prompt.txt), copy all of it with the copy button, paste it into a chat at [gemini.google.com](https://gemini.google.com) on a computer, and send. Gemini saves it to your Skills page. This version has no reference pictures, so the zip gives a closer match.

## Use it

In Claude Code type `/lfglass`. In the Gemini app type `/` and pick **lfglass**. In other agents, say "use lfglass".

| You want | Ask |
|---|---|
| Ready icons | `/lfglass security, ai and speed icons` |
| Another colour | `/lfglass all icons in #2563eb as SVG` |
| A new icon | `/lfglass a new icon: a padlock with a tick` |
| A hero picture | `/lfglass a hero illustration for "Our services"` |
| No background | `/lfglass a glass shield in blue, transparent PNG` |
| Ideas first | `/lfglass give me three ideas for a page about AI` |

### What each part needs

| Task | Needs |
|---|---|
| 36 ready icons, recolouring, transparent PNG | [`uv`](https://docs.astral.sh/uv/) on your computer. Free, no AI image tool |
| New illustrations in a coding agent | An image tool connected to that agent |
| Pictures in the Gemini app | Nothing else. For a transparent PNG, run `cutout.py` on your computer, see below |

## The 36 icons

![All 36 icons](assets/icons-sheet.png)

Names, in the same order:

`design` `app` `data` `datapipe` `talent` `shortage` `method` `culture` `ai`<br>
`idea` `speed` `ops` `opsgear` `feedback` `team` `layers` `timeline` `copilot`<br>
`quality` `flexible` `cost` `globe` `code` `health` `bulb` `aiidea` `agile`<br>
`remote` `voice` `agent` `scan` `consult` `target` `chart` `fund` `security`

### Without an AI assistant

The scripts also work by themselves:

```bash
git clone https://github.com/pemaghising/frosted-glass-style
cd frosted-glass-style
uv run --script scripts/icons.py --out icons --svg security ai speed
uv run --script scripts/icons.py --out icons --color "#2563eb"
uv run --script scripts/recolor.py assets/ref-steps.jpg --color "#2563eb" --out hero.png
uv run --script scripts/cutout.py hero.png --out hero-transparent.png
```

No icon names means all 36. Add `--size 1024` for larger PNG files.

## Tips

- Use icons on white or a very pale background. On dark pages put them on a light card.
- Transparent illustrations look best on white, pale or light coloured backgrounds.
- One illustration per page. More than that and it stops looking special.
- To fix a picture, ask for one change at a time.

## If something goes wrong

| Problem | Try |
|---|---|
| `/lfglass` does not show up | Start a new session |
| `uv` not found | [Install uv](https://docs.astral.sh/uv/getting-started/installation/), then open a new terminal |
| The agent writes a prompt but makes no picture | It has no image tool. Use the Gemini app |
| Gemini says skills with code or scripts are not supported | Download the zip again. Version 1.0 had a script inside, 1.0.1 has none |
| The style looks off in the Gemini app | Attach [`icons-sheet.png`](assets/icons-sheet.png) or [`ref-lens.jpg`](assets/ref-lens.jpg) to the chat and ask again |

Update with `npx skills update lfglass`. Remove with `npx skills remove lfglass`. In the Gemini app, upload the new zip.

## What is inside

| Path | What it is |
|---|---|
| `SKILL.md` | The skill for coding agents |
| `references/` | How to make a new illustration or icon |
| `scripts/` | Draw the icons, recolour a render, remove its background, build the Gemini zip |
| `assets/` | Style references |
| `gemini/app-skill.md` | The Gemini app version. After a change run `python scripts/pack_gemini.py` |
| `dist/` | The zip for the Gemini app |

Found a problem or want a new icon? [Open an issue](https://github.com/pemaghising/frosted-glass-style/issues).
