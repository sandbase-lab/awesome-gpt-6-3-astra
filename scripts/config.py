"""Every model-specific value for this list. The other scripts are generic and read from here."""
import os

ORIGIN = os.environ.get('LAB_ORIGIN', 'https://www.sandbase.ai').rstrip('/')
SITE = 'https://www.sandbase.ai'  # public links in READMEs and docs always use the canonical host

SLUG = 'gpt-6-3-astra'
REPO = 'sandbase-lab/awesome-gpt-6-3-astra'

CFG = dict(
    slug=SLUG,
    kind='code',  # the model writes a web page; the creator records it
    name='GPT-6.3 Astra',
    short='Astra',  # how the prose refers to the model after the first mention
    vendor='OpenAI',
    model_id='openai/gpt-6.3-astra',
    repo=REPO,
    repo_url=f'https://github.com/{REPO}',
    campaign='awesome-gpt-6-3-astra',
    lab_collection=f'{SITE}/lab/ai-videos/{SLUG}',
    lab_data=f'{ORIGIN}/lab/data/ai-videos/{SLUG}.json',
    media_prefix=f'{SITE}/lab/media/x/{SLUG}/',
    model_page=f'{SITE}/model/openai/gpt-6.3-astra',
    arena=f'{SITE}/arena/text?models=openai%2Fgpt-6.3-astra',
    evals=f'{SITE}/leaderboards',
    pelican=f'{SITE}/arena/pelican-test',
    keys=f'{SITE}/console/keys',
    sandbox=f'{SITE}/landing/sandbox',
    lab_home=f'{SITE}/lab/',
    all_collections=f'{SITE}/lab/ai-videos',
    user_agent=f'awesome-gpt-6-3-astra-sync/1.0 (+https://github.com/{REPO})',
    html_out='astra.html',
    # Output budget for the curl example. Long pages are the norm here — one creator ran a 40-second
    # photoreal clip from a single prompt and another a 30-second Blender flythrough — so the example
    # asks for 128,000 tokens of headroom.
    max_tokens=128000,
    # `sandbase inspect openai/gpt-6.3-astra --json` lists no separate output cap (max_tokens: null);
    # only the 1,050,000-token context window is documented. Do not quote a cap we did not read.
    max_tokens_limit=None,
    context_length=1050000,
    guide_patterns=7,  # numbered sections in docs/prompt-guide.md
    banner_title='Awesome GPT-6.3 Astra',
    banner_sub='Videos · prompts · tutorial · model comparison',
    # Finished pieces only on the banner: no comparisons or other models' names.
    banner_skip=('vs', 'versus', 'comparison', 'compar', 'benchmark', 'test', 'gpt', 'opus', 'claude',
                 'sonnet', 'haiku', 'gemini', 'argon', 'deepseek', 'kimi', 'grok', 'qwen', 'glm'),
    not_affiliated={'en': 'Not affiliated with or endorsed by OpenAI.', 'zh-CN': '与 OpenAI 无隶属或背书关系。'},
    # No SandBase blog post on this model existed when the list was written. build_readme.py skips the
    # reading section while this is empty — do not invent links here.
    reading=[],
)

