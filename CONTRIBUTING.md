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
5. For X posts with a confirmed video attachment, add the case ID and full clip length in seconds to [the video index data](data/videos.json). Round to the nearest second. List each post once. Featured entries also need a public preview image URL and bilingual captions in the renderer. Leave the video on the original platform.
6. Run both commands from the repository root with Python 3.9 or later. They work offline. The check validates the data and generated pages. It cannot check whether external sources remain available.

```sh
python3 tools/render.py
python3 tools/render.py --check
```

Commit the data and any changed reading lists or video indexes together. To correct a record, update it in place and cite the evidence in the pull request. To request removal, file an issue with the case ID only. Please avoid repeating sensitive material.
