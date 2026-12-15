# Contributing to Awesome Skydive

[Suggest a case](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml) in English or Chinese. A link and a few sentences are enough. Failed attempts, corrections and surprising recoveries are all welcome.

欢迎用中文或英文[提交案例](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml)。请提供原始链接，简要说明用户想做什么、用到哪些软件、实际发生了什么。失败、意外恢复与纠错都值得记录。只写一种语言也可以。

## What belongs here

- Start with a public first-person account or a demo showing a specific task. Include a direct link and credit the author.
- Summarize in your own words. Separate observations from explanations. A login prompt alone cannot establish what triggered it.
- Describe missing evidence candidly. A video upload doesn't establish publication, and an exported model doesn't establish physical fit.
- Skip speculation, duplicate reposts and standalone product announcements. Disclose any connection to the demo or product.
- Keep private information, copied posts and third-party media out of the repository.

## Submit a pull request

1. Append one record per distinct task to [data/cases.jsonl](data/cases.jsonl). Keep existing IDs stable and take the next available number. A shared source URL is fine when it documents multiple tasks.
2. Use an existing category from [the renderer](tools/render.py). Provide short English and Chinese titles and summaries. If you prefer to write in one language, use the issue form.
3. Set `status` to `reported`, `partial`, `blocked` or `unknown`. See [the outcome definitions](README.md#method).
4. In `source`, include `platform`, `credit`, `date` in YYYY-MM-DD format and an HTTPS `url`. Use `session` to group separate links from the same demonstration. For X use the author's handle including the @ sign. For a thread, give a locator such as `comment · receipts` if you can't link directly to the comment.
5. Follow the video notes below for X attachments, YouTube and Bilibili originals. Leave all media on the original platform.
6. Run both commands from the repository root with Python 3.9 or later. They work offline. The check validates the data and generated pages. It cannot check whether external sources remain available.

```sh
python3 tools/render.py
python3 tools/render.py --check
```

Commit the data and any changed reading lists or video indexes together. To correct a record, update it in place and cite the evidence in the pull request. To request removal, file an issue with the case ID only. Please avoid repeating sensitive material.

## Robotics & Embodied AI · 机器人与具身智能

Use `category: robotics` when Skydive directs a robot. Set `environment` to `hardware` for a physical robot or `simulation` for a virtual one. Describe what the robot actually did and mention any demonstrations, preset actions or human corrections. Include the time of the key action when possible.

Skydive 操控机器人的案例归入 `robotics`。真机的 `environment` 填 `hardware`，仿真填 `simulation`。请写清机器人做到了哪一步，注明示范、预设动作或人工纠正，并尽量标出关键时间点。

## App directory · 应用索引

Separate software names with ` + ` in `apps`. The [directory](APPS.md) uses exact matches. Add recognizable interfaces to `APP_SECTIONS` in [tools/render.py](tools/render.py) and alternate names to `APP_ALIASES`. Each task keeps one ID across every app it involves.

在 `apps` 中用 ` + ` 分隔软件名。[应用索引](APPS.zh-CN.md)按完整名称匹配。可在生成脚本的 `APP_SECTIONS` 补充界面名称，在 `APP_ALIASES` 补充别名。同一任务跨多个软件时沿用同一编号。

## Video notes · 视频收录

For an original recording hosted within an article or forum post, keep the page as the case source. Add `"embedded": true` and the confirmed `seconds` in the video index. If several clips share the page, set `attachment` to the clip number, starting at 1. Use this only for a specific verified recording. Link YouTube, Bilibili and X originals through their own platforms.

文章或论坛原帖自带的操作录屏，请保留页面链接，在视频记录中填 `"embedded": true` 和实测时长 `seconds`。同页有多段视频时，用 `attachment` 标出第几段，从 1 开始。只收已核实的具体片段。原片在 YouTube、B 站或 X 时用对应平台的链接。

For Bilibili, use the direct video URL (`https://www.bilibili.com/video/BV…`). Use `?p=1` or the corresponding part number for a multi-part upload and record the length of that part. Use the same `chapters` format as YouTube. Identify descriptions and chapter notes as such if you could not check the footage.

B 站请链接原始视频页，多分 P 投稿在地址末尾保留对应的 `?p=1` 等分集参数，时长填该分集长度。章节沿用 YouTube 的 `chapters` 格式。只查到简介或章节时，请在摘要里注明依据。

Use one entry per original video in [data/videos.json](data/videos.json). The key is the first case ID. Record the full runtime in whole seconds. For X, confirm that the post actually has a video attachment. For YouTube, use the canonical watch URL without a time parameter in the case record. Map each task to its chapter start in seconds under `chapters`. Prefer the creator's chapters. If you located the task in the footage yourself, add `"timing": "observed"` to the YouTube entry. Use 0 if neither is available. See SD-081 through SD-084 for one film with four tasks.

If an author publishes both a written case and a video of the same session, keep the written source and attach the video URL and creator credit to the existing case in the video index. SD-015 is an example. Use only the public preview URL for a featured image. Keep the title and credit visible when a preview cannot load.

视频按原片去重。多任务视频以首个案例编号为键，`seconds` 填整片时长，`chapters` 填各案例的章节起点，单位均为秒。YouTube 优先用作者章节。自行按画面定位时，请在视频条目上添加 `"timing": "observed"`。两者都没有时填 0。文字和视频记录同一次操作时，只给原案例补视频链接和署名。请注明作者描述、媒体现场记录和官方演示之间的区别。

For X posts with multiple videos, set `attachment` to the clip number starting at 1 (SD-231–233). For multiple tasks in one clip, use one entry with `chapters` (SD-228 and SD-234). X timestamps are reading aids. When the video is in a different post by the same author, put its URL in the video entry (SD-078).

同一条 X 帖子有多段原片时，按顺序填写 `attachment`，从 1 开始。单段原片有多个任务时，用 `chapters` 合并索引。X 的时间点供手动定位。如果原片在同一作者的另一条帖子里，可在视频记录中填写原片的 `url`。

## Reading list · 英文阅读

Add English essays, reports and technical write-ups to [data/reading.json](data/reading.json). Choose `field` for firsthand use or witnessed demos, `analysis` for commentary, or `practice` for build notes and tutorials. Include a canonical URL, author or publication, and a short description in both languages. Identify press briefings, hypothetical examples and untested instructions. Multiple accounts of one demo can add context without adding cases. The first entry in each section is featured on the homepage.

英文博客、报道与开发记录收在 [data/reading.json](data/reading.json)。请附原文链接、署名、中英文短标题和导读，注明亲测、旁观演示、分析或未实测教程。多篇文章报道同一场演示时，案例只计一次。每组首篇会出现在首页。运行上面的生成与校验命令即可更新所有页面。
