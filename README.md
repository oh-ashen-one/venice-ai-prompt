# venice ai prompt

the exact prompt we gave 4 ai coding models to build venice (st mark's campanile, the grand canal and the rialto bridge, the side canals and the bridge of sighs, st mark's square with the basilica and the doge's palace, the salute dome at the canal mouth) as a voxel city that builds itself.

![one frame from the four-model venice compare](assets/preview.jpg)

this is not ai video. each strip is real `game.html` that model wrote with three.js, recorded frame by frame.

## quick start

1. make an empty folder and put `PROMPT.md` and `shot.py` in it.
2. paste the contents of `PROMPT.md` into claude code, openai codex, gemini cli, devin, or agy. don't add extra instructions. let it write `game.html`.
3. open `game.html` in a browser, or run the checker the prompt tells the model to use:

```bash
pip install playwright
playwright install chrome
python shot.py 0 6 10 15 20 25 29.9
```

that drops stills into `shots/` at those seconds.

to record your own 30s strip the same way we did (needs ffmpeg):

```bash
python tools/record_strip.py . strip.mp4 900
```

## how the compare was made

every model got the same `PROMPT.md`, byte for byte, in its own empty folder. nobody edited the city's code after.

each model had to expose `window.setTime(t)` so the same time always gives the same picture. we recorded each unedited `game.html` in headless chrome (swiftshader) at 1080×360, 30 fps, 30 seconds (900 frames), by calling `setTime(i/30)` for every frame.

the vertical cut stacks four strips in a 1080×1920 frame with 240px black bars top and bottom. price is that run's real tokens times the lab's published api list rates (including cache reads and writes). time is wall clock from start to finish. if a run has no token log, we leave the price off. we never invent a number.

layout and the idea of publishing the prompt + `shot.py` come from [tinkerwise's city builds guide](https://tinkerwiseai.com/guide-city-builds). this is our run of that format, not their builds.

## this cut

four models from four labs, all started at the same time on dec 4, 2026 (7:49 am america/new_york). top to bottom:

| strip | model | lab | cli | time | price |
|---|---|---|---|---|---|
| 1 | gpt-6-luna (high reasoning) | openai | codex | 11m 00s | $0.04 |
| 2 | gemini-4-neon-high | google | agy | 23m 31s | $3.88 |
| 3 | claude-opus-4-8 (high effort) | anthropic | claude code | 21m 20s | $8.16 |
| 4 | nemotron-3-5-super-high | nvidia | devin | 14m 50s | $1.64 |

prices are api-equivalent from each run's token log × each lab's published list rates that day (per 1M tokens: gpt-6 luna $0.10 in / $0.01 cached / $0.50 out; gemini 4 neon $3 / $0.15 / $15; claude opus 4.8 $5 in / $0.50 cache read / $10 1-hour write / $25 out, which matches the $8.16 claude code reported for the run; nemotron 3.5 super $0.20 in / $0.04 cached / $0.50 out). they are not a share of a monthly plan. most of every price is cache reads from the model re-reading its own file between screenshot checks.

every model finished on its first try. the nemotron strip is the weakest of the four (dark, sparse blocks and a thin campanile at the end). that is its real, unedited recording.

## what's in this repo

- `PROMPT.md` — the prompt, unchanged
- `shot.py` — the checker the prompt tells the model to run
- `tools/record_strip.py` — the frame-by-frame recorder we used for each strip
- `assets/preview.jpg` — one frame from the compare

## about me

i'm ashen. i make ai model compare shorts and other ai videos.

- x: [@ashen_one](https://x.com/ashen_one)
- instagram: [@ASHENONEBOT](https://www.instagram.com/ASHENONEBOT)
- twitch: [ashenonebott](https://www.twitch.tv/ashenonebott)
- tiktok: [@ashenbot](https://www.tiktok.com/@ashenbot)
- clip farm: [clipfarm.com](https://clipfarm.com)

## license

mit. take the prompt, run it, post your city.
