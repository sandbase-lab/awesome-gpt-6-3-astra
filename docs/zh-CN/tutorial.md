# GPT-6.3 Astra 教程：从提示词到视频

[English](../tutorial.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

四步把提示词变成 MP4。Astra 写网页——或者写一个渲染网页的脚本——你来播放并录制。

## 1. 从喜欢的视频开始

在[合集](../../README.zh-CN.md)里点任意标题，进入它在 [SandBase Lab][lab] 的页面：视频、原帖，以及作者公开的提示词（如果有）。点 **复刻**，Lab 会打开文本竞技场，自动填好帖子内容并选中 GPT-6.3 Astra。登录后运行，就能拿到代码，并带实时预览。

作者没有公开提示词？照[提示词写法](prompt-guide.md)自己写一条，里面有填空模板。

## 2. 用同一个提示词对比模型

在[文本竞技场][arena]里，在 Astra 旁边再加一两个模型（例如 `anthropic/claude-opus-5.5`、`google/gemini-4-argon` 或 `deepseek/deepseek-v4.1-flash`），跑一次。所有模型拿到同样的文字，每个结果都显示花费和耗时。这个合集里有相当一部分就是这样产出的——386 条帖子中有 55 条标为*测试对比*——这也是在你自己任务上验证[对比页](model-comparison.md)结论的最快方式。

## 3. 或者直接调用 API

GPT-6.3 Astra 在 SandBase 上的模型 ID 是 `openai/gpt-6.3-astra`，兼容 OpenAI，自 2026 年 12 月 11 日发布起就是这个 ID。

1. 在[控制台][keys]创建 Key 并导出：`export SANDBASE_API_KEY=sk-sb-...`
2. 把提示词保存为 `prompt.txt`。
3. 运行：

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

- `max_tokens: 128000`：单文件场景的补全很长，这里的作品从 15 秒动画到 40 秒写实驾驶都有。`sandbase inspect openai/gpt-6.3-astra --json` 没有列出单独的输出上限；模型记录写明上下文窗口为 1,050,000 token。
- `--max-time 900`：重场景要跑好几分钟，作者报告的运行时间从 7 分钟到 2 小时 11 分。要求 Blender 渲染的话，再往上加。
- `sed '/^```/d'` 去掉模型可能加上的 Markdown 代码围栏。
- `usage` 显示计费的 token，包括可能出现的 `completion_tokens_details.reasoning_tokens`。价格是每百万输入 token $8、每百万输出 token $40；提示词达到 272,000 token 后适用长上下文档，为 $16 和 $60。详见[模型页][model]。
- 因为 `max_tokens` 给的是 128000，多数单页提示词离长上下文阈值还很远——但如果把参考图或长对话以文本形式贴进提示词，就可能越过去。

用浏览器打开 `astra.html`。如果一片空白，打开开发者工具：常见原因是被截断的文件（加大 `max_tokens`）或某个资源没加载（要求所有资源内联）。如果页面能跑但构图不对，要改的通常是提示词而不是代码——见[提示词写法 §3](prompt-guide.md#3-交代镜头怎么走光从哪里来)。

### 用 SandBase CLI

同一个调用也可以走 [SandBase CLI](https://www.npmjs.com/package/@sandbaseai/cli)，它同样读取 `SANDBASE_API_KEY`：

```bash
npx -y @sandbaseai/cli@latest inspect openai/gpt-6.3-astra   # 输入字段和价格，免费
jq -n --rawfile prompt prompt.txt '{max_tokens: 128000, messages: [{role: "user", content: $prompt}]}' > input.json
npx -y @sandbaseai/cli@latest run sandbase_openai_gpt_6_3_astra -f input.json --timeout 900 -o result.json
```

`-o result.json` 保存响应；页面在 assistant 消息里，和 API 一样。

## 4. 把页面录成视频

大多数作者是直接录屏。想每次得到一样的片段，可以用 [`scripts/record.mjs`](../../scripts/record.mjs) 无头录制：

```bash
npm i -D playwright@1.56.1
npx playwright install chromium          # 或使用本机 Chrome：export RECORD_CHANNEL=chrome
node scripts/record.mjs astra.html astra.mp4 15 1920 1080   # 15 秒，1080p
```

它按你给的尺寸打开页面，录指定秒数，再用 ffmpeg 转成 H.264 MP4。想要干净的效果，就在提示词里写死时长，并要求一个不依赖鼠标的镜头运动——这两点正是本合集里的成片和技术演示的分界（[@UniverseIce][universeice] 要的是 15 秒 1080p60；[@dkundel][dkundel] 要的是 40 秒）。

想要声音？这里不少页面自己就带声音——[@UniverseIce][universeice] 提到 Astra 用代码生成了"the music and sound effects"。`record.mjs` 只录画面，如果页面本身出声，请在剪辑时同时捕获标签页音频，而不是麦克风。

这个列表里有些视频并非一次 API 调用的产物：[@cfenghub][cfenghub] 根据提示词加参考图驱动无头 Blender，[@dkundel][dkundel] 跑了 6 小时的持久会话。这两种情况下，录制都是从渲染结果来的，而不是从一个活着的浏览器标签页。

## 安全运行生成的代码

这段 HTML 是你没读过的代码。单文件页面从本地打开通常没问题，但它仍然可以加载脚本、发起网络请求——而要求 Blender 的提示词，写出来的是一个会在你机器上执行的脚本。对于不完全信任的内容，或者要批量运行很多页面，请使用 [SandBase Sandbox][sandbox]：一个有时限、接触不到你的文件和 Key 的隔离环境。

## 分享

把视频发到 X，附上提示词并 @ GPT-6.3 Astra。想被收录，就[提交给我们](https://github.com/sandbase-lab/awesome-gpt-6-3-astra/issues/new?template=submit-video.yml)；通过后会先进入 Lab 合集，下一次每日同步时出现在本列表。

[lab]: https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[arena]: https://www.sandbase.ai/arena/text?models=openai%2Fgpt-6.3-astra&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[keys]: https://www.sandbase.ai/console/keys?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[model]: https://www.sandbase.ai/model/openai/gpt-6.3-astra?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[sandbox]: https://www.sandbase.ai/landing/sandbox?utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra
[universeice]: https://x.com/UniverseIce/status/2131562578136662109
[dkundel]: https://x.com/dkundel/status/2131537806073684464
[cfenghub]: https://x.com/cfenghub/status/2131588853458755916
