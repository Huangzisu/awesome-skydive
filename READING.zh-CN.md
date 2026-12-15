# Skydive 英文阅读

[← 案例库](README.zh-CN.md) · [视频](VIDEOS.zh-CN.md) · [English](READING.md)

**21 篇英文原文**。下方标题概括各篇看点。多家媒体可能报道了同一场演示，分析文章和未实测的教程不计入案例数。

[亲历记录与媒体演示](#field) / [交互方式与技术分析](#analysis) / [开发记录与使用指南](#practice)

<a name="field"></a>

## 亲历记录与媒体演示

**[记者现场出题](https://www.macstories.net/stories/openais-skydive-redefines-computer-use-again/)** · MacStories · Federico Viticci<br>记者刚说到想获取最新文章，快捷指令编辑器就打开了。后面还有一步 Apple 授权。

**[什么时候才能喊停](https://every.to/vibe-check/vibe-check-open-ai-skydive)** · Every · Katie Parrott<br>挪一点，再挪一点，停。Every 团队试用过预览版，开头这个例子是用来说明时机的假想情境。

**[让画里的钟显示此刻时间](https://www.techradar.com/ai-platforms-assistants/openais-skydive-is-so-much-more-than-voice-control-for-your-mac-and-its-demo-nearly-brought-me-to-tears)** · TechRadar · Lance Ulanoff<br>记录 OpenAI 发布直播。工程师在 Illustrator 画钟时，临时要求指针指向 Mac 上的当前时间。

**[重新回到剪辑台](https://www.axios.com/2026/12/14/openai-skydive-speech-computing)** · Axios · Ina Fried<br>记者从发布会上 Steve Way 和 Danny Kurtzman 的短片讲起，解释语音剪辑对难以操作鼠标的人意味着什么。

**[边讲边画出产品原理](https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use/)** · TechCrunch · Tim Fernholz<br>记者记录工程师讲解产品时，助手同步生成图解的演示，也讲了团队投入无障碍功能的缘由。

**[它怎么知道哪句话是说给自己的](https://venturebeat.com/orchestration/openai-unveils-skydive-a-persistent-audio-visual-agent-that-controls-your-entire-computer-by-voice-in-near-realtime)** · VentureBeat · Carl Franzen<br>与 MacStories 同场的另一份记录。看记者对旁人说话、权限和数据处理的追问。

**[用语音写一天稿是什么感受](https://www.axios.com/2026/12/15/openai-skydive-review-future-computing)** · Axios · Ina Fried<br>Fried 和编辑谈到连续说话几个小时后的疲惫。她也写了哪些时候还得用键盘。文末披露了 Axios 与 OpenAI 的商业合作。

<a name="analysis"></a>

## 交互方式与技术分析

**[哪些任务值得自己在场](https://notes.nicolasdeville.com/ai/skydive/)** · Nic’s notes · Nicolas Deville<br>作者用自己的后台浏览器工作流做对照，讨论前台语音操作适合哪些任务，并保留了对真实速度的疑问。

**[两次点击之间在等什么](https://dev.to/paullovelace/openai-skydive-lets-chatgpt-drive-your-mac-17x-faster-responses-pro-only-3154)** · DEV Community · Paul Lovelace<br>开发者拆解截图和操作之间的等待时间，也讨论保持会话开启的成本。

**[快到人看不过来时](https://vanja.io/chatgpt-skydive/)** · vanja.io<br>逐段拆解发布短片，区分速度测试能测到的变化和容易遗漏的错误。文末的首次试用流程是建议。

**[从安装包能看出什么](https://www.ayautomate.com/blog/openai-skydive)** · AY Automate · Boulanouar Walid<br>作者检查了 Mac 上的已安装版本并对照公开文档。客户端观察只对应作者检查的版本。

**[不同项目的延迟数字能直接比吗](https://tokenstrom.com/posts/skydive-for-free-the-open-source-clones-compared-and-where-local-hits/)** · Tokenstrom<br>根据开源项目文档和自报结果，区分定位控件、听完指令到首次操作、完成整项任务三种时间。

**[人离开后，工作还会继续吗](https://brightaifuture.com/discoveries/openai-skydive-google-gemini-agent)** · Bright Editorial<br>从前台操作与后台委托的区别入手，分开讨论厂商演示和仍待验证的停止、完成条件。

**[助手打字时，鼠标指针在哪里](https://www.aydesign.ai/blog/ai-agent-user-interface-skydive)** · AY Designs Team<br>团队在输入框里看到了第二个指针，当时 Mac 箭头还在别处。作者把实测位置和对 Skydive 控制哪个指针的推测分开说明。

<a name="practice"></a>

## 开发记录与使用指南

**[把直播和麦克风混成一路输入](https://github.com/OnlyTerp/skydive-audio-routing)** · OnlyTerp · GitHub<br>作者在 Mac 上实测 OBS 和 BlackHole。两路声音能混进来，谁在发指令依然需要辨别。

**[用实体按钮控制语音会话](https://github.com/ddrager/dive-bar)** · ddrager · GitHub<br>维护者附有 BUSY Bar 实机状态照片，并明确指出额度警告是模拟示例。

**[让界面测试结果回到编程会话](https://github.com/Envious-Labs-LLC/skydive-skill)** · Envious Labs · GitHub<br>作者记录 Claude Code 如何交出界面任务、接收回报，以及对测试版本和英文菜单的依赖。

**[先指给我看，再帮我改尺寸](https://flaviocopes.com/skydive/)** · Flavio Copes<br>作者建议用 macOS 预览做练习，把指路和代操作分开。作者明确说发文时还未亲测。

**[哪种任务该用哪种工具](https://felloai.com/chatgpt-skydive/)** · Fello AI · Lenka Vojtechova<br>按前台控制、后台窗口、云端委托分类的使用指南。作者说明发文时团队还没有使用权限。

**[先确认听写文字会落在哪个输入框](https://github.com/ethangoble/wispr-flow-for-skydive)** · ethangoble · GitHub<br>这份 Wispr Flow 指南介绍如何在录音前用预览模式检查输入焦点，也解释了为什么过早切换窗口可能把文字送进别的应用。

**[仿真里的微波炉门拉开了多少度](https://github.com/MuQY1818/Skydive-Robot-Use/blob/main/README.en.md)** · MuQY1818 · GitHub<br>这份 MuJoCo 练习介绍如何从运行日志核对开门角度。示例图来自固定脚本回放，文中未验证 Skydive 能否自主完成。

[对照早期 CUA 与 Skydive](README.zh-CN.md#cua) · [推荐文章](CONTRIBUTING.md)
