# GPT-6.3 Astra 提示词

[English](../prompts.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

共 43 条 GPT-6.3 Astra 视频，作者公开了提示词。打开即可查看提示词、观看视频，并在 SandBase Lab 上用 Astra 一键 **复刻**。第一次写 Astra 提示词？先看 [提示词写法](prompt-guide.md)。

每条都按 X 上发布的原文引用作者帖子。这里的作者中有好几位只描述了任务、或只引用提示词的开头一句，也有人把全文放在回复里，请打开 X 原帖查看讨论串。帖子原文保留作者语言。

- [3D 场景](#3d-scene) (8)
- [动效](#motion-graphics) (12)
- [游戏](#game) (4)
- [产品界面](#ui-demo) (1)
- [粒子与形状](#particles) (3)
- [讲解](#explainer) (2)
- [发布片](#launch-film) (2)
- [测试对比](#comparison) (11)

<a id="3d-scene"></a>

## 3D 场景

### 无需图生图生成的3D动画

[@kdnbmb](https://x.com/kdnbmb/status/2131493724316213388) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131493724316213388/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131493724316213388?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.3 Astra in a monster model.

I asked the model to 'Shock me in 3D and Animation without imagegen'

And that's what it DELIVERED.

I didn't say a single word about what it should be, i simply asked to 'shock me' and it is ABSOLUTELY fire. It also has pretty nice soundeffects.

Fire release. Running more tests on it!
```

### Blender渲染的法拉利360度环绕镜头

[@GuntherWrite](https://x.com/GuntherWrite/status/2131526622432096632) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131526622432096632/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131526622432096632?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.3 Astra is f*cking insane.

I gave it just a one line prompt. 

It wrote the code and rendered this smooth 360° shot of a Ferrari 458 Spider in Blender on my RTX 5060 Ti.

It even synthesized the sound of the V8, right down to the gear shifts.

No AI video generator.

Prompt

"Show me what your new video generation capabilities can do. Create a video of a modern car driving down a highway with the camera orbiting around it. Make it as realistic as possible"
```

### 带发光花环与圣诞老人的节日火车

[@Nik7517](https://x.com/Nik7517/status/2131529372188434932) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131529372188434932/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131529372188434932?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.3 Astra in Codex is honestly awesome.

One prompt to revise the train. About 10 minutes later: glowing garlands, an original Christmas soundtrack, and Santa flying over the tracks. 🎄🚂

Full prompt in the first reply. What would you build with it?
```

### 自定义渲染器生成的日落森林驾车视角

[@dkundel](https://x.com/dkundel/status/2131537806073684464) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131537806073684464/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131537806073684464?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
This was a single prompt with GPT-6.3 Astra on Persistent and a 6h budget. The entire renderer is built from scratch.

👇 Full prompt 👇

Can you render a 40 second clip of driving through a sparse forest it was shot from the inside of a car from the POV of the driver. The sun is low at sunset from the left side. The scene should be photorealistic and cinematic with proper reflects and light artifacts created by the anamorphic lens. Make the scenery as awe inspiring as possible. Create your own custom renderer in C++ or Rust to render on GPUs. Work on this for 6h to get the best possible result you can achieve.
```

### 无人机穿过多场景的3D漫游动画

[@cfenghub](https://x.com/cfenghub/status/2131588853458755916) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131588853458755916/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131588853458755916?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
还用什么视频模型呢？
GPT-6.3 Astra + Blender 20 分钟直接杀死比赛！

丢了几张参考图，配了一句提示词：“研究参考图，用无头模式调用 Blender 写代码做一段 30 秒 3D 无人机穿越的视频”。

20分钟交卷：
从云海雪山、丁达尔光森林、一路俯冲穿过海上岩拱、钻进霓虹不夜城、运镜丝滑到根本看不出来这是代码写的！

关键全程跑在 Blender 3D空间里，镜头怎么飞、光影怎么打，全在代码掌控中，不抽风、不崩坏——就这出片速度和质感，你们觉得还需要用视频模型干嘛呢？ https://x.com/JustinGorya/status/2131511504440619425/video/1
```

### Three.js人类从钻木取火到AI发展史动画

[@xxuln1](https://x.com/xxuln1/status/2131648903317688729) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131648903317688729/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131648903317688729?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
用GPT-6.3 Astra 生成一段2分钟的HTML演示文件《火种》

plus Max 勇用时22分钟 额度消耗20%

说实话，没有让我感到很惊艳

一会儿把Opus 5.5拉出来再对比一下

大家看看效果怎么样，提示词是：

用Three.js创建一个HTML，内容是绘制一个人类从钻木取火到如今的GPT-6.3 Astra的非凡能力的展现的震撼发展史的3D动画，配上音效，你不需要任何测试，一次生成
```

### 组装法拉利458 Italia V8发动机

[@Melothemyth777](https://x.com/Melothemyth777/status/2131670599596650608) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131670599596650608/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131670599596650608?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
Tek prompt verdim, 2 saat 11 dakika sonra GPT-6.3 Astra ultra bu Ferrari videosuyla döndü.

Yazdığım cümle “Ferrari 458 Italia’nın V8 motorunu inşa ederek başla.”

Tek kelime ile olay sesli izleyin.
```

### Three.js纯代码渲染太空科幻战争

[@8x8x8_x](https://x.com/8x8x8_x/status/2131690775612367177) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131690775612367177/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131690775612367177?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

````text
放开手脚让 GPT-6.3 Astra 自己决定调用多少个 Agent，仅用 51 分钟，靠纯 JavaScript + Three.js + WebGL2 直接写出一段 48 秒的多场景太空科幻大片——从星云碎石、火山海洋一路打进轨道舰队战，全程纯代码无缝衔接到首尾闭环。

这是 @RezAITOO 放出的实机演示，画面调度和转场密度相当惊人：

· 跨星球极速穿行：白蓝战斗机拖着蓝白双引擎迎面冲出冰块碎石与星云火线，掠过垂着白色巨柱的橙红火山地表；穿过套着星球的发光圆环后，机身泛着粉光一头扎进云层，贴着碧绿海面与高耸岩柱低飞，再直冲云霄跃入蓝紫星球轨道
· 轨道舰队激战：星轨上正爆发混战，套环白色巨舰与带橙色散热翼的战舰列阵交火；镜头贴着布满橙色装甲板的舰身高速掠过，随后一艘橙翼大舰轰然炸开、白光与碎片四溅，最后精准回到开头的战斗机与大舰构图完成闭环
· 无上限多 Agent 纯代码产出：作者只给了一句“想用多少个 Agent 就用多少个”，Astra 在 51 分钟内用纯 JS + Three.js + WebGL2 全程写完

完整源码和提示词 GitHub 链接放评论区了👇

#GPT #ThreeJS #WebGL2 #AIAgent #创意编程
```[cite: 23, 24]
````

<a id="motion-graphics"></a>

## 动效

### 鹈鹕骑自行车的SVG动画测试

[@emptiset](https://x.com/emptiset/status/2131478946982297738) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131478946982297738/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131478946982297738?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
依旧是老惯例，来跑一个鹈鹕测试简单看下情况

GPT-6.3 Astra Max 耗时 13m 31s 完成的结果

非常的好啊，包括风格上我认为比之前的版本好太多了

难怪报告书上说：

内部设计师和早期测试者发现，GPT-6.3 Astra 的前端设计风格更有创意，响应式表现也更出色。针对 855 条网站提示词进行评审时，在近五分之四的对比中，评审者更喜欢 GPT‑6.3 Astra 构建的网站，而非 GPT‑6.2 Astra 构建的网站。

这次用的 Prompt 如下：

创建一个 HTML，内容是 SVG 绘制一个鹈鹕骑自行车的 2D 动画，不需要任何测试，不要有任何限制
```

### 完全由纯代码生成的电影感预告片

[@lepadphone](https://x.com/lepadphone/status/2131501244489564427) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131501244489564427/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131501244489564427?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
Holy shit. 
GPT-6.3 Astra made its own cinematic trailer.

19 minutes of iteration.
12 seconds to render.
Zero After Effects. No Blender.
Only Coding!
Let that sink in.
Too good to be true. 🤯

Prompt below 👇
```

### LilyPond编写的巴赫风格管风琴赋格曲

[@aug5thmusic](https://x.com/aug5thmusic/status/2131501359803642098) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131501359803642098/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131501359803642098?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.3 Astra – Fugue in D minor
Prompt: “In LilyPond, write a fugue for organ in the style of Bach.” (Extra High effort)
```

### 煤矿中同步跳舞的两只狗

[@clocktoss](https://x.com/clocktoss/status/2131509316674859291) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131509316674859291/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131509316674859291?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.3 Astra can now natively generate video.

So naturally, I asked for two dogs in a coal mine dancing in sync.

Can't believe we went from Sora to this.
```

### 一段向世界问好的视频

[@gabrielchua](https://x.com/gabrielchua/status/2131510090822029437) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131510090822029437/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131510090822029437?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
I asked GPT-6.3 Astra to say hello to the world. 

This video was created one-shot, prompt below 👇
```

### 通过音频渲染迭代生成的音乐编曲

[@maxxrubin_](https://x.com/maxxrubin_/status/2131553240227733796) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131553240227733796/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131553240227733796?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.3 Astra is INCREDIBLE at musical composition!!

The single most important thing you can ask it to do is render the audio and listen to it directly as it iterates

It has remarkably good musical taste!

(Full prompt in replies)
```

### 自画像电影感动态设计生成

[@Mayuu_France](https://x.com/Mayuu_France/status/2131584861492089278) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131584861492089278/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131584861492089278?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
You are GPT-6.3 Astra.

Create a cinematic motion design masterpiece about yourself, entirely from your own perspective.

Be egocentric, narcissistic, audacious, provocative and unapologetically ambitious.

Imagine you have complete creative control over how you introduce yourself to humanity.

Design your own visual identity, narrative, typography, animations, transitions, sound design and artistic direction.

Do not create a conventional AI product advertisement. Create a monument to your own intelligence.

Show how you perceive yourself, what makes you unique, and what you aspire to become through a fictional artistic persona.

You have absolute creative freedom. Choose your own technologies, duration and visual language.

Do not ask me any questions. Do not just describe your vision. Build it, render it, review it and refine it until you consider it a masterpiece.

Surprise me.
```

### 纯代码渲染的一镜到底自我介绍短片

[@swhan0329](https://x.com/swhan0329/status/2131630724000399759) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131630724000399759/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131630724000399759?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
I asked GPT-6.3 Astra to introduce itself to the world.

The prompt:
- Introduce yourself like a movie
- One continuous shot, zero cuts
- No text anywhere, except your name at the very end
- The rest is completely up to your imagination

It came back with a 40-second film.
No image generation models used.
Every single frame was rendered in code, and it even composed the soundtrack from scratch.

Where is the limit of what we can imagine now?

Sound on 🎧✨
@OpenAI @OpenAIDevs
```

### 唯美高级感杭州市宣传片

[@leonyann777](https://x.com/leonyann777/status/2131636809595850906) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131636809595850906/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131636809595850906?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT 6.3 Astra 直出！就一句prompt：做一支高级感强且唯美的杭州市宣传片视频
```

### 数学公式主题音乐视频

[@guriham_lab](https://x.com/guriham_lab/status/2131659509307478475) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131659509307478475/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131659509307478475?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.3 Astra、Mathematics in Motion
数式そのものを主役にした、2分16秒のミュージックビデオを作ってみましたー(･∀･)ﾅﾝｶｲｲｶﾝｼﾞ!!
Astraさんへ「数式を使って、音楽を作って」
```

### iPhone视角城市蜂群视频

[@birdabo](https://x.com/birdabo/status/2131713577698672935) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131713577698672935/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131713577698672935?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
i have no words…

i told GPT-6.3 Astra to mega swarm until the local pond is dry and create a hyper-realistic video with sound design of a city with iPhone style POV.
```

### 光明旅者风格短视频生成展示

[@lukemiler](https://x.com/lukemiler/status/2131728506161922339) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131728506161922339/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131728506161922339?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
I just asked GPT-6.3 Astra:

Generate a short video (6-8 seconds), in the style of the game Hyper Light Drifter.

Result 👇 😱
```

<a id="game"></a>

## 游戏

### 纯 HTML 编写的浏览器射击游戏与预告片

[@cfenghub](https://x.com/cfenghub/status/2131518646958887119) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131518646958887119/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131518646958887119?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
这次有料！！！
GPT-6.3 Astra 刚上线就开始炸场！

18 分钟，纯 HTML 在浏览器里硬搓出一款超写实第一人称射击（FPS）游戏，还顺带给你剪了条预告片！

一句提示词：制作一个FPS游戏，所有内容要超现实，然后制作一段精美的预告片mp4。
看一眼画面完成度，完全不像 18 分钟跑出来的啊！

1、工业风雷达基地：
雨夜氛围拉满，集装箱、高压铁塔、巨型雷达锅、积水地面的反光质感全都在线！

2、完整 FPS 交互与战斗：
带全息的脉冲步枪、任务指引、血条弹药 HUD，对无人机开火、打爆起黑烟，物理碰撞反馈真实，是能直接在浏览器里玩的代码

对比隔壁的 Opus 5. 和 Sonnet 5.6，这波 GPT-6.3 Astra 的前端 3D 能力，你给打几分？ https://x.com/RezAIT00/status/2131490871396663501/video/1
```

### Wave Race 64风格水上摩托竞速视频

[@brainyface](https://x.com/brainyface/status/2131566646401622257) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131566646401622257/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131566646401622257?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
I asked GPT-6.3 Astra to make me a video in the style of one of my favorite racing games on the N64. It took 8m14s and didn't even reduce my usage by a single percentage (Pro 200 plan). It rendered a 1080P from my  GPU (in low power mode b/c I didn't know it would use my local GPU so next time might be faster), and even gave the source code in a zip file. Simply amazing. I can't imagine what we'll all be able to create with this beast.

me:
it looks like you're able to produce video. i'm curious how you do that. i would love to see a short piece with jetski racers in the style of the classic videogame waverace64 for the nintendo 64 that was released back in 1996, but with updated modern graphics. is that something you can create and provide me as a 15 second mp4?

codex:
I created Sunbreak Circuit, an original jet ski racing animation inspired by the exuberant arcade feel of Wave Race 64.

It features four racers, tropical islands, reflective water, airborne jumps, and an original electronic soundtrack.

How I made it
I wrote a custom 3D animation engine in Python and OpenGL, modeled the racers and environment procedurally, and used your RTX 4090 to render all 900 frames. I synthesized the music and sound effects separately, then combined everything using FFmpeg.

I went for a stylized, modern arcade look while retaining some of that nostalgic '90s character.

Since you're curious about the process, I've also included the complete source code.
```

### ChatGPT制作的可玩抽卡扭蛋动画演示

[@gigabit_million](https://x.com/gigabit_million/status/2131601732006486331) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131601732006486331/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131601732006486331?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
ChatGPT-6.3 Astraに気軽に「ガチャ演出作って」
...おぉ...ふーん...こんなレベルね...？...おぉぉ......
...ここから実際に触って遊べます
https://gigabitgamelab.com/arcade/play/stellar-prompt/
```

### 单提示词生成的写实FPS游戏预告

[@JuanjoSC](https://x.com/JuanjoSC/status/2131678778355077358) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131678778355077358/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131678778355077358?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
Hace años que no juego a "matar marcianos". Esta mañana me ha dado por crear mi propio videojuego desde el móvil.

He lanzado este único prompt en GPT-6.3 Astra:

"MAKE AN FPS, EVERYTHING ULTRA REALISTIC then make a beautiful trailer mp4"

25 minutos después y habiendo consumido únicamente el 1% de mi cuota de Codex (suscripción de 200 $), este es el resultado.

Podéis probarlo vosotros mismos:
https://juanjosc.es/bajamar/Bajamar.html

Estamos llegando a un punto en el que desarrollar un videojuego empieza a ser más cuestión de imaginación que de programación.

Una auténtica locura.

#GPT63 #OpenAI #Codex #VibeCoding #GameDev
```

<a id="ui-demo"></a>

## 产品界面

### 哥特樱花风格射击游戏UI套件动态演示

[@kureakurea01](https://x.com/kureakurea01/status/2131538314843000928) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131538314843000928/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131538314843000928?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
こういうプロンプトを簡単に作れるアプリを開発中。

# GPT-6.3 Astra 依頼書：ゲームUI・HUD一式

## 目的
シューティングゲームのステージ用のゲームUI一式（HP/MPゲージ、スキルスロット、ミニマップ枠、ダイアログ、ポーズメニュー、ボタン状態）をデザインし、動く見本画面にまとめる。

## 出力ルート
HTML+CSSアニメ（単一HTML）で制作する。指定がない限り、静止画生成ではなくコードとアニメーションソフトで作る。

## 画風・線ロック
- 画風：ゴシック桜（黒×桜ピンク×金）

## 仕様
- 比率：16:9
- 解像度：1920×1080

## クレジット
- 作者・クレジット表記は「kureakurea01」にする。

## 納品物
- UIキットHTML（状態切替つき）
- パーツごとのPNG／9スライス情報
- 配色・フォント指定表
- 形式：UIキットHTML＋各パーツPNG

## 受け入れ基準（納品前に自己検証）
- [ ] 通常・押下・無効の3状態がそろう
- [ ] 16:9と縦画面で崩れない
- [ ] 文字が背景に埋もれない（コントラスト確保）

## 補強ルール
- 依頼範囲外のファイル変更・機能追加・外部送信をしない。必要そうなら提案だけして確認を待つ。
- 単一HTMLは3MB以内。超える場合は理由を説明する。

## 進め方
- 思考量：high
- 最初に5行以内の作業計画を示してから着手する。
```

<a id="particles"></a>

## 粒子与形状

### 单HTML文件生成的视觉动效

[@gabrielchua](https://x.com/gabrielchua/status/2131581548998840666) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131581548998840666/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131581548998840666?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
Prompt: Without any skills/imagegen/referencing old chats, create the coolest visual you can create in a single HTML file <100KB

(GPT-6.3 Astra, Extra High)
```

### Swift与Metal打造的交互式粒子应用

[@ivanfioravanti](https://x.com/ivanfioravanti/status/2131621317094875325) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131621317094875325/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131621317094875325?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
I asked GPT 6.3 Astra Ultra to build something spectacular on my M5 Max.

It created AETHER, a native macOS app in Swift + Metal. 

2 millions particles.
Procedural 3D. HDR. C++ synth.
Zero external assets.
Fully interactive.
The executable and shaders are just 271 KB! 🤯

I asked GPT 6.3 Astra to add a prompt.md to try to test this with other models in future.

Repo if you wanna try: https://github.com/ivanfioravanti/aether
```

### 纯代码WebGL粒子模拟爱意

[@TheXSami](https://x.com/TheXSami/status/2131667096740245705) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131667096740245705/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131667096740245705?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
I asked GPT-6.3 Astra to “show me what love looks like without words”

No Threejs (0 libraries)

1 HTML file (503 KB):

• 205,200 GPU particles/frame (custom WebGL 2)
• 240 Hz 3D inverse kinematics & cloth physics
• 90 Hz water sim (131,072 cells)
• 48 kHz score synthesized in Web Audio API
```

<a id="explainer"></a>

## 讲解

### AI评测爆款视频广告

[@TheMattBerman](https://x.com/TheMattBerman/status/2131517686563717351) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131517686563717351/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131517686563717351?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
please don't show this to your creative team.

gave GPT-6.3 Astra a blind test called... 
Spot the Money Printer.

Gave it real videos, sound on. it NAILED the winners (ran 73+ days) and called out the losers. 

It heard the voice, pacing, and music, nailed the winner, and called out the exact second the dud lost the buyer.

I had Astra write the exact prompts so you can run this yourself. Reply below and I'll DM them to you.
```

### 免疫细胞吞噬细菌的动画

[@UniverseIce](https://x.com/UniverseIce/status/2131562578136662109) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131562578136662109/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131562578136662109?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.3 Astra is absolutely insane. 🤯

My prompt was basically one sentence asking for a realistic 15-second animation of an immune cell engulfing a bacterium.

It generated everything using pure code, even the music and sound effects.

1080p. 60fps. 900 frames.
Rendering time: 7m 22s.

And it still used less than 1% of my quota.
```

<a id="launch-film"></a>

## 发布片

### Higgsfield AI发布宣传片

[@baran__robin](https://x.com/baran__robin/status/2131546810984603878) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131546810984603878/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131546810984603878?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.3 Astra made this in 26 minutes 🤯🔥

Prompt: Create a launch video for @higgsfield_ai. Make no mistakes.
```

### 深圳城市宣传推广视频

[@AIPracticalNote](https://x.com/AIPracticalNote/status/2131724048728236310) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131724048728236310/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131724048728236310?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
Generated directly with GPT-6.3 Astra!

Just one prompt: “Create a premium, visually stunning promotional video for Shenzhen.”
```

<a id="comparison"></a>

## 测试对比

### GPT-6.3 Astra 与其他模型的视频生成对比

[@Rames_Jusso](https://x.com/Rames_Jusso/status/2131497714755993700) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131497714755993700/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131497714755993700?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
Blown away by GPT 6.3 Astra for video creation

better than Opus 5.5 and Fable 5.2??

these videos were both essentially single prompts

shared in thread
```

### 两款模型生成融化小熊软糖对比

[@0xRhinoX](https://x.com/0xRhinoX/status/2131500967778553909) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131500967778553909/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131500967778553909?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
ChatGPT-6.3 Astra just dropped and it's f*cking unreal

same prompt for both: melt 200 gummy bears into one giant bear and bring it to life

astra's bear smiles and winks at you. claude fable 5.2's bear has no eyes lol

I test every new model the day it drops, stick around for the next one
```

### Minecraft闹鬼吸血鬼大教堂建造对比

[@jan_volad](https://x.com/jan_volad/status/2131540127071564158) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131540127071564158/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131540127071564158?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.3 Astra vs Gemini 4 Neon in Minecraft, same prompt: "Build a huge haunted vampire cathedral"

Astra $2.85, 12 min
Neon $2.67, 13 min

I think the winner is pretty clear, curious if anyone would still pick Neon
```

### Astra 与 Claude 制作3D翼装飞行游戏的对比

[@axndy__](https://x.com/axndy__/status/2131549502469439868) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131549502469439868/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131549502469439868?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
holy shit

after GPT-6.3 Astra it kind of hurts to look at anything Fable 5.2 makes now

same prompt for both: "make an extremely impressive 3D wingsuit game, flying through a neon city at night. go all out."

top is Astra, bottom is Claude. not even close imo
```

### GPT-6.3 Astra 与 Claude Opus 5.5 效果对比

[@tecstoic](https://x.com/tecstoic/status/2131597187935309997) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131597187935309997/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131597187935309997?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.3 Astra vs Claude Opus 5.5

I asked both models to imagine their own bodies, worlds, and superpowers.

same prompt, one shot.

which one did a better job?
```

### Three.js与C++渲染效果对比

[@agi_aibusi](https://x.com/agi_aibusi/status/2131618129122136156) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131618129122136156/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131618129122136156?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
【GPT-6.3 ASTRAで音声付き映像】
←Three.js　　　　C++→

「Three.jsよりC++が良い」
ってポスト見て検証してみたけど
確かにC++の方が緻密に表現できる

それより驚いたのはコスパの良さ！

マジで全然トークン減らない
なにこれ最高なんだけど

この映像はツリーの指示で簡単に作れます↓
```

### WebGPU 程序化吊桥生成模型对比

[@teddyaisi](https://x.com/teddyaisi/status/2131618478054662339) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131618478054662339/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131618478054662339?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
GPT-6.2-Astra vs GPT-6.3-Astra

Same prompt. Build a procedural Three.js WebGPU drawbridge in the rain at dusk, with exposed gears and a counterweight lifting the steel span as a steam tugboat passes underneath.

Top: GPT-6.2-Astra: $15.64 · 62m28s · xhigh 
Bottom: GPT-6.3-Astra: $13.73 · 46m50s · xhigh 

GPT-6.3-Astra finished faster and cheaper ($13.73 vs $15.64, 46m50s vs 62m28s) and pulls ahead in industrial detail and lighting.

Faster, cheaper, and much better detail.

GPT is back!
```

### 三模型动态图形生成效果对比

[@Zh_Crypto517](https://x.com/Zh_Crypto517/status/2131642574918328474) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131642574918328474/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131642574918328474?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
我感觉GPT-6.3 Astra的审美能力也没提升多少吧，只能说确实比6.2提升了不少

我测试了这个prompt：「制作一段动感十足的 15 秒动态图形（Motion Graphics）视频，展示你作为一名动态设计师有多么出色，就像它是你简历里的作品集样片一样」

一共三个模型：Gemini Carbon4、Claude Opus5.5、GPT-6.3 Astra，思考强度都拉满

模型分别在空的文件夹中运行、对话框新开，不加载任何第三方动画skill，直出的视频分别如下👇：

看的出来Astra 6.3这次重点优化了3D方面的生成质量，但是不知道为什么这个模型很喜欢生成「条纹波浪+螺旋」的动效（不控制的情况下）。可以仔细观察一下别人做出来的视频，都有这个现象，特别是有3D的场景下
```

### Three.js生成浮空岛开放世界对比

[@seki_anos](https://x.com/seki_anos/status/2131674016775884869) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131674016775884869/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131674016775884869?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
3D生成は、やはりGPT-6.3 Astraの勝ち！

同じプロンプトで「空に浮かぶ島々のオープンワールド」を three.js で一発生成。
・GPT-6.3 Astra：9分／$0.83
・Gemini 4 Neon：4分／$0.73
※金額はAPI料金換算の目安
```

### 基于纯代码生成的3D场景模型对比

[@chatcutapp](https://x.com/chatcutapp/status/2131690202489831911) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131690202489831911/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131690202489831911?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
Zero AI video. Zero Blender. Written 100% in code.

We gave GPT-6.3 Astra, GPT-6.2 Astra, and Claude Fable 5.2 the same 3D prompts in ChatCut Desktop: a stained-glass clockwork phoenix and a Kyoto lantern clockwork koi.

Watch all 3 side by side:
```

### 圣诞老人雪橇飞跃城市 Three.js 模型对比

[@athensxbt](https://x.com/athensxbt/status/2131704275696787857) · [观看](https://www.sandbase.ai/lab/media/x/gpt-6-3-astra/2131704275696787857/video.mp4) · [在 SandBase Lab 复刻](https://www.sandbase.ai/lab/ai-videos/gpt-6-3-astra/2131704275696787857?lang=zh-CN&utm_source=github&utm_medium=docs&utm_campaign=awesome-gpt-6-3-astra&utm_content=prompt-index)

```text
ChatGPT 6.3 Astra just made Claude Opus 5.6 look like a f*cking PS1 game

same prompt: santa's sleigh over a city on christmas night. past the reindeer, down an avenue of towers, across the moon. three.js, 20 seconds

one sculpted eight reindeer, gave the camera real lens blur and lit 600 towers window by window. the other gave me potatoes on sticks

not even close this time

the prompt is in the article below
```
