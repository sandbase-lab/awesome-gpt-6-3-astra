# GPT-6.3 Astra 提示词写法：如何为视频提示 Astra

[English](../prompt-guide.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

GPT-6.3 Astra 不直接输出视频。它写代码——通常是一个独立的 HTML 页面，有时是驱动 Blender 之类外部渲染器的脚本——作者再把结果播放并录下来。下面的写法来自创作者随作品公开在 [SandBase Lab 合集][lab] 里的提示词，每条都链接到它的出处。

这个合集很大——写作时有 386 条帖子，其中 14 条附了提示词——但发布初期的帖子更常分享**方法**，而不是完整提示词原文。所以本页只引用帖子里确实写了的东西，包括那些用一句话描述任务、而不是贴出一整段提示词的。本页会随合集增长：每一条带提示词的新帖子都会被并进这里的某条写法。

## 1. 先说要什么交付物

Astra 很愿意把整个渲染器都写出来，所以第一句就决定了它接多少活。这里最清楚的提示词都在开头就定死输出格式：

- [@gabrielchua][gabriel1] 要的是"the coolest visual you can create in a single HTML file"（你能在一个 HTML 文件里做出来的最酷的视觉），并且限定 100 KB 以内——体积上限、文件格式、不用外部素材，一句话说完。
- [@dkundel][dkundel] 描述那段森林驾驶是"a single prompt with GPT-6.3 Astra on Persistent"（在 Persistent 上用 GPT-6.3 Astra 的一条提示词）加 6 小时预算，帖子里还写着"the entire renderer is built from scratch"（整个渲染器都是从零写的）。
- 三个词也能用，前提是格式显而易见："Shock me in 3D and Animation without imagegen"（在 3D 和动画上震撼我，不要用图像生成）（[@kdnbmb][kdnbmb]）。后半句 `without imagegen` 是真的在起作用——它逼模型用代码画，而不是描述一张图。

开放式要求也行，但要写清交付物是什么。"Shock me" 之所以产出 3D 动画，是因为作者点明了媒介；同样的话去掉"in 3D"，出来的会是别的东西。

## 2. 把时长、帧率、分辨率写成数字

时间交给模型自己决定时，视频提示词会安静地失败：你会拿到一段长度未知的循环，或者一个只渲染出一帧好看画面的页面。拿到成片的帖子都写明了数字：

- "15-second animation"、"1080p. 60fps. 900 frames"（[@UniverseIce][universeice]）——算术对得上（15 × 60 = 900），作者显然核对过。
- "a 40 second clip of driving through a sparse forest"（一段 40 秒、穿过稀疏森林的驾驶片段）（[@dkundel][dkundel]）。
- "a 30-second 3D drone fly-through video"（一段 30 秒的 3D 无人机穿越视频）（[@cfenghub][cfenghub]）。

把这些写在第一段，不要放在最后。时长还给了 `scripts/record.mjs` 一个可以对齐的目标（见[教程](tutorial.md#4-把页面录成视频)）。

## 3. 交代镜头怎么走、光从哪里来

成片看起来像电影、还是像技术演示，差别几乎都在镜头和光照的描述上。有两条帖子写得最具体：

- "shot from the inside of a car from the POV of the driver. The sun is low at sunset from the left side. The scene should be photorealistic and cinematic with proper reflects and light artif[acts]"（从车内、以驾驶员视角拍摄。夕阳低悬，从左侧照进来。场景要写实、有电影感，有正确的反射和光效）（[@dkundel][dkundel]）——位置、时间、光的方向、质感词，顺序就是这个顺序。
- "从云海雪山、丁达尔光森林、一路俯冲穿过海上岩拱、钻进霓虹不夜城"（[@cfenghub][cfenghub]）——这是一份分镜清单，而不是一个机位。

两条都写明了光从哪里来。这恰好是这里其他大多数提示词漏掉的一个细节，而加它不花任何成本。

## 4. 在同一条提示词里要声音

好几位创作者没换工具就拿到了声音，而且提到这点的都说得很明确：

- "It generated everything using pure code, even the music and sound effects"（它全部用纯代码生成，连音乐和音效都是）（[@UniverseIce][universeice]）。
- "It also has pretty nice soundeffects"（它的音效还挺不错）（[@kdnbmb][kdnbmb]）——语气是意外，说明作者并没有专门要求。
- 最直白的一个："In LilyPond, write a fugue for organ in the style of Bach."（用 LilyPond 写一首巴赫风格的管风琴赋格），外加 "Extra High effort"（[@aug5thmusic][aug5thmusic]）——音乐本身就是要交付的东西，不是配乐。

想要声音，就说清是配乐、环境声，还是卡在动作点上的音效。不想要也说出来——无声页面录起来更干净，剪辑也更省事。

## 5. 给它一个要搭建的系统，而不是一张要描述的图

面对"零件之间必须协同工作"的题材，Astra 表现更好。法拉利那条帖子把这个写法说得最清楚——提示词只有一句，而且是一道**组装**指令：

- "Ferrari 458 Italia'nın V8 motorunu inşa ederek başla"（从搭建法拉利 458 Italia 的 V8 发动机开始）（[@Melothemyth777][melothem]，土耳其语，译文为我们所做）。
- "ガチャ演出作って"（做个抽卡演出）（[@gigabit_million][gigabit]）——帖子里的成品还链到一个可以玩的街机页面，说明这段演出必须是一个能真正跑起来的状态机。
- "研究参考图，用无头模式调用 Blender 写代码做一段 30 秒 3D 无人机穿越的视频"（[@cfenghub][cfenghub]）——场景图加上一条相机轨迹。

有结构的东西——一台发动机、一个游戏状态、一个关卡——给了模型一个"做对或做错"的标准，这也正是产出值得录下来的原因。

## 6. 场景重的时候，把渲染交给外部引擎

合集里出现两条路线，选哪条比任何措辞技巧都重要：

- **纯浏览器代码。** 一个 HTML 文件，Three.js、Canvas 或原生 WebGL，不带素材（[@gabrielchua][gabriel1]、[@kdnbmb][kdnbmb]）。好在分享，好在录制，而且整个东西就是一个你能读的文件。
- **真正的渲染器，无头驱动。** [@cfenghub][cfenghub] 让它根据提示词加参考图，以无头模式调用 Blender；帖子的重点在于镜头和打光始终在代码掌控中——"不抽风、不崩坏"。[@dkundel][dkundel] 走的是另一个极端：6 小时的持久会话，渲染器从零写起。

如果场景需要全局光照、真实几何体或长镜头运动，就点名 Blender，并接受更长的运行时间；如果要一秒内从链接打开，就留在一个 HTML 文件里，接受风格化的画面。

## 7. 按真实耗时做预算，再核对算术

这个合集里的运行从几分钟到接近一整天都有，而且没有一位作者报了具体金额——所以先按时间规划：

- 900 帧 1080p60 的免疫细胞动画用了 7 分 22 秒，作者说这只用掉"less than 1% of my quota"（不到我配额 1%）（[@UniverseIce][universeice]）。
- Blender 穿越镜头 20 分钟（[@cfenghub][cfenghub]）；发布片 26 分钟，提示词只有一句"Create a launch video for @higgsfield_ai. Make no mistakes."（[@baran__robin][baran]）。
- 法拉利发动机 2 小时 11 分（[@Melothemyth777][melothem]）；森林驾驶是 6 小时的预算（[@dkundel][dkundel]）。

按每百万输出 token $40 的标价（[模型页][model]），一次写出 3 万 token 的运行光输出就是 $1.20；提示词超过 272,000 token 后按长上下文档的每百万 $60 计费。40 秒的多遍场景比 15 秒的贵得多，所以先定时长，再定预算。

## 可以直接用的提示词

```text
把 [主题] 做成一个从磁盘直接打开就能跑的独立 HTML 文件，不要构建步骤。

时长：[15] 秒，[60] fps，[1080]p。干净地循环，或停在最后一帧。
画面：[风格，例如写实 / low-poly / 霓虹]，[氛围]。光从[方向]来，时间是[时刻]。
镜头：[一个连贯的运动，例如从驾驶座向前推进]，然后[停住 / 切]。
声音：[环境铺底 + 卡在动作点上的音效，或：静音]。
规则：[必须遵守的数字——零件数、齿轮比、镜头速度、每拍秒数]。

技术：
- 全部内联：不要外部字体、图片、模型文件或音频。贴图和声音都用代码生成。
- 铺满视口、不出现滚动条、笔记本上 60 fps。
- 完成前自检：页面加载零 console 错误，动画能跑到底。
- 只返回完整的 HTML，从 <!DOCTYPE html> 到 </html>，不要省略。
```

需要真正渲染器的场景，把第一行换成：`写一个以无头模式驱动 Blender 渲染 [场景] 的 Python 脚本，并运行它。`——这正是 [@cfenghub][cfenghub] 走的路。

可以到 [Lab 文本竞技场][arena] 里，把这段同时跑在 Astra 和其他模型上对比；用 API 的方式见[教程](tutorial.md)。

## 参数设置

- **输出预算。** README 里的 curl 示例给的是 128000 个输出 token。长单文件场景和多遍 Blender 脚本都会产出很长的补全；额度给小了，你拿到被截断的文件，而且照样计费。
- **一次生成 vs. 迭代。** 这里发布初期的作品大多是一次生成，包括最出彩的那几件（[@dkundel][dkundel]、[@UniverseIce][universeice]）。需要迭代时，循环发生在长时间的 harness 会话里，成本随时钟上涨，而不会下降。
- **推理强度。** [@aug5thmusic][aug5thmusic] 的赋格用了 "Extra High effort"，[@gabrielchua][gabriel2] 的 100 KB 视觉也用 Extra High；而跑得最快、效果又出来的，往往是那些短小、约束明确的提示词。

---

引文均为短摘录并注明作者，完整帖子与视频请点链接。土耳其语、中文、日文原文的翻译为我们所做。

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
