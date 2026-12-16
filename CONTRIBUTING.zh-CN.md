# 参与 Awesome Skydive

[English](CONTRIBUTING.md) · **[通过 PR 投稿](https://wanli-lee.github.io/awesome-skydive/?lang=zh&submit=pr)** · [比较分支](https://github.com/Wanli-Lee/awesome-skydive/compare) · [勘误或请求移除](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=correction.yml)

**一条案例只需新增一个文件，发起一个 PR。** 可以用[网页版投稿表单](https://wanli-lee.github.io/awesome-skydive/?lang=zh&submit=pr)在浏览器里准备文件，也可以用下方的命令行工具。

1. 粘贴公开链接，核对相近任务，填写应用和中英文实测说明。失败、人工接手和意外恢复都欢迎。
2. 点“生成 PR 文件”，复制 JSON，打开 GitHub 编辑器。核对文件路径为 `submissions/<文件名>.json`，再粘贴内容。
3. 按 GitHub 提示 Fork，将改动提交到新分支。选择 **Create pull request**，目标为 `Wanli-Lee/awesome-skydive` 的 `main`。维护者核实来源后分配编号。

只有原片链接或单语记录时，可以[用 Issue 提供线索](https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml)。

投稿前，先在[全部案例](https://wanli-lee.github.io/awesome-skydive/?lang=zh&view=cases)搜视频 ID 或作者，再按[应用与界面](https://wanli-lee.github.io/awesome-skydive/?lang=zh&view=cases&pick=apps)查相似任务。“视频”按原片去重，“案例”还包含文字记录。要更正已有条目，点“看结果”，用底部的勘误链接提交。

## 怎样选案例

- 优先找当事人的公开记录、原片或现场见证。署名并附原始链接。说明是否为官方演示、推广、加速、仿真，有没有人工介入。
- 用自己的话写清楚原作者怎么说、片中实际能看到什么。给出时间点或原文段落。看到购物车里有商品，只能证明加购。
- 工作案例请说明谁在操作，区分日常工作、软件演示和练习项目。[买家查包裹](data/CASES-0751-1000.zh-CN.md#sd-857)只能说明买家侧的体验。[做出报价单模板](data/CASES-0751-1000.zh-CN.md#sd-854)后，还要看有没有填价格、发给客户。
- 同时查来源编号和任务。转载、翻译、同场剪辑合并到已有记录。一段视频中互相独立的目标可以分开收录。后续纠正优先补在原案例里。
- 不提交设想、没有来源的结论、隐私、登录凭证或第三方媒体文件。请求移除时提供案例编号即可。

## 怎样选库

同一任务只投一次。请说明如何重做、实际发生了什么、来源能核实到哪一步。失败、人工接手、临时改口都欢迎。地点可以留空，请勿按语言或作者简介推定。

| 入口 | 收录范围 |
| --- | --- |
| [公开 Demo](https://wanli-lee.github.io/awesome-skydive/?lang=zh&track=demo) | 有公开来源的具体操作。允许练习环境、虚构客户和测试数据。Demo 表示有收录的操作视频，Reported 包括未收录视频的文字、截图、播客等实测记录。 |
| [真实业务实测](FIELDWORK.zh-CN.md) | 当事人负责的实际工作。请给出岗位、业务任务和具体结果，失败或人工接手也算。只展示岗位软件不足以入选。 |

把证据类型和操作结果分开写。招聘帖已公开可以核实，但全程声控可能只来自当事人自述。看见表单填好，也不一定已经提交。请写明界限，隐去私密材料、登录信息和客户资料。

投稿仍只交一个文件。分配编号后，维护者在 [tracks.json](data/tracks.json) 标记分类。明确的测试数据或练习项目放进 `sample`，需要补证的放进 `hold`。业务实测放进 `field`，填写英中双语的岗位 `role`、证据范围 `scope`，并用 `basis` 注明本人自述 `account`、操作画面 `recording` 或公开产物 `output`。每个编号最多进入其中一项。其余有明确结果的案例进入公开 Demo，原帖失效或结果未明的自动归入待核区。分类调整不改变编号。工作精选专题包含两库示例。

如果有独立的公开署名页或职业简介可以佐证岗位，维护者可以把链接填在 `role_url`。请保留任务原帖，写清实际做到哪一步。仅凭简介无法确定客户、结果或业务发生地。

## 怎样选场景

先用一句话写下用户想做的事，再从[场景表](data/TOPICS.md)选一对 `category` 和 `topic`。有些任务用的是同一款软件，目的却不同。

- [在地图上安排行程](data/CASES-0251-0500.zh-CN.md#sd-303) 归 `travel/routes`，[在地图上筛房产中介](data/CASES-0001-0250.zh-CN.md#sd-242) 归 `property/listings`。
- [在剪辑过程中动鼠标测试接管](data/CASES-0001-0250.zh-CN.md#sd-148) 归 `multitasking/resume`，[删除首个镜头并查看时间线](data/CASES-0251-0500.zh-CN.md#sd-344) 归 `media/editing`。

找不到合适场景时，直接用 Issue 描述目标。维护者可以据此补分类。

## 在本地准备 PR

在仓库根目录运行，Python 3.9 及以上即可，无需联网或安装依赖。下面用库里已有的 CES 视频示范查重。

```sh
python3 tools/submit.py find 'https://youtu.be/YLgachxBf2Q?t=350'
python3 tools/submit.py topics travel
python3 tools/submit.py find --category travel --app 'Google Maps' --video
python3 tools/submit.py new your-short-slug
```

把 `your-short-slug` 换成自己的简短英文文件名。只填写 `submissions/your-short-slug.json`。查重会一起查原片、补充材料和同场演示。▶ 后的编号是录屏主编号，引用已有视频时填进 `video.of`。

**如何判断是不是新任务？** [SD-248](data/CASES-0001-0250.zh-CN.md#sd-248) 是改选 CES 活动，[SD-611](data/CASES-0501-0750.zh-CN.md#sd-611) 是同一原片里看酒店周边街区。目标不同可以分开收。换个平台转发、加字幕或另剪同一次改选过程，都补在原案例里。

用 `topics` 列出所有选项。`find` 支持中文、英文、原始链接和编号，可加 `--topic`、`--status`、`--video` 等筛选条件。`--app` 精确匹配应用名及已知别名。`--jsonl` 只输出匹配的原始记录。查重时先查完整来源，再按任务筛选，以免遗漏同场记录。

| 字段 | 填写方式 |
|---|---|
| `category` 与 `topic` | 按用户主要目标，从[任务分类表](data/TOPICS.md)选同一组中的一对值。 |
| `apps` | 按软件显示名写，用 ` + ` 隔开，例如 `Chrome + Excalidraw`。 |
| `status` | `reported` 为作者报告已完成，`partial` 为部分完成，`blocked` 为目标明确失败，`unknown` 为结果未明。 |
| `en` 与 `zh` | 分别填写简短的 `title` 和具体的 `summary`。只写一种语言可以直接交 Issue。 |
| `source` | 平台 `platform`、作者 `credit`、日期 `date`（YYYY-MM-DD）和原始 HTTPS 链接 `url`。X 署名用 `@用户名`。同一场演示的不同链接可用 `session` 关联。 |
| `environment` | 仅机器人案例必填。真机用 `hardware`，仿真用 `simulation`。注明预置动作、人工示范和纠正。 |
| `video` | YouTube 和 B 站必填，其他平台按证据填写，见下表。 |
| `distinct` | 已有来源需要引用最接近的编号并解释新目标。以已收录的 SD-611 为例，可注明“SD-248 是改选活动，这段是看酒店周边街区”。 |

```sh
python3 tools/submit.py check
git add submissions/your-short-slug.json
git commit -m "data(services): document the ticket selection and the manual handoff"
```

提交标题换成这次实际改动。把分支推送到自己的 Fork 后[发起 PR](https://github.com/Wanli-Lee/awesome-skydive/compare)，注明原始链接、关键时间点和证据边界。**无需占用编号，也不用同时修改首页和索引。** 预览编号会随合入顺序变化，维护者复核原帖后再分配稳定编号。

## 视频怎么填

从下面选一种，填入 `video` 字段。

- **YouTube 作者章节**　`{"seconds":461,"start":306}`
- **自己核对画面找的起点**　在上例对象中添加 `"timing":"observed"`。
- **同一原片的另一项任务**　如 SD-611 复用 SD-248 的视频，填 `{"of":"SD-248","start":361}`。
- **X 同帖第二段视频**　`{"seconds":40,"attachment":2}`
- **文章自带的操作录屏**　`{"seconds":198,"embedded":true}`

时长填整片秒数，起点也用秒，没有可靠时间点时用 0。YouTube 填不带时间参数的 watch 原链。B 站多分 P 视频保留对应 `?p=2` 等参数，时长填该分 P 的长度。X 先确认附件是视频。只有成片或截图时，避免推测制作过程。文章与视频分开发布时，在 PR 留下两条链接和署名。

## 怎么写提交说明

标题点出任务或要修的问题。正文附原始链接、定位时间或段落、结果，以及和已有案例的区别。投稿与生成工具改动尽量分开提交。

| 改动 | 库中的例子 |
|---|---|
| 补充案例 | `data(robotics): document a mid-motion target change in MuJoCo` |
| 修正证据 | `fix(SD-080): credit the player who recorded the campaign` |
| 改进索引 | `feat(catalog): browse demos by app and topic` |

## 维护者合入

1. 先核原帖、独立目标与最相近的已有记录。运行 `python3 tools/submit.py accept your-short-slug`，校验通过后会分配编号、合并视频章节、生成页面并移除已采用的投稿文件。脚本只改本地文件。相互依赖的投稿先合入首个原片。
2. 勘误在 [cases.jsonl](data/cases.jsonl) 原位修改，保留编号。[videos.json](data/videos.json) 每条原片仅一项，用首个案例编号作键。多章节见 SD-081，原文配独立视频见 SD-015，多附件见 SD-231。封面仅引用公开预览地址。补充材料和逐字稿放到 [references.json](data/references.json)，不增加案例和视频数。依逐字稿估算的时间点在原片记录中标明 `"timing":"transcript"`，并为录屏主编号关联逐字稿。
3. [应用索引](APPS.zh-CN.md)按显示名精确匹配。在[应用表](data/apps.json)的 `sections` 和 `aliases` 维护应用和别名。未收录的工具归入其他界面。[延伸阅读](data/reading.json)分为亲历 `field`、分析 `analysis` 与教程 `practice`，每组首条在首页显示。单独的教程不增加案例数。
4. [topics.json](data/topics.json) 定义场景、主题和选择说明。[navigation.json](data/navigation.json) 决定分组、展示顺序和每类精选编号。新场景放入一组，沿用已有场景的链接，每个细分主题都要有真实案例。首页和视频页会分别统计任务数和原片数。
5. 改完数据后运行下列命令，核对两种语言的页面以及新生成的 `data/CASES-*.md` 记录页。每 250 个编号一组，已有链接保持稳定。

```sh
python3 tools/render.py
python3 tools/render.py --check
python3 tools/submit.py check
python3 -m unittest discover -s tests -v
git diff --check
```

自动检查覆盖数据、仓库内链接和生成结果。外链是否仍可用、原文能否支撑结论，仍需人工核对。

确认原帖失效后，保留编号、作者和原链接。将核查日期按 `YYYY-MM-DD` 写入 `source.unavailable`，移除失效的视频索引，并复查共用该原片的章节、精选和引用。遇到登录页、验证码或临时网络错误时，先保留记录，待后续核实。

## 维护演示筛选器

运行 `python3 tools/build_site.py` 后，在本地打开 `_site/index.html`。筛选器与 Markdown 索引共用数据。首页轮播内容在[精选配置](site/spotlights.json)，样式和交互在 [site](site/) 目录。无需提交 `_site/`。

核对封面能否看出**当前任务**。如果原封面展示的是另一章节，维护者可以在[片段导览](site/guides.json)中写入两三个已核实的时刻，附中英文短句。时间从原片开头算起，填整秒，按先后排列且不能跨出本任务的章节。保留原始封面链接。用手机和桌面检查关键画面是否完整，区分全片时长和片段起点，注明剪辑、倍速和仅有作者自述的结果。

改动界面后，先构建，再运行以下检查。需要 Node.js 20 以上版本和本机安装的 Chrome。测试会拦截外部请求，并检查桌面和手机布局。

```sh
npm --prefix tests ci --ignore-scripts
npm --prefix tests test
```

PR 只运行检查。`submissions/` 中的投稿须由维护者运行 `accept` 并提交生成的页面后才进入案例库。主仓库的 `main` 分支更新且检查通过后，GitHub Pages 会自动发布已测试的页面。封面和原片都由原平台托管。
