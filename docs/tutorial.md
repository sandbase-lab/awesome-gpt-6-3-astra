# GPT-6.3 Astra tutorial: from prompt to video

English · [简体中文](zh-CN/tutorial.md) · [← Back to the collection](../README.md)

From a prompt to an MP4 in four steps. Astra writes a web page — or a script that renders one — and you play it and record it.

## 1. Start from a video you like

Open any title in the [collection](../README.md) to reach its page on [SandBase Lab][lab]: the video, the original post and, when the creator shared one, the prompt. Press **Recreate**. Lab opens the text arena with the post loaded and GPT-6.3 Astra selected. Sign in, run it, and you get the code back, with a live preview.

No prompt shared? Write one with the [prompt guide](prompt-guide.md). It has a fill-in template.

## 2. Compare models on the same prompt

In the [text arena][arena], add one or two more models next to Astra (for example `anthropic/claude-opus-5.5`, `google/gemini-4-argon` or `deepseek/deepseek-v4.1-flash`) and run once. Every model gets the same words, and each result shows its cost and time. That is how a good share of this collection was made — 55 of the 386 posts are tagged *Tests & comparisons* — and it is the quickest way to check a claim from the [comparison page](model-comparison.md) on your own task.

## 3. Or call the API

GPT-6.3 Astra is `openai/gpt-6.3-astra` on SandBase, OpenAI-compatible, and it has served that id since it was announced on December 11, 2026.

1. Create a key in the [console][keys] and export it: `export SANDBASE_API_KEY=sk-sb-...`
2. Save your prompt as `prompt.txt`.
3. Run:

```bash
jq -n --rawfile prompt prompt.txt '{
  model: "openai/gpt-6.3-astra",
  max_tokens: 128000,
  messages: [{role: "user", content: $prompt}]
}' |
curl -sS --max-time 900 https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- > response.json

jq -r '.choices[0].message.content' response.json | sed '/^```/d' > astra.html
jq '.usage' response.json
```

- `max_tokens: 128000`: a single-file scene is a long completion, and scenes here run from a 15-second animation to a 40-second photoreal drive. `sandbase inspect openai/gpt-6.3-astra --json` lists no separate output cap; the model record documents a 1,050,000-token context window.
- `--max-time 900`: a heavy scene can take several minutes, and creators reported runs from 7 minutes to 2 hours 11 minutes. Raise it further if you asked for a Blender render.
- `sed '/^```/d'` removes Markdown fences if the model added them.
- `usage` shows the tokens you were billed for, including any `completion_tokens_details.reasoning_tokens`. Pricing is $8 per million input tokens and $40 per million output tokens; from 272,000 prompt tokens the long-context tier applies, at $16 and $60. Details on the [model page][model].
- Since `max_tokens` is 128,000, most single-page prompts stay well inside the long-context input threshold — but a prompt that pastes reference images or long transcripts as text can cross it.

Open `astra.html` in a browser. If it is blank, open the developer console: the usual causes are a truncated file (raise `max_tokens`) or a resource that did not load (ask for everything inline). If the page runs but the framing is wrong, the fix is usually in the prompt, not the code — see [§3 of the prompt guide](prompt-guide.md#3-direct-the-camera-and-the-light).

### With the SandBase CLI

The same call through the [SandBase CLI](https://www.npmjs.com/package/@sandbaseai/cli), which reads `SANDBASE_API_KEY` as well:

```bash
npx -y @sandbaseai/cli@latest inspect openai/gpt-6.3-astra   # input fields and price, free
jq -n --rawfile prompt prompt.txt '{max_tokens: 128000, messages: [{role: "user", content: $prompt}]}' > input.json
npx -y @sandbaseai/cli@latest run sandbase_openai_gpt_6_3_astra -f input.json --timeout 900 -o result.json
```

`-o result.json` saves the response; the page is in the assistant message, as with the API.

## 4. Turn the page into a video

Most creators screen-record the page. To get the same clip every time, record it headlessly with [`scripts/record.mjs`](../scripts/record.mjs):

```bash
npm i -D playwright@1.56.1
npx playwright install chromium          # or use your installed Chrome: export RECORD_CHANNEL=chrome
node scripts/record.mjs astra.html astra.mp4 15 1920 1080   # 15 seconds at 1080p
```

It opens the page at the size you give, records for that many seconds, and converts to H.264 MP4 with ffmpeg. For a clean result, ask in the prompt for a fixed length and a camera move that does not need a mouse — the two details that separate the finished clips in this collection from the demos ([@UniverseIce][universeice] asked for 15 seconds at 1080p60; [@dkundel][dkundel] asked for 40).

Want sound? Several pages here already generate their own — [@UniverseIce][universeice] notes Astra produced "the music and sound effects" in code. `record.mjs` captures picture only, so if the page plays audio, capture the tab audio alongside it in your editor, not the microphone.

Some videos in this list are not a single API call: [@cfenghub][cfenghub] drove Blender in headless mode from a prompt plus reference images, and [@dkundel][dkundel] ran a six-hour persistent session. In both cases the recording was made from the rendered output, not from a live browser tab.

## Run generated code safely

The HTML is code you haven't read. Opening it from disk is usually fine for a single-file page, but it can still load scripts and make network requests — and a prompt that asks for Blender writes a script that executes on your machine. For anything you don't trust, or to run many pages automatically, use a [SandBase Sandbox][sandbox]: an isolated environment with a time limit and no access to your files or keys.

## Share it

Post your video on X with the prompt and mention GPT-6.3 Astra. To have it added here, [submit it](https://github.com/sandbase-lab/awesome-gpt-6-3-astra/issues/new?template=submit-video.yml); accepted posts go into the Lab collection and show up in this list on the next daily sync.

[lab]: https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[arena]: https://www.sandbase.ai/arena/text?models=openai%2Fgpt-6.3-astra&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[keys]: https://www.sandbase.ai/console/keys?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[model]: https://www.sandbase.ai/model/openai/gpt-6.3-astra?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[sandbox]: https://www.sandbase.ai/landing/sandbox?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[universeice]: https://x.com/UniverseIce/status/2131562578136662109
[dkundel]: https://x.com/dkundel/status/2131537806073684464
[cfenghub]: https://x.com/cfenghub/status/2131588853458755916
