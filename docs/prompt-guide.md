# GPT-6.3 Astra prompt guide: how to prompt Astra for video

English · [简体中文](zh-CN/prompt-guide.md) · [← Back to the collection](../README.md)

GPT-6.3 Astra doesn't output video. It writes code — usually one self-contained HTML page, sometimes a script that drives an external renderer such as Blender — and the creator plays the result and records it. The patterns below come from the prompts creators posted with their videos in the [SandBase Lab collection][lab]. Each example links to the post it came from.

The collection is large — 386 posts at the time of writing, of which 14 share a prompt — but launch-week posts share their *method* more often than their full prompt text. So this guide quotes what the posts actually say, including the ones that describe a task in one line rather than pasting a paragraph. It grows with the collection: every new post that carries a prompt gets folded into a pattern here.

## 1. Name the deliverable before anything else

Astra will happily build a whole renderer, so the first line decides how much of the job it takes on. The clearest prompts here all fix the output format immediately:

- [@gabrielchua][gabriel1] asked for "the coolest visual you can create in a single HTML file" under 100 KB — a size cap, a file format and no external assets, in one clause ([@gabrielchua][gabriel1]).
- [@dkundel][dkundel] describes the forest drive as "a single prompt with GPT-6.3 Astra on Persistent" and a 6-hour budget, and the post notes "the entire renderer is built from scratch" ([@dkundel][dkundel]).
- The three-word version works too when the format is obvious: "Shock me in 3D and Animation without imagegen" ([@kdnbmb][kdnbmb]). The `without imagegen` half is doing real work — it forces the model to draw with code instead of describing a picture.

An open brief is fine, but say what the artifact is. "Shock me" produced a 3D animation because the creator named the medium; the same words without "in 3D" would have produced something else.

## 2. Write the duration, frame rate and resolution as numbers

Video prompts fail quietly when the timing is left to the model: you get a loop of unknown length, or a page that renders one pretty frame. The posts that came back with finished clips all specified the numbers:

- "15-second animation", "1080p. 60fps. 900 frames" ([@UniverseIce][universeice]) — the arithmetic is consistent (15 × 60 = 900), and the creator checked it.
- "a 40 second clip of driving through a sparse forest" ([@dkundel][dkundel]).
- "a 30-second 3D drone fly-through video" ([@cfenghub][cfenghub]).

