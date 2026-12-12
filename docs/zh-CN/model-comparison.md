# GPT-6.3 Astra 对比 Claude Opus 5.5、Gemini 4 Argon 和 DeepSeek V4.1 Flash 1017

[English](../model-comparison.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

两类证据，分开呈现：

1. **我们测到的。** Lab [Evals 榜单][evals] 展示 Artificial Analysis 的数据；Lab [Pelican Test][pelican] 用同一份固定提示词跑每个模型并给结果打分。样本不大，但所有人的条件一致。
2. **创作者报告的。** 发在 X 上的同提示词对比，附他们自己的提示词、耗时和设置。有参考价值，但我们没有验证。

GPT-6.3 Astra 于 2026 年 12 月 11 日发布。这个日期决定了怎么读本页：**两个实测榜单上都还没有它的行**，所以下面每一个实测数字说的都是本列表之外的另一个版本。

## 我们测到的：Lab Evals 榜单

**五个语言模型榜单上都没有 GPT-6.3 Astra 这一行。** 榜单读取的是 2026-10-19 的 Artificial Analysis 快照（705 个模型），比 Astra 发布早了将近两个月，所以本页没有任何数字能把它和前沿模型排在一起。这个快照能提供的，是它将被拿去对比的那条前沿线，以及 OpenAI 的上一代——目前最接近的实测参照：

| 模型（榜单上的行） | [智能指数][b-intel] | [编码][b-coding] | [智能体][b-agentic] | [输出速度][b-speed] | [单任务成本][b-cost] |
|---|---|---|---|---|---|
| **GPT-6.3 Astra** | **不在榜上** | — | — | — | — |
| GPT-6.1 Sol（Max，上一代） | 51.8（695 中第 13） | — | — | 60 tok/s（371 中第 281） | $0.724（190 中第 112） |
| Claude Opus 5.5 (Max) | 57.6（第 1） | 不在榜上 | 不在榜上 | 98 tok/s（第 187） | $5.98（第 188） |
| Gemini 4 Argon (High) | 52.6（第 9） | — | — | 不在榜上 | $1.99（第 158） |
| DeepSeek V4.1 Flash 1017 (Max) | 45.1（第 36） | — | — | 230 tok/s（第 33） | $0.262（第 74） |
| GLM-5.3 (Max) | 44.8（第 38） | 74.8（第 29） | 53.1（第 8） | 95 tok/s（第 194） | $2.01（第 160） |
| Kimi K3 (Max) | 43.6（第 45） | 76.2（第 20） | 50.0（第 22） | 42 tok/s（第 337） | $2.00（第 159） |
| Claude Haiku 5.5 (Max) | 43.4（第 46） | — | — | 232 tok/s（第 31） | $0.213（第 67） |

这说明什么、不说明什么：

- **不能说明 Astra 的分数。** 在这个快照上，GPT-6.1 Sol 的智能指数比 Claude Opus 5.5 低 5.8 分；它是 Astra 将要取代的那一行，而不是 Astra 会继承的那一行。在 Artificial Analysis 测到新模型之前，X 上任何"打赢"上面某个模型的说法，都只是某位创作者的单次运行。
- **相对这张表里便宜的一端，Astra 的标价很高。** 每百万输入 token $8、每百万输出 token $40（[模型页][model]），一次写出 3 万 token 的运行光输出就是 $1.20。DeepSeek V4.1 Flash 1017 在榜上的 $0.262 是另一个口径——整个任务，而不是 token 数——两者不能直接比，但它们给出的预期方向相反。
- **大多数模型没有编码或智能体行。** 这张表里只有 GLM-5.3 和 Kimi K3 有编码行，所以本合集里智能体类的说法只能是创作者自己跑的，而不是实测。

## 我们测到的：Lab Pelican Test

[Pelican Test][pelican] 让每个模型画一只骑自行车的鹈鹕，一次静态、一次动画（轮子转、腿蹬踏板，只用 CSS/SMIL）。页面渲染成 PNG，由一个 LLM 裁判按四个问题打 0–5 分：能认出是鹈鹕、真的在骑、自行车结构成立、好看。成本是 SandBase 上的实际计费金额。

**Pelican 榜单上同样没有 GPT-6.3 Astra 这一行。** 2026-10-20 读取的榜单（22 个模型、128 条结果）早于发布，下面是对手的数据，仅作参照：

| 排名 | 模型 | 结果数 | 得分 | 成功渲染 | 动画有效 | 平均成本 |
|---|---|---|---|---|---|---|
| 1 | openai/gpt-6.1-sol | 6 | 3.79 | 100% | 100% | $0.026 |
| 2 | google/gemini-4-argon | 4 | 3.75 | 100% | 100% | $0.150 |
| 4 | anthropic/claude-opus-5.5 | 6 | 3.46 | 100% | 100% | $0.223 |
| 5 | deepseek/deepseek-v4.1-flash | 6 | 3.44 | 100% | 100% | $0.017 |
| 6 | anthropic/claude-haiku-5.5 | — | 3.25 | 100% | 100% | — |
| 6 | openai/gpt-6-luna | 2 | 3.25 | 100% | 100% | $0.006 |
| 9 | moonshotai/kimi-k3 | — | 3.21 | — | — | — |

这说明什么：

- **OpenAI 上一代的门槛既高又便宜。** GPT-6.1 Sol 以 3.79 分、每张 $0.026 领先；这正是 Astra 一上线就会被拿去比的东西，而目前还说不清它能不能过这一关。
- **这个测试偏爱短小、自成一体的 SVG。** 它对本合集里的长 HTML 页面和 Blender 脚本是偏弱的代理指标，而 Astra 在这里恰恰被大量用于这类工作。把这个榜当成下限，而不是判决。
- **自己跑一次。** [提交一次][pelican-run] 就多一行；跑上几次，就足够给它一个诚实的位置。

## 创作者报告的

发在 X 上的同提示词对比和单项运行。数字按创作者自述，设置各不相同：有人跑的是持久 harness 会话，有人只调了一次 API，至少有一位驱动了 Blender。

**本合集里没有一条帖子报了具体金额。** 作者报的是真实耗时，另有一例报了配额占比。所以下表没有价格列——这是证据的现状，不是遗漏。

| 创作者 | 任务 | Astra | 对手 / 基线 | 创作者结论 |
|---|---|---|---|---|
| [@0xRhinoX][rhino] | "melt 200 gummy bears into one giant bear and bring it to life"（把 200 只小熊软糖融成一只巨熊并让它活过来），两边同一提示词 | 那只熊"smiles and winks at you"（会对你微笑眨眼） | Claude Fable 5.2："has no eyes lol"（没有眼睛，笑死） | 更喜欢 Astra 的结果；称这个模型"unreal" |
| [@agi_aibusi][agi] | 同一棵树，两条渲染路径 | C++ 渲染 | Three.js 渲染 | 认为 C++"能更精细地表达"，但更惊讶于成本："マジで全然トークン減らない"（token 真的完全不减） |
| [@Melothemyth777][melothem] | "Start by building the V8 engine of the Ferrari 458 Italia"（从搭建法拉利 458 的 V8 发动机开始） | 2 小时 11 分，带声音 | — | "Tek kelime ile olay sesli izleyin"（总之，请开着声音看） |
| [@dkundel][dkundel] | 40 秒森林驾驶，驾驶员视角，夕阳从左照入 | 单条提示词、持久会话、6 小时预算 | — | 特别指出整个渲染器是从零写的 |
| [@UniverseIce][universeice] | 一句话需求：15 秒免疫细胞吞噬细菌 | 1080p60、900 帧、7 分 22 秒、"less than 1% of my quota"、代码生成的音乐和音效 | — | "absolutely insane" |
| [@cfenghub][cfenghub] | 参考图 + "研究它们，无头调用 Blender，30 秒无人机穿越" | 20 分钟 | 反过来问：还需要视频模型吗 | 镜头和打光始终在代码掌控中："不抽风、不崩坏" |
| [@baran__robin][baran] | "Create a launch video for @higgsfield_ai. Make no mistakes." | 26 分钟 | — | 作为速度结果发出 |
| [@kdnbmb][kdnbmb] | "Shock me in 3D and Animation without imagegen" | 交出一段带音效的 3D 动画 | — | "Fire release"；强调除此之外没给任何指令 |
| [@gabrielchua][gabriel1] | "the coolest visual you can create in a single HTML file"，100 KB 以内 | 一次生成 | — | 当作 hello world 发出 |
| [@gigabit_million][gigabit] | "ガチャ演出作って"（做个抽卡演出） | 帖子里链出可玩的成品 | — | 对水准表示意外 |
| [@aug5thmusic][aug5thmusic] | "In LilyPond, write a fugue for organ in the style of Bach."（Extra High effort） | 一首带谱的赋格，并回放出来 | — | 发出音频 |
| [@birdabo][birdabo] | "mega swarm until the local pond is dry"，iPhone 视角的写实城市，带声音设计 | 带声音设计的写实城市片段 | — | "i have no words…" |
| [@leonyann777][leonyann] | 一句 prompt：做一支高级感强且唯美的杭州市宣传片视频 | 一支城市宣传片 | — | 直接发出模型产出 |
| [@gabrielchua][gabriel2] | "create the coolest visual you can create in a single HTML file"，100 KB 以内 | 一件粒子作品 | — | 第二次跑，同样的约束，不同结果 |
| [@kdnbmb][kdnbmb] | 3D + 动画，不用图像生成 | 见上 | — | 还在继续测 |

两类来源合起来，诚实地说：

- **唯一大家都有共识的数字是时间，而区间很宽。** 成片从 7 分钟到 2 小时 11 分，最长那条背后是 6 小时预算。本合集里的任何内容都不足以支撑关于 tok/s 或单条视频成本的结论。
- **效果评价热情但都只有一次。** 上面每一条正面结论都来自一条提示词、一次运行，而且通常在发布后几小时内发出——包括那场糖果小熊对比，它只是对一个对手的一次比较。
- **真正有意思的分歧在渲染路径，而不是模型。** [@agi_aibusi][agi] 发现同一镜头下 C++ 输出比 Three.js 更精细；[@cfenghub][cfenghub] 更进一步，让它驱动 Blender。两者都指向同一件事：Astra 的优势出现在那些需要代码把整个场景撑住的任务上，而这是任何榜单都测不到的。

## 重跑一次再相信对比

设置一变结果就变。推理强度、harness、是否允许图像、渲染路径，这些对产出的影响都比换模型大。自己跑一遍：把提示词粘到 [Lab 文本竞技场][arena]，选两三个模型；或者按[教程](tutorial.md)用 API。

## 更多实测

- [Lab Evals 榜单][evals]——Artificial Analysis 数据，2026-10-19 快照。搜 "Astra" 就能亲眼看到它不在榜上；记得回来看，榜单会刷新，本页不会。
- [Lab Pelican Test][pelican]——同一提示词、同一评分方式，画作直接展示。
- [SandBase Lab 上的全部 AI 视频合集][collections]——其他模型的同类列表，包括 [DeepSeek V4.1 Flash 1017][ds-repo] 和 [Gemini 4 Argon][gemini-repo]。

---

Lab 数据：[Evals 榜单][evals]（Artificial Analysis，2026-10-19 快照）与 [Pelican Test][pelican]（2026-10-20 读取）；两者都早于 GPT-6.3 Astra，均无它的行。创作者数据：他们本人的帖子，已附链接，未经我们独立验证。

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
