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

### Transparent PNG by default

You get one centred object with no background and a soft shadow, ready for any page. Ask for a slide, hero or cover to get a wide picture with room for a headline instead.

![Glass illustrations without a background on white, blue, yellow and dark](docs/transparent.jpg)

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

### Gemini app (no coding)

You must be 18 or over. Some work and school accounts may not have skills yet.

1. Download one of these. Both contain the same skill, so you only need one:

   | Download | Good to know |
   |---|---|
   | **[lfglass.zip](https://github.com/pemaghising/frosted-glass-style/releases/latest/download/lfglass.zip)** | Upload it as it is, do not unzip it |
   | **[SKILL.md](https://github.com/pemaghising/frosted-glass-style/releases/latest/download/SKILL.md)** | Just the single file. Use it if Gemini does not take the zip. Keep the name `SKILL.md`, Gemini needs it |

2. Open [gemini.google.com](https://gemini.google.com) on a computer.
3. In the sidebar choose **Customize**, then **Skills**. If Customize is hidden, click **More** first.
4. Click **Create**, then **Upload**, click **files** and choose the file you downloaded.
5. Click **Continue**, review it, and click **Create**.
6. Open a new chat, type **`@lf`**, pick **lfglass** from the list, and add your request, for example `a glass rocket`.

**No download: install from a chat.** Open [this text](gemini/chat-prompt.txt), copy all of it with the copy button, paste it into a Gemini chat on a computer, and send. Gemini saves it to your Skills page.

## Use it

In Claude Code type `/lfglass`. In the Gemini app type **`@`** (not `/`), pick **lfglass**, then write what you want. In other agents, say "use lfglass".

In the Gemini app, use `@lfglass` in place of `/lfglass` in these examples.

| You want | Ask |
|---|---|
| Ready icons | `/lfglass security, ai and speed icons` |
| Another colour | `/lfglass all icons in #2563eb as SVG` |
| A new icon | `/lfglass a new icon: a padlock with a tick` |
| A wide picture with room for a headline | `/lfglass a 16:9 hero illustration for "Our services"` |
| One object, transparent PNG | `/lfglass a glass shield in blue` |
| Ideas first | `/lfglass give me three ideas for a page about AI` |

### What each part needs

| Task | Needs |
|---|---|
| 36 ready icons, recolouring, transparent PNG | [`uv`](https://docs.astral.sh/uv/) on your computer. Free, no AI image tool |
| New illustrations in a coding agent | An image tool connected to that agent |
| Pictures in the Gemini app | Nothing else. Use the download button on the picture: a screenshot loses the transparency |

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
uv run --script scripts/shadow.py gemini-picture.png --out final.png
```

No icon names means all 36. Add `--size 1024` for larger PNG files.

## Tips

- Use icons on white or a very pale background. On dark pages put them on a light card.
- `shadow.py` gives a transparent PNG a clean, natural shadow. `--strength 0.7` makes it lighter.
- `cutout.py` removes the background from an older picture. Its glass is fully see-through, so use it on light backgrounds.
- One illustration per page. More than that and it stops looking special.
- To fix a picture, ask for one change at a time.

## If something goes wrong

| Problem | Try |
|---|---|
| `/lfglass` does not show up in Claude Code | Start a new session |
| `/` shows nothing in the Gemini app | Type `@` instead. A few accounts may still use `/` |
| `uv` not found | [Install uv](https://docs.astral.sh/uv/getting-started/installation/), then open a new terminal |
| The agent writes a prompt but makes no picture | It has no image tool. Use the Gemini app |
| The shadow looks weak or the empty area has smudges | Run `scripts/shadow.py` on the downloaded PNG. Coding agents do this for you |
| Gemini shows "Skills: lfglass" but no picture | Send "Generate the picture now." in the same chat |
| The style looks off in the Gemini app | Attach [`icons-sheet.png`](assets/icons-sheet.png) or [`ref-lens.jpg`](assets/ref-lens.jpg) to the chat and ask again |

Update with `npx skills update lfglass`. Remove with `npx skills remove lfglass`. In the Gemini app, delete the skill and upload it again.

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
