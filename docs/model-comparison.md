# GPT-6.3 Astra vs Claude Opus 5.5, Gemini 4 Argon and DeepSeek V4.1 Flash 1017

English · [简体中文](zh-CN/model-comparison.md) · [← Back to the collection](../README.md)

Two kinds of evidence, kept apart:

1. **What we measured.** The Lab [Evals boards][evals] publish Artificial Analysis data, and the Lab [Pelican Test][pelican] runs the same fixed prompt on every model and scores the result. Small samples, but the same conditions for everyone.
2. **What creators reported.** Head-to-heads posted on X with their own prompts, timings and settings. Useful context, not verified by us.

GPT-6.3 Astra was announced on December 11, 2026. That date decides how this page reads: **neither measured board has a row for it yet**, so every measured number below belongs to a different build than the one this list is about.

## What we measured: Lab Evals boards

**There is no GPT-6.3 Astra row on any Lab Evals board.** The boards carry the Artificial Analysis snapshot of 2026-10-19 (705 models), taken almost two months before Astra was announced, so nothing here can place it against the field. What the snapshot does give you is the frontier it will be measured against, plus the previous OpenAI generation, which is the closest measured reference point that exists:

| Model (row on the board) | [Intelligence Index][b-intel] | [Coding][b-coding] | [Agentic][b-agentic] | [Output speed][b-speed] | [Cost per task][b-cost] |
|---|---|---|---|---|---|
| **GPT-6.3 Astra** | **not on the board** | — | — | — | — |
| GPT-6.1 Sol (Max, previous generation) | 51.8 (#13 of 695) | — | — | 60 tok/s (#281 of 371) | $0.724 (#112 of 190) |
| Claude Opus 5.5 (Max) | 57.6 (#1) | not on the board | not on the board | 98 tok/s (#187) | $5.98 (#188) |
| Gemini 4 Argon (High) | 52.6 (#9) | — | — | not on the board | $1.99 (#158) |
| DeepSeek V4.1 Flash 1017 (Max) | 45.1 (#36) | — | — | 230 tok/s (#33) | $0.262 (#74) |
| GLM-5.3 (Max) | 44.8 (#38) | 74.8 (#29) | 53.1 (#8) | 95 tok/s (#194) | $2.01 (#160) |
| Kimi K3 (Max) | 43.6 (#45) | 76.2 (#20) | 50.0 (#22) | 42 tok/s (#337) | $2.00 (#159) |
| Claude Haiku 5.5 (Max) | 43.4 (#46) | — | — | 232 tok/s (#31) | $0.213 (#67) |

What this says, and what it doesn't:

- **Nothing about Astra's score.** GPT-6.1 Sol sits 5.8 points behind Claude Opus 5.5 on the Intelligence Index at this snapshot, and it is the row Astra replaces — not a row Astra inherits. Until Artificial Analysis measures the new model, treat an X claim that it "beats" any model above as one creator's run.
- **Astra's list price is high relative to the cheap end of this table.** At $8 per million input tokens and $40 per million output ([model page][model]), a run that writes 30,000 tokens costs $1.20 in output alone. DeepSeek V4.1 Flash 1017's cost-per-task of $0.262 on the board is a different measurement — a whole task, not a token count — so the two are not directly comparable, but they set expectations in opposite directions.
- **No coding or agentic row for most of the field.** Only GLM-5.3 and Kimi K3 carry coding rows in this table, which is why agent-style claims in this collection are creator-run rather than measured.

## What we measured: Lab Pelican Test

The [Pelican Test][pelican] asks each model for an SVG of a pelican riding a bicycle, once static and once animated (wheels spin, legs pedal, CSS/SMIL only). The page is rendered to PNG and scored 0 to 5 by an LLM judge on four questions: recognizable, actually riding, a bike that works, looks good. Cost is the real billed amount on SandBase.

**There is no GPT-6.3 Astra row on the Pelican leaderboard either.** The board read on 2026-10-20 (22 models, 128 results) predates the release, so these are its rivals' rows as reference:

| Rank | Model | Results | Score | Renders | Animation moves | Avg cost |
|---|---|---|---|---|---|---|
| 1 | openai/gpt-6.1-sol | 6 | 3.79 | 100% | 100% | $0.026 |
| 2 | google/gemini-4-argon | 4 | 3.75 | 100% | 100% | $0.150 |
| 4 | anthropic/claude-opus-5.5 | 6 | 3.46 | 100% | 100% | $0.223 |
| 5 | deepseek/deepseek-v4.1-flash | 6 | 3.44 | 100% | 100% | $0.017 |
| 6 | anthropic/claude-haiku-5.5 | — | 3.25 | 100% | 100% | — |
| 6 | openai/gpt-6-luna | 2 | 3.25 | 100% | 100% | $0.006 |
| 9 | moonshotai/kimi-k3 | — | 3.21 | — | — | — |

What this says:

- **The bar for the previous OpenAI generation is high and cheap.** GPT-6.1 Sol leads the board at 3.79 for $0.026 a drawing; that is the comparison Astra will invite on day one, and it is not yet possible to say whether it clears it.
- **The test rewards short, self-contained SVG.** It is a weak proxy for the long HTML pages and Blender scripts in this collection, which is the kind of work Astra is actually used for here. Read the board as a floor, not a verdict.
- **Run it yourself.** [One submission][pelican-run] adds a row; a handful of runs is enough to place the model somewhere honest.

## What creators reported

Same-prompt comparisons and solo runs posted on X. Numbers are as the creator stated them, and the setup varies: some ran a persistent harness session, some a single API call, at least one drove Blender.

**No post in this collection quotes a dollar cost.** Creators report wall-clock time and, in one case, quota share. So the table below has no price column — that is the state of the evidence, not an omission.

| Creator | Task | Astra | Rival / baseline | Creator's verdict |
|---|---|---|---|---|
| [@0xRhinoX][rhino] | "melt 200 gummy bears into one giant bear and bring it to life", same prompt for both | The bear "smiles and winks at you" | Claude Fable 5.2: "has no eyes lol" | Prefers Astra's result; calls the model "unreal" |
| [@agi_aibusi][agi] | Same tree shot, two render paths | C++ render | Three.js render | Says C++ "can express things more precisely", but is more impressed by cost: "マジで全然トークン減らない" ("the tokens really don't go down at all") |
| [@Melothemyth777][melothem] | "Start by building the V8 engine of the Ferrari 458 Italia" | 2 h 11 min, with sound | — | "Tek kelime ile olay sesli izleyin" ("watch it with sound, in a word") |
| [@dkundel][dkundel] | 40-second forest drive, POV of the driver, sunset light from the left | Single prompt, persistent session, 6-hour budget | — | Notes the entire renderer was built from scratch |
| [@UniverseIce][universeice] | One-sentence brief: 15-second immune cell engulfing a bacterium | 1080p60, 900 frames, 7 min 22 s, "less than 1% of my quota", code-generated music and SFX | — | "absolutely insane" |
| [@cfenghub][cfenghub] | Reference images + "study them, call Blender headless, 30-second drone flythrough" | 20 min | Asks whether video models are still needed | Camera and lighting stayed under code control: "不抽风、不崩坏" |
| [@baran__robin][baran] | "Create a launch video for @higgsfield_ai. Make no mistakes." | 26 min | — | Posts it as a speed result |
| [@kdnbmb][kdnbmb] | "Shock me in 3D and Animation without imagegen" | Delivered a 3D animation with sound effects | — | "Fire release"; says it was given no other instruction |
| [@gabrielchua][gabriel1] | "the coolest visual you can create in a single HTML file" under 100 KB | One-shot | — | Posts it as a hello-world |
| [@gigabit_million][gigabit] | "ガチャ演出作って" ("make a gacha pull animation") | Playable result linked from the post | — | Surprised by the level |
| [@aug5thmusic][aug5thmusic] | "In LilyPond, write a fugue for organ in the style of Bach." (Extra High effort) | A notated fugue, played back | — | Posts the audio |
| [@birdabo][birdabo] | "mega swarm until the local pond is dry", hyper-real city at iPhone POV with sound design | Hyper-real city clip with sound design | — | "i have no words…" |
| [@leonyann777][leonyann] | 一句 prompt：做一支高级感强且唯美的杭州市宣传片视频 ("one prompt: a polished, beautiful Hangzhou promo") | A city promo film | — | Posts the clip direct from the model |
| [@gabrielchua][gabriel2] | "create the coolest visual you can create in a single HTML file" under 100 KB | A particle piece | — | Second run, same constraint, different output |
| [@kdnbmb][kdnbmb] | 3D + animation, no image generation | See above | — | Running more tests |

The pattern across both sources, honestly stated:

- **Time is the only number anyone agrees on, and it is wide.** 7 minutes to 2 hours 11 minutes for finished clips, with a 6-hour budget behind the longest one. Nothing in this collection supports a claim about tokens-per-second or cost-per-video.
- **Quality reports are enthusiastic and single-run.** Every positive verdict above comes from one prompt, one run, usually posted within hours of release. That includes the gummy-bear head-to-head, which is one comparison against one rival.
- **The interesting disagreement is about the render path, not the model.** [@agi_aibusi][agi] found C++ output more precise than Three.js on the same shot; [@cfenghub][cfenghub] went further and had it drive Blender. Both suggest Astra's advantage shows up in tasks where the code has to hold a scene together, which no board measures.

## Rerun before you trust a comparison

Results move a lot with the setup. Reasoning effort, the harness, whether images were allowed, and the render path all change the output more than the model choice does. Run the prompt yourself: paste it into the [Lab text arena][arena] with two or three models selected, or see the [tutorial](tutorial.md).

## More measurements

- [Lab Evals boards][evals] — Artificial Analysis data, snapshot 2026-10-19. Search for "Astra" to see the absence yourself, and check back: the boards refresh, this page does not.
- [Lab Pelican Test][pelican] — same prompt on every model, scored the same way, with the drawings on screen.
- [All AI video collections on SandBase Lab][collections] — the same list for other models, including [DeepSeek V4.1 Flash 1017][ds-repo] and [Gemini 4 Argon][gemini-repo].

---

Lab data: [Evals boards][evals] (Artificial Analysis, snapshot 2026-10-19) and [Pelican Test][pelican] (read 2026-10-20); both predate GPT-6.3 Astra and contain no row for it. Creator data: their posts, linked; not independently verified.

[evals]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[b-intel]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=intelligence
[b-coding]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=coding
[b-agentic]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=agentic
[b-speed]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=speed
[b-cost]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=cost
[pelican]: https://www.sandbase.ai/arena/pelican-test?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[pelican-run]: https://www.sandbase.ai/arena/pelican-test?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=run
[arena]: https://www.sandbase.ai/arena/text?models=openai%2Fgpt-6.3-astra&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[model]: https://www.sandbase.ai/model/openai/gpt-6.3-astra?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[collections]: https://www.sandbase.ai/lab/ai-videos?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[ds-repo]: https://github.com/sandbase-lab/awesome-deepseek-v4.1-flash
[gemini-repo]: https://github.com/sandbase-lab/awesome-gemini4-argon
[rhino]: https://x.com/0xRhinoX/status/2131500967778553909
[agi]: https://x.com/agi_aibusi/status/2131618129122136156
[melothem]: https://x.com/Melothemyth777/status/2131670599596650608
[dkundel]: https://x.com/dkundel/status/2131537806073684464
[universeice]: https://x.com/UniverseIce/status/2131562578136662109
[cfenghub]: https://x.com/cfenghub/status/2131588853458755916
[baran]: https://x.com/baran__robin/status/2131546810984603878
[kdnbmb]: https://x.com/kdnbmb/status/2131493724316213388
[gabriel1]: https://x.com/gabrielchua/status/2131510090822029437
[gabriel2]: https://x.com/gabrielchua/status/2131581548998840666
[gigabit]: https://x.com/gigabit_million/status/2131601732006486331
[aug5thmusic]: https://x.com/aug5thmusic/status/2131501359803642098
[birdabo]: https://x.com/birdabo/status/2131713577698672935
[leonyann]: https://x.com/leonyann777/status/2131636809595850906