Put them in the first paragraph, not at the end. A duration also gives you something to aim `scripts/record.mjs` at (see the [tutorial](tutorial.md#4-turn-the-page-into-a-video)).

## 3. Direct the camera and the light

The difference between the clips that read as cinematic and the ones that read as a tech demo is almost always camera and lighting language. Two posts spell it out:

- "shot from the inside of a car from the POV of the driver. The sun is low at sunset from the left side. The scene should be photorealistic and cinematic with proper reflects and light artif[acts]" ([@dkundel][dkundel]) — position, time of day, light direction, and the quality words, in that order.
- "从云海雪山、丁达尔光森林、一路俯冲穿过海上岩拱、钻进霓虹不夜城" ("from a sea of clouds over snow peaks, a forest of crepuscular rays, diving through a sea arch, into a neon night city") ([@cfenghub][cfenghub], translated) — a shot list rather than one camera position.

Both name where the light comes from. That single detail is what most other prompts here omit, and it is free to add.

## 4. Ask for the audio in the same prompt

Several creators got sound without a second tool, and the ones who mention it say so explicitly:

- "It generated everything using pure code, even the music and sound effects" ([@UniverseIce][universeice]).
- "It also has pretty nice soundeffects" ([@kdnbmb][kdnbmb]) — noted as a surprise, which suggests the creator did not ask for them.
- The most literal version: "In LilyPond, write a fugue for organ in the style of Bach." with "Extra High effort" ([@aug5thmusic][aug5thmusic]) — music as the deliverable, not a soundtrack.

If you want sound, say what kind: score, ambience, or effects timed to the action. If you don't, say that too — a silent page records cleaner and is easier to edit.

## 5. Give it a system to build, not a picture to describe

Astra does better on subjects with parts that have to work together. The Ferrari post is the cleanest statement of the pattern — the prompt is one sentence and it is an instruction to *assemble*:

- "Ferrari 458 Italia'nın V8 motorunu inşa ederek başla" ("start by building the V8 engine of the Ferrari 458 Italia") ([@Melothemyth777][melothem], translated).
- "ガチャ演出作って" ("make a gacha pull animation") ([@gigabit_million][gigabit]) — and the result links out to a playable arcade build, so the animation had to be a working state machine.
- "研究参考图，用无头模式调用 Blender 写代码做一段 30 秒 3D 无人机穿越的视频" ("study the reference images, call Blender in headless mode and write code for a 30-second 3D drone flythrough") ([@cfenghub][cfenghub], translated) — a scene graph plus a camera path.

Objects with structure — an engine, a game state, a level — give the model something to be right or wrong about, which is also what makes the output worth recording.

## 6. Hand it an external engine when the scene is heavy

Two paths show up in the collection, and the choice matters more than any wording trick:

- **Pure browser code.** One HTML file, Three.js or Canvas or raw WebGL, no assets ([@gabrielchua][gabriel1], [@kdnbmb][kdnbmb]). Fast to share, easy to record, and the whole thing is one file you can read.
- **A real renderer, driven headlessly.** [@cfenghub][cfenghub] had it call Blender in headless mode from a prompt plus reference images, and the post's point is that the camera and lighting stayed under code control — "不抽风、不崩坏" ("no drifting, no falling apart"). [@dkundel][dkundel] took the other extreme: a six-hour persistent session with the renderer built from scratch.

If the scene needs global illumination, real geometry or a long camera move, ask for Blender and accept a longer run. If it needs to open from a URL in a second, keep it in one HTML file and accept a stylised look.

## 7. Budget the run in wall-clock time, then check the arithmetic

Runs in this collection range from minutes to most of a day, and no creator quoted a dollar figure — so plan in time first:

- 7 minutes 22 seconds for a 900-frame 1080p60 immune-cell animation, which the creator says used "less than 1% of my quota" ([@UniverseIce][universeice]).
- 20 minutes for the Blender flythrough ([@cfenghub][cfenghub]); 26 minutes for a launch film with the one-line brief "Create a launch video for @higgsfield_ai. Make no mistakes." ([@baran__robin][baran]).
- 2 hours 11 minutes for the Ferrari engine ([@Melothemyth777][melothem]); a 6-hour budget for the forest drive ([@dkundel][dkundel]).

At the list price of $40 per million output tokens ([model page][model]), a run that writes 30,000 tokens costs $1.20 in output alone, and prompts from 272,000 tokens bill at the long-context rate of $60 per million output. A 40-second multi-pass scene spends far more than a 15-second one, so decide the length before you decide the budget.

## A prompt to start from

```text
Build [subject] as ONE self-contained HTML file that plays from disk with no build step.

Length: [15] seconds at [60] fps, [1080]p. Make it loop cleanly or hold on a final frame.
Look: [style, e.g. photoreal / low-poly / neon], [mood]. Light comes from [direction], [time of day].
Camera: [one continuous move, e.g. dolly forward from the driver's seat], then [settle / cut].
Sound: [ambient bed + effects timed to the action, or: silent].
Rules: [the numbers it must respect — part counts, gear ratios, camera speed, seconds per beat].

Technical:
- Everything inline: no external fonts, images, models or audio files. Textures and sound in code.
- Fill the viewport, no scrolling, 60 fps on a laptop.
- Before you finish, check the page loads with zero console errors and that the animation runs to the end.
- Return only the complete HTML, from <!DOCTYPE html> to </html>. Do not abbreviate.
```

For scenes that need a real renderer, swap the first line for: `Write a Python script that drives Blender in headless mode to render [scene], then run it.` — the route [@cfenghub][cfenghub] took.

Try it on the [Lab text arena][arena] to run it on Astra and other models side by side, or with the API in the [tutorial](tutorial.md).

## Settings

- **Output budget.** The curl example in the README asks for 128,000 output tokens. Long single-file scenes and multi-pass Blender scripts both produce big completions; a tight limit gives you a truncated file that still bills.
- **One shot vs. iteration.** Most launch-week pieces here are one shot, including the strongest ones ([@dkundel][dkundel], [@UniverseIce][universeice]). Where creators iterated, the loop was a long harness session and the cost went up with the clock, not down.
- **Effort.** [@aug5thmusic][aug5thmusic] ran the LilyPond fugue at "Extra High effort" and [@gabrielchua][gabriel2] ran the 100 KB visual at Extra High as well; the one-line briefs that worked fastest were the short, constrained ones.

---

Quotes are short excerpts credited to their authors; follow the links for the full posts and videos. Translations from Turkish, Chinese and Japanese are ours.

[lab]: https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[arena]: https://www.sandbase.ai/arena/text?models=openai%2Fgpt-6.3-astra&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[model]: https://www.sandbase.ai/model/openai/gpt-6.3-astra?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[gabriel1]: https://x.com/gabrielchua/status/2131510090822029437
[gabriel2]: https://x.com/gabrielchua/status/2131581548998840666
[dkundel]: https://x.com/dkundel/status/2131537806073684464
[kdnbmb]: https://x.com/kdnbmb/status/2131493724316213388
[universeice]: https://x.com/UniverseIce/status/2131562578136662109
[cfenghub]: https://x.com/cfenghub/status/2131588853458755916
[aug5thmusic]: https://x.com/aug5thmusic/status/2131501359803642098
[melothem]: https://x.com/Melothemyth777/status/2131670599596650608
[gigabit]: https://x.com/gigabit_million/status/2131601732006486331
[baran]: https://x.com/baran__robin/status/2131546810984603878