# README and prompt-index copy. Placeholders in {braces} are filled by build_readme.py
# ({name}, {short}, {model_id}, {html_out}, links such as {lab_stats} or {model_page}, counts {n}/{a}/{p}).
# Every fact here is sourced: `sandbase inspect openai/gpt-6.3-astra` (1,050,000-token context, list
# price $8/$40 per million tokens, long-context tier from 272,000 prompt tokens), the collection's own
# posts (386 posts, 14 with a shared prompt, linked), and the Lab Evals/Pelican snapshots quoted in
# docs/model-comparison.md — which have no GPT-6.3 Astra row yet.
COPY = {
    'en': {
        'switch': 'English · [简体中文](README.zh-CN.md)',
        'tagline': 'A curated list of **GPT-6.3 Astra examples**: videos, prompts and demos made with GPT-6.3 Astra, OpenAI\'s code-generating model announced on December 11, 2026. 3D scenes, playable browser games, motion graphics, explainers, tests and launch films, most of them written from a prompt as one self-contained HTML page — or driven through Blender in headless mode — each one credited to its creator and linked to the original post.',
        'alt': 'Awesome GPT-6.3 Astra: videos, prompts, tutorial and model comparison',
        'stats': '**{n} videos** from **{a} creators** · **{p}** with the creator\'s prompt · synced daily from [SandBase Lab]({lab_stats})',
        'start': 'Start here',
        'start_rows': [
            ('Watch the videos', '[Browse by category](#contents) below, or [play them full-size on SandBase Lab]({lab_quickstart})'),
            ('Copy a prompt', '[Prompt index](docs/prompts.md): every video that comes with its prompt'),
            ('Write your own prompt', '[Prompt guide](docs/prompt-guide.md): {guide_patterns} patterns and a fill-in template'),
            ('Make a video', '[Tutorial](docs/tutorial.md): prompt → HTML → MP4, with the API, the CLI and a recording script'),
            ('Pick a model', '[GPT-6.3 Astra vs. Claude Opus 5.5, Gemini 4 Argon and DeepSeek V4.1 Flash 1017](docs/model-comparison.md)'),
            ('Try it now', '[Run GPT-6.3 Astra in the Lab arena]({arena_quickstart}), next to other models'),
        ],
        'goal': 'I want to…', 'where': 'Go to',
        'how': 'Click a preview to play the video. Click a title for the post, the prompt and **Recreate** on SandBase Lab. **@handle** links to the creator\'s post on X.',
        'contents': 'Contents',
        'featured': 'Featured',
        'show_all': 'Show all {n}',
        'recreate': 'Recreate a video with {name}',
        'recreate_body': [
            'Every video page on [SandBase Lab]({lab_recreate}) has a **Recreate** button: it sends the post to {short} in the Lab text arena and returns the code, ready to play in the browser.',
            '',
            'With the API, {name} is `{model_id}` on SandBase (OpenAI-compatible); the id has served GPT-6.3 Astra since it was announced on December 11, 2026. Put a prompt in `prompt.txt`, create a key in the [console]({keys}), and run:',
        ],
        'recreate_after': 'Open `{html_out}` in a browser, or run it in a [SandBase Sandbox]({sandbox}) to keep generated code isolated. The page is a single file with no build step; scenes that need a real renderer are often driven through Blender in headless mode instead (see [§6 of the prompt guide](docs/prompt-guide.md)). The call above asks for 128,000 output tokens, because one prompt here produced a 40-second clip and another a 30-second flythrough. Full walkthrough: [tutorial](docs/tutorial.md). Pricing: [model page]({model_page}).',
        'prompt_tag': 'prompt',
        'more': '**[See all {n} on SandBase Lab →]({lab_section})**',
        'faq': 'FAQ',
        'faq_items': [
            ('What is GPT-6.3 Astra?', 'GPT-6.3 Astra is OpenAI\'s code-generating model, announced on December 11, 2026. On SandBase it is `{model_id}`; the model record lists a 1,050,000-token context window and no separate output-token cap. List price is $8 per million input tokens and $40 per million output tokens, and from 272,000 prompt tokens the pricing record bills a long-context tier at $16 per million input and $60 per million output. Source: `sandbase inspect openai/gpt-6.3-astra`.'),
            ('How are these GPT-6.3 Astra videos made?', 'The model doesn\'t render video. It writes code — usually one self-contained HTML page, sometimes a script that drives an external renderer. The creator plays the result and records it. Two of the strongest pieces here took the second route: a 30-second drone flythrough through a headless Blender scene ([@cfenghub]), and a 40-second photoreal drive built from scratch in a persistent session ([@dkundel]). See the [tutorial](docs/tutorial.md).'),
            ('Where do I find the prompt for a video?', 'Videos tagged **prompt** come with the creator\'s prompt on their Lab page. The [prompt index](docs/prompts.md) lists all of them — {p} of the {n} posts in this collection at the time of writing.'),
            ('How do I write a good GPT-6.3 Astra prompt?', 'Name the file and the format, then the duration, frame rate and resolution; direct the camera and the light; ask for audio in the same prompt; and give it a system to build rather than a picture to draw. The patterns and a fill-in template are in the [prompt guide](docs/prompt-guide.md).'),
            ('How do I use the GPT-6.3 Astra API?', 'On SandBase the model id is `{model_id}` on the OpenAI-compatible `/v1/chat/completions` endpoint. One key works for every model. See [Recreate](#recreate) and the [model page]({model_page}).'),
            ('Is GPT-6.3 Astra better than Claude Opus 5.5, Gemini 4 Argon or DeepSeek V4.1 Flash 1017?', 'There is no measured answer yet. The Lab [Evals boards]({evals}) have no GPT-6.3 Astra row, so the dated rival rows quoted in the [model comparison](docs/model-comparison.md) describe other builds; the Lab [Pelican Test]({pelican}) is the same story — no Astra row so far. Creators are just as thin on head-to-heads: the clearest one in this collection is a gummy-bear test against Claude Fable 5.2, where [@0xRhinoX] preferred Astra\'s bear ([@0xRhinoX]). Treat every "beats X" claim as a single run.'),
            ('How much does one video cost?', 'No creator in this collection quoted a dollar cost at the time of writing — they report wall-clock time instead, from 7 minutes 22 seconds ([@UniverseIce]) and 20 minutes ([@cfenghub]) up to 2 hours 11 minutes ([@Melothemyth777]) and a 6-hour budget ([@dkundel]). At the list price of $40 per million output tokens, a run that writes 30,000 tokens costs $1.20 in output alone, before input; long-context prompts above 272,000 tokens bill at $60 per million output.'),
            ('Can I reuse these videos?', 'No, not by default. They belong to their creators. See [MEDIA-RIGHTS](MEDIA-RIGHTS.md).'),
        ],
        'contribute': 'Suggest a video',
        'contribute_body': 'Know a GPT-6.3 Astra creation that should be here? [Open a submission]({repo_url}/issues/new?template=submit-video.yml) with the original X post. Accepted posts are added on SandBase Lab and show up here on the next daily sync. If this list helped you, a ⭐ helps others find it.',
        'credits': 'Credits & rights',
        'credits_body': [
            'Every video, prompt and post belongs to its creator. Cards credit the author and link to the original post. The MIT license covers this repository\'s scripts only. To correct a credit or remove a video, see [MEDIA-RIGHTS](MEDIA-RIGHTS.md).',
            '{not_affiliated}',
        ],
        'footer': 'Maintained by [SandBase Lab]({lab_home}) · [All AI video collections]({all_collections})',
        'p_title': 'GPT-6.3 Astra prompts',
        'p_switch': 'English · [简体中文](zh-CN/prompts.md) · [← Back to the collection](../README.md)',
        'p_intro': '{n} GPT-6.3 Astra videos whose creators shared the prompt. Open one to read the prompt, watch the video and **Recreate** it with {short} on SandBase Lab. New to prompting {short}? Start with the [prompt guide](prompt-guide.md).',
        'p_note': 'Each entry quotes the creator\'s post as published on X, where the prompt is shared. Several creators here describe the task or quote only the opening line rather than pasting the whole prompt, and a few put the full text in a reply: open the post on X to read the thread. Posts keep the creator\'s language.',
        'p_watch': 'Watch',
        'p_open': 'Recreate on SandBase Lab',
    },
    'zh-CN': {
        'switch': '[English](README.md) · 简体中文',
        'tagline': '精选 **GPT-6.3 Astra 案例**合集：用 GPT-6.3 Astra（OpenAI 于 2026 年 12 月 11 日发布）做出的视频、提示词和演示。包括 3D 场景、可在浏览器里玩的游戏、动效、讲解、测试对比和发布片，大多是模型根据提示词写成的单文件网页，也有通过无头模式驱动 Blender 完成的，均注明作者并链接原帖。',
        'alt': 'Awesome GPT-6.3 Astra：视频、提示词、教程和模型对比',
        'stats': '共 **{n} 条视频**，来自 **{a} 位创作者** · **{p} 条**附作者提示词 · 每天从 [SandBase Lab]({lab_stats}) 同步',
        'start': '从这里开始',
        'start_rows': [
            ('看视频', '在下方 [按分类浏览](#contents)，或 [在 SandBase Lab 大屏播放]({lab_quickstart})'),
            ('复制提示词', '[提示词索引](docs/zh-CN/prompts.md)：所有附带提示词的视频'),
            ('自己写提示词', '[提示词写法](docs/zh-CN/prompt-guide.md)：{guide_patterns} 条写法和一个填空模板'),
            ('做一个视频', '[教程](docs/zh-CN/tutorial.md)：提示词 → HTML → MP4，含 API、CLI 调用和录屏脚本'),
            ('选模型', '[GPT-6.3 Astra 对比 Claude Opus 5.5、Gemini 4 Argon 和 DeepSeek V4.1 Flash 1017](docs/zh-CN/model-comparison.md)'),
            ('马上试试', '[在 Lab 竞技场运行 GPT-6.3 Astra]({arena_quickstart})，和其他模型并排对比'),
        ],
        'goal': '我想…', 'where': '去这里',
        'how': '点击预览图播放视频；点击标题前往 SandBase Lab 查看原帖、提示词，并一键 **复刻**；**@作者** 链接到 X 原帖。',
        'contents': '目录',
        'featured': '精选',
        'show_all': '展开全部 {n} 条',
        'recreate': '用 {name} 复刻视频',
        'recreate_body': [
            '[SandBase Lab]({lab_recreate}) 的每个视频页都有 **复刻** 按钮：在 Lab 文本竞技场把帖子内容发给 {short}，返回可在浏览器直接播放的代码。',
            '',
            '用 API 的话，{name} 在 SandBase 上的模型 ID 是 `{model_id}`（兼容 OpenAI），自 2026 年 12 月 11 日发布起就是它。把提示词写进 `prompt.txt`，在 [控制台]({keys}) 创建 Key，然后运行：',
        ],
        'recreate_after': '用浏览器打开 `{html_out}`，或在 [SandBase Sandbox]({sandbox}) 中运行，让生成的代码保持隔离。页面是单个文件、无需构建；需要真正渲染器的场景，作者往往改用无头模式驱动 Blender（见[提示词写法 §6](docs/zh-CN/prompt-guide.md)）。上面的示例给到 128000 个输出 token，因为这里有一条提示词产出了 40 秒片段，另一条产出了 30 秒的穿梭镜头。完整步骤见 [教程](docs/zh-CN/tutorial.md)，价格见 [模型页]({model_page})。',
        'prompt_tag': '提示词',
        'more': '**[在 SandBase Lab 查看全部 {n} 条 →]({lab_section})**',
        'faq': '常见问题',
        'faq_items': [
            ('GPT-6.3 Astra 是什么？', 'GPT-6.3 Astra 是 OpenAI 的代码生成模型，2026 年 12 月 11 日发布。在 SandBase 上它的 ID 是 `{model_id}`；模型记录写明上下文窗口为 1,050,000 token，没有单独的输出 token 上限。标价为每百万输入 token $8、每百万输出 token $40；提示词达到 272,000 token 后按长上下文档计费：每百万输入 $16、每百万输出 $60。来源：`sandbase inspect openai/gpt-6.3-astra`。'),
            ('这些 GPT-6.3 Astra 视频是怎么做出来的？', '模型并不直接渲染视频。它写代码——通常是一个独立的 HTML 页面，有时是驱动外部渲染器的脚本，作者再把结果播放并录下来。这里最出彩的两件作品走的是第二种路线：一段 30 秒、穿过无头 Blender 场景的无人机镜头（[@cfenghub]），以及一段在持久会话里从零搭出的 40 秒写实驾驶片段（[@dkundel]）。见 [教程](docs/zh-CN/tutorial.md)。'),
            ('在哪里找到视频的提示词？', '标有 **提示词** 的视频，其 Lab 页面上有作者的提示词。[提示词索引](docs/zh-CN/prompts.md) 列出了全部——写作时这个合集里 {n} 条帖子中有 {p} 条附了提示词。'),
            ('怎么写好 GPT-6.3 Astra 提示词？', '先说清文件和格式，再说时长、帧率和分辨率；交代镜头怎么走、光从哪里来；在同一条提示词里要声音；最后给它一个要搭建的系统，而不是一张要画的图。具体写法和填空模板见 [提示词写法](docs/zh-CN/prompt-guide.md)。'),
            ('怎么调用 GPT-6.3 Astra API？', '在 SandBase 上模型 ID 是 `{model_id}`，使用兼容 OpenAI 的 `/v1/chat/completions` 接口，一个 Key 调用所有模型。见 [复刻](#recreate) 和 [模型页]({model_page})。'),
            ('GPT-6.3 Astra 比 Claude Opus 5.5、Gemini 4 Argon 或 DeepSeek V4.1 Flash 1017 更强吗？', '目前没有实测答案。Lab [Evals 榜单]({evals}) 上还没有 GPT-6.3 Astra 这一行，所以[模型对比](docs/zh-CN/model-comparison.md)里引用的对手数据说的是其他版本；Lab [Pelican Test]({pelican}) 同样没有 Astra 的行。创作者一侧也偏薄：本合集里最清楚的一场同题对比是糖果小熊，对的是 Claude Fable 5.2，[@0xRhinoX] 更喜欢 Astra 那只。任何"打赢 X"的说法都只是一次运行。'),
            ('做一个视频要花多少钱？', '写作时本合集的作者都没有报出具体金额，他们报的是耗时：从 7 分 22 秒（[@UniverseIce]）、20 分钟（[@cfenghub]），到 2 小时 11 分（[@Melothemyth777]）和 6 小时的预算（[@dkundel]）。按标价每百万输出 token $40 计算，一次写出 3 万 token 的运行光输出就要 $1.20，还没算输入；提示词超过 272,000 token 后输出按每百万 $60 计费。'),
            ('可以转用这些视频吗？', '默认不可以，视频归作者所有。见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。'),
        ],
        'contribute': '推荐作品',
        'contribute_body': '发现了应该收录的 GPT-6.3 Astra 作品？附上 X 原帖 [提交给我们]({repo_url}/issues/new?template=submit-video.yml)。通过后会先加入 SandBase Lab，下一次每日同步时出现在这里。觉得有用的话，点个 ⭐ 能让更多人看到。',
        'credits': '致谢与权利',
        'credits_body': [
            '所有视频、提示词和帖子归作者所有。每张卡片都注明作者并链接原帖。MIT 许可证只覆盖本仓库的脚本。更正署名或下架视频请见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。',
            '{not_affiliated}',
        ],
        'footer': '由 [SandBase Lab]({lab_home}) 维护 · [全部 AI 视频合集]({all_collections})',
        'p_title': 'GPT-6.3 Astra 提示词',
        'p_switch': '[English](../prompts.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)',
        'p_intro': '共 {n} 条 GPT-6.3 Astra 视频，作者公开了提示词。打开即可查看提示词、观看视频，并在 SandBase Lab 上用 {short} 一键 **复刻**。第一次写 {short} 提示词？先看 [提示词写法](prompt-guide.md)。',
        'p_note': '每条都按 X 上发布的原文引用作者帖子。这里的作者中有好几位只描述了任务、或只引用提示词的开头一句，也有人把全文放在回复里，请打开 X 原帖查看讨论串。帖子原文保留作者语言。',
        'p_watch': '观看',
        'p_open': '在 SandBase Lab 复刻',
    },
}

# Labels mirror shared/ai-videos.ts VIDEO_CATEGORIES in the Lab repo.
CATEGORIES = {
    '3d-scene': ('3D scenes', '3D 场景'),
    'motion-graphics': ('Motion graphics', '动效'),
    'game': ('Games', '游戏'),
    'ui-demo': ('Product UI', '产品界面'),
    'particles': ('Particles & shapes', '粒子与形状'),
    'data-viz': ('Charts & diagrams', '图表图解'),
    'kinetic-type': ('Kinetic type', '文字动效'),
    'explainer': ('Explainers', '讲解'),
    'launch-film': ('Launch films', '发布片'),
    'short-film': ('Short films', '短片'),
    'music-video': ('Music videos', '音乐视频'),
    'anime': ('Anime', '动画'),
    'action': ('Action', '动作'),
    'ad': ('Ads', '广告'),
    'comparison': ('Tests & comparisons', '测试对比'),
    'showcase': ('Model showcases', '模型展示'),
}


def utm(medium, content=None):
    q = f'utm_source=github&utm_medium={medium}&utm_campaign={CFG["campaign"]}'
    return q + (f'&utm_content={content}' if content else '')
