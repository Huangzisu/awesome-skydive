"""Validate public records and render the bilingual GitHub pages. Python 3.9+."""

import argparse
import datetime
import json
import re
from collections import Counter
from html import escape
from itertools import zip_longest
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
TOPICS = {
    "live": ("Live monitoring", "实时跟随"),
    "robotics": ("🤖 Robotics & Embodied AI", "🤖 机器人与具身智能"),
    "guidance": ("On-screen guidance", "指点与教学"),
    "design": ("Design and diagrams", "设计与制图"),
    "media": ("Audio and video", "音视频制作"),
    "office": ("Office and communication", "办公与通信"),
    "research": ("Research and verification", "检索与核对"),
    "data": ("Data analysis", "数据与分析"),
    "development": ("Development and testing", "开发与测试"),
    "desktop": ("Desktop workflows", "桌面操作"),
    "games": ("Games and spatial control", "游戏与操控"),
}
ENVIRONMENTS = {
    "hardware": ("Real robots", "真机"),
    "simulation": ("Simulation", "仿真"),
}
OUTCOMES = {
    "reported": ("Reported done", "自述完成"),
    "partial": ("Partial", "部分完成"),
    "blocked": ("Blocked", "遇阻"),
    "unknown": ("Unclear", "结果未明"),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load():
    records = {}
    seen = set()
    for i, line in enumerate((ROOT / "data/cases.jsonl").read_text(encoding="utf-8").splitlines(), 1):
        item = json.loads(line)
        fields = {"id", "category", "apps", "status", "en", "zh", "source"}
        if item.get("category") == "robotics":
            fields.add("environment")
            require(item.get("environment") in ENVIRONMENTS, f"Robot environment on line {i}")
        require(set(item) == fields, f"Fields on line {i}")
        code = item["id"]
        require(re.fullmatch(r"SD-[0-9]{3,}", code) and code not in records, f"Invalid or repeated ID {code}")
        require(item["category"] in TOPICS and item["status"] in OUTCOMES, code)
        s = item["source"]
        require(set(s) - {"session"} == {"url", "date", "platform", "credit"}, code)
        datetime.date.fromisoformat(s["date"])
        u = urlparse(s["url"])
        require(u.scheme == "https" and u.hostname and not u.username and not u.password, code)
        require(
            u.hostname not in {"localhost", "127.0.0.1", "::1"} and not re.search(r"[\s<>\\()]", s["url"]),
            code,
        )
        if s["platform"] == "X":
            require(u.hostname == "x.com" and re.fullmatch(r"/[A-Za-z0-9_]+/status/[0-9]+", u.path), code)
            require(s["credit"].lower() == "@" + u.path.split("/")[1].lower(), code)
        for lang in ["zh", "en"]:
            require(set(item[lang]) == {"title", "summary"}, code)
        for v in [item["apps"], *item["en"].values(), *item["zh"].values(), *s.values()]:
            require(isinstance(v, str) and v.strip() and not re.search(r"[\r\n<>|]", v), code)
        key = (s["url"], item["en"]["title"].casefold())
        require(key not in seen, f"Duplicate {code}")
        seen.add(key)
        records[code] = item
    return records


# Keep featured titles short enough for a three-column GitHub gallery.
PICKS = {
    "SD-127": ("Mix a DJ set", "一起打碟"),
    "SD-128": ("Make the cat more orange", "再橘一点"),
    "SD-144": ("Improvise in Minecraft", "临时变招"),
    "SD-159": ("Rename a live stream", "直播改名"),
    "SD-074": ("Play StarCraft II", "星际争霸"),
    "SD-147": ("Ask for a draft first", "先看草图"),
}
ROBOT_PICKS = {
    "SD-226": ("Pack a gift box", "双臂装礼盒"),
    "SD-228": ("Switch to yellow", "改口换黄块"),
    "SD-229": ("Retry a failed boot", "自检失败再重试"),
}
MOMENTS = {
    "SD-073": (8, "A wine glass becomes an hourglass", "酒杯变沙漏"),
    "SD-002": (17, "Arrows follow the narration", "箭头跟着旁白走"),
    "SD-027": (20, "Speed up mid-song", "弹到一半喊加速"),
}
REALTIME = {
    "SD-268": (
        "🪶 Fold a crane",
        "🪶 跟着折纸鹤",
        "Red paper above, white paper below. OpenAI’s Annie Ma [confirms](https://x.com/annietma/status/2132596864444928159) Skydive paused the tutorial several times when she fell behind. Stay for the 8/10 verdict at 1:53.",
        "上面教折红鹤，下面是真人在折白鹤。OpenAI 员工 Annie Ma 在[回复](https://x.com/annietma/status/2132596864444928159)里确认，跟不上时助手多次主动暂停。最后半秒，成品得了 8 分。",
    ),
    "SD-001": (
        "🎙️ Catch “um”",
        "🎙️ 抓口头禅",
        "It tags the wrong speaker first. Alex says it caught his “um” 13 minutes later, even after a game.",
        "首次标错人。Alex 说，隔了 13 分钟，中间还玩了场游戏，他一说“嗯”又触发了标注。",
    ),
    "SD-003": (
        "🎥 Live replies",
        "🎥 弹幕互动",
        "A viewer doubts the demo works. Skydive spots that very comment and answers aloud through ElevenLabs.",
        "观众发弹幕质疑它能不能用。Skydive 读到这条评论，借助 ElevenLabs 当场语音回应。",
    ),
    "SD-246": (
        "🌐 Wiki race",
        "🌐 维基竞速",
        "Gabriel keeps asking questions as the pages change. At 2:05 Skydive works out how many chicken nuggets would span the Great Wall. The stopwatch is still running.",
        "Gabriel 边翻词条边追问。2:05 屏幕上算起了多少块鸡块能排满长城，旁边的秒表还在走。",
    ),
    "SD-113": (
        "✊ Keep score",
        "✊ 实时裁判",
        "At an OpenAI demo, two people play rock-paper-scissors on camera. Skydive overlays the score and explains each round.",
        "OpenAI 演示中，两人对着镜头玩石头剪刀布，画面上逐轮显示比分和判定理由。",
    ),
    "SD-228": (
        "🤖 Switch blocks",
        "🤖 临时换黄块",
        "At 1:17 the simulated arm has the red block. The operator asks for yellow instead. Watch it put red back at 1:23 and add yellow to the tower by 1:43.",
        "1:17 仿真机械臂已经夹住红块，操作者改口要黄色。1:23 它放回红块，1:43 黄块已在塔上。",
    ),
    "SD-127": (
        "🎧 DJ duet",
        "🎧 人机打碟",
        "The DJ and Skydive share the decks. Watch the two waveforms and track names change as the music plays.",
        "DJ 和 Skydive 共用一套打碟台，音乐不停。留意两边的波形和曲名变化。",
    ),
    "SD-074": (
        "🎮 StarCraft II",
        "🎮 星际争霸",
        "Peter Yang shows a win against the computer. He reports losses on hard difficulty and points to weak control of individual units.",
        "Peter Yang 展示了《星际争霸 II》的胜局。他说困难难度下，微操仍然吃亏。",
    ),
}
# These are points of interest inside recordings, independent of the creator's chapters.
REVIEW = {
    "SD-235": (1493, "Find the shots", "视频找帧",
               "Watch the four screenshots turn up in Finder at 25:04.",
               "刚提示保存四张，到 25:04 就能在 Finder 里看到四个文件。"),
    "SD-245": (61, "Search Slack", "查聊天记录",
               "An empty search becomes three links. At 1:09 one is highlighted with a reason.",
               "从零结果到三条链接。1:09 直接框出一条，旁边写出推荐理由。"),
    "SD-242": (621, "Check the map", "查地图",
               "Eight agencies are ranked by review count. At 11:02 look for red circles near the station.",
               "按评论数排出八家中介。11:02 看车站附近画出的红圈。"),
    "SD-237": (106, "Check receipts", "核对票号",
               "Two fares cost the same. Both count. Only a duplicate receipt and a private purchase come out.",
               "两笔同额车费都保留，另有一张重复票和一笔个人消费被剔除。"),
    "SD-244": (152, "Read a table", "圈出原始数据",
               "Two colors mark two daily highs. Compare the 10th and 30th in the [Tokyo weather archive](https://www.data.jma.go.jp/stats/etrn/view/daily_s1.php?block_no=47662&day=&month=8&prec_no=44&view=&year=2025).",
               "两种颜色圈出两天的最高气温。可以直接对照[日本气象厅原表](https://www.data.jma.go.jp/stats/etrn/view/daily_s1.php?block_no=47662&day=&month=8&prec_no=44&view=&year=2025)的 10 日和 30 日。"),
    "SD-194": (0, "Inspect a PCB", "审电路板",
               "A datasheet search fails. The reviewer marks three points on the board for further checks.",
               "没找到对应手册，转到 PCB 画面上圈出三处待核项。"),
}
READING_SECTIONS = {
    "field": ("Firsthand accounts and press demos", "亲历记录与媒体演示"),
    "analysis": ("How the interaction changes", "交互方式与技术分析"),
    "practice": ("Build notes and walkthroughs", "开发记录与使用指南"),
}
# Put two distinctive examples in view. The rest are one click away.
LEADS = {
    "live": ("SD-002", "SD-113"),
    "robotics": ("SD-226", "SD-228", "SD-229", "SD-078"),
    "guidance": ("SD-006", "SD-109"),
    "design": ("SD-128", "SD-147"),
    "media": ("SD-127", "SD-136"),
    "office": ("SD-104", "SD-029"),
    "research": ("SD-040", "SD-242"),
    "data": ("SD-237", "SD-130"),
    "development": ("SD-133", "SD-112"),
    "desktop": ("SD-165", "SD-117"),
    "games": ("SD-073", "SD-129"),
}
MEDIUM = {
    "reported": "🟢",
    "partial": "🟡",
    "blocked": "🔴",
    "unknown": "⚪",
}


def video_url(code, records, videos):
    return videos[code].get("url", records[code]["source"]["url"])


def watch(url, second=0):
    if not second or video_platform(url) == "X":
        return url
    joiner = "&" if "?" in url else "?"
    unit = "s" if video_platform(url) == "YouTube" else ""
    return f"{url}{joiner}t={second}{unit}"


def length(seconds):
    m, s = divmod(seconds, 60)
    if m >= 60:
        h, m = divmod(m, 60)
        return f"{h}:{m:02}:{s:02}"
    return f"{m}:{s:02}"


def md(s):
    return s.replace("_", r"\_").replace("[", r"\[").replace("]", r"\]")


def byline(r):
    s = r["source"]
    return s["platform"] + " · " + md(s["credit"].lstrip("@"))


def video_platform(url):
    return {"www.youtube.com": "YouTube", "www.bilibili.com": "Bilibili", "x.com": "X"}[urlparse(url).hostname]


def source_group(r):
    return r["source"].get("session") or r["source"]["url"]


def load_videos(records):
    videos = json.loads((ROOT / "data/videos.json").read_text(encoding="utf-8"))
    seen = set()
    covered = set()
    for code, media in videos.items():
        require(code in records and set(media) <= {"seconds", "poster", "chapters", "url", "credit", "attachment"}, code)
        require(type(media["seconds"]) is int and media["seconds"] > 0, code)
        url = video_url(code, records, videos)
        yt = re.fullmatch(r"https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})", url)
        bili = re.fullmatch(r"https://www\.bilibili\.com/video/BV[A-Za-z0-9]{10}(?:\?p=[1-9]\d*)?", url)
        if yt or bili:
            require("chapters" in media and "attachment" not in media, code)
            require(("url" in media) == ("credit" in media), code)
            require(not bili or "poster" not in media, code)
            if "url" in media:
                require(records[code]["source"]["platform"] != video_platform(url) and bool(media["credit"]), code)
            else:
                require(records[code]["source"]["platform"] == video_platform(url), code)
        else:
            source = records[code]["source"]
            require(source["platform"] == "X" and "credit" not in media, code)
            author = re.fullmatch(r"https://x\.com/([A-Za-z0-9_]+)/status/[0-9]+", url)
            require(author and ("@" + author[1]).lower() == source["credit"].lower(), code)
        chapters = media.get("chapters", {code: 0})
        require(code in chapters, code)
        for child, start in chapters.items():
            require(child in records and child not in covered, child)
            require(source_group(records[code]) == source_group(records[child]), child)
            require(child == code or records[child]["source"]["url"] == url, child)
            require(type(start) is int and 0 <= start < media["seconds"], child)
            covered.add(child)
        attachment = media.get("attachment", 1)
        require(type(attachment) is int and attachment > 0, code)
        require((url, attachment) not in seen, f"Repeated video source for {code}")
        seen.add((url, attachment))
        if "poster" in media:
            if yt:
                require(media["poster"] == f"https://i.ytimg.com/vi/{yt[1]}/mqdefault.jpg", code)
            else:
                require(re.fullmatch(r"https://pbs\.twimg\.com/[\w./-]+\.jpg", media["poster"]), code)
    for code, r in records.items():
        if r["source"]["platform"] in ("YouTube", "Bilibili"):
            require(code in covered, f"Unindexed video case {code}")
    featured = set()
    for code, (t, _, _) in MOMENTS.items():
        require(0 <= t < videos[code]["seconds"] and "poster" in videos[code], code)
    for code in [*PICKS, *ROBOT_PICKS]:
        if code in ROBOT_PICKS:
            require(records[code]["category"] == "robotics", code)
        key, _ = clip_for(code, videos)
        require(key not in featured and "poster" in videos.get(key, {}), f"Check featured video for {code}")
        featured.add(key)
    for cat, codes in LEADS.items():
        require(len(set(codes)) == len(codes) and all(records[c]["category"] == cat for c in codes), cat)
    return videos


def clip_for(code, videos):
    for key, video in videos.items():
        if code in video.get("chapters", {}):
            return key, video["chapters"][code]
    return code, 0


def clip_label(video, cn):
    number = video.get("attachment")
    if not number:
        return ""
    return f"第 {number} 段" if cn else f"Clip {number}"


def gallery(records, videos, n, picks=PICKS):
    result = ["<table>"]
    codes = list(picks)
    for row in range(0, len(codes), 3):
        result.append("<tr>")
        for code in codes[row : row + 3]:
            title = escape(picks[code][n])
            key, start = clip_for(code, videos)
            video = videos[key]
            url = video_url(key, records, videos)
            href = escape(watch(url, start))
            credit = escape(video.get("credit", records[code]["source"]["credit"]))
            poster = escape(video["poster"])
            seek = start and video_platform(url) == "YouTube"
            runtime = length(start if seek else video["seconds"])
            icon = "↗" if seek else "▶"
            label = "" if seek else " " + video_platform(url)
            if records[code]["category"] == "robotics":
                label += " · " + ENVIRONMENTS[records[code]["environment"]][n]
            result.extend(
                [
                    '<td width="33%" valign="top">',
                    f'<a href="{href}" title="{credit}"><img src="{poster}" alt="{title} · {credit}" width="300"></a><br>',
                    f'<a href="{href}" title="{credit}"><strong>{icon} {title}</strong></a><br>',
                    f"<code>{runtime}</code>{label}",
                    "</td>",
                ]
            )
        result.append("</tr>")
    return result + ["</table>"]


def realtime_demos(records, videos, cn):
    n = int(cn)
    lines = [
        '<a name="realtime"></a>',
        "",
        "## 环境不会停下来等模型思考" if cn else "## Demos where timing matters",
        "",
        "| 实时演示 | 现场发生了什么 |" if cn else "| Live demo | What to watch for |",
        "|---|---|",
    ]
    for code, entry in REALTIME.items():
        source = records[code]["source"]
        url = source["url"]
        note = entry[n + 2]
        if code == "SD-113":
            # Viticci attended the press briefing. DLO's watch-along covers the public launch.
            start = 13 * 60 + 7
            require(start < videos["SD-147"]["seconds"], "Check the Photo Booth chapter")
            replay = watch(video_url("SD-147", records, videos), start)
            credit = source["platform"] + (" 报道" if cn else " report")
            label = "DLO 发布会回看" if cn else "DLO launch replay"
            note += f" [{label} · {length(start)}]({replay})"
        else:
            key, start = clip_for(code, videos)
            url = watch(video_url(key, records, videos), start)
            if video_platform(url) == "YouTube":
                credit = f"YT ↗ {length(start)}"
            else:
                credit = f"X · {length(videos[key]['seconds'])}"
        lines.append(f"| **[{entry[n]}]({url})**<br>{credit} | {note} |")
    return lines + [""]


def review_demos(records, videos, cn):
    n = int(cn)
    lines = [
        '<a name="find-and-check"></a>', "",
        "## 查找与审查" if cn else "## Search and review", "",
        "| 看原片 | 看哪里 |" if cn else "| Original | What to check |",
        "|---|---|",
    ]
    for code, entry in REVIEW.items():
        key, _ = clip_for(code, videos)
        url = video_url(key, records, videos)
        t = entry[0]
        require(0 <= t < videos[key]["seconds"], f"Review timestamp for {code}")
        platform = video_platform(url)
        time = f" · {length(t)}" if t else ""
        lines.append(f"| **[{entry[n+1]}]({watch(url, t)})**<br>{platform}{time} | {entry[n+3]} |")
    return lines + [""]


def render(records, videos, cn, reading):
    rows = list(records.values())
    n = int(cn)
    lang = "zh" if cn else "en"
    counts = Counter(r["category"] for r in rows)
    index = "VIDEOS.zh-CN.md" if cn else "VIDEOS.md"
    articles = "READING.zh-CN.md" if cn else "READING.md"
    nav = "#topics"
    dates = sorted(r["source"]["date"] for r in rows)

    def p(en, zh):
        return zh if cn else en

    issue = "https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml"

    def case_link(r):
        code = r["id"]
        title = r[lang]["title"]
        link = r["source"]["url"]
        clip, t = clip_for(code, videos)
        if clip not in videos:
            return f"**[{title}]({link})**"
        url = video_url(clip, records, videos)
        label = clip_label(videos[clip], cn)
        if url != link:
            return f"**[{title}]({link})** · [▶ {label or p('Watch', '视频')}]({watch(url, t)})"
        suffix = " · " + label if label else ""
        return f"**[▶ {title}]({watch(url, t)})**" + suffix

    def topic(k):
        return f"[{TOPICS[k][n]}](#{k}) · {counts[k]}"

    def line(r):
        status = r["status"]
        return (
            f"- {case_link(r)} · {MEDIUM[status]} {OUTCOMES[status][n]}<br>"
            f"{r[lang]['summary']}<br>{r['apps']} · *{byline(r)}* · `{r['id']}`"
        )

    blocked = [r for r in rows if r["status"] == "blocked"]
    out = [
        "# ![Awesome Skydive](assets/awesome-skydive.svg)",
        "",
        p("**English** / [简体中文](README.zh-CN.md)", "[English](README.md) / **简体中文**")
        + " · "
        + p("[Submit a case]", "[提交案例]")
        + f"({issue}) · "
        + p("[Get the data]", "[下载数据]")
        + "(data/cases.jsonl)",
        "",
        p(
            "A community collection of [OpenAI Skydive](https://openai.com/index/meet-skydive/) use cases, demos and firsthand reports.",
            "[OpenAI Skydive](https://openai.com/index/meet-skydive/) 社区案例库，收录用户实测、原始演示和英文博客。",
        ),
        "",
        p(
            f"**[{len(rows)} cases]({nav})** · **[{len(videos)} videos]({index})** · **[{len(reading)} reads]({articles})** · [{len(blocked)} failures](#blocked)",
            f"**[案例 {len(rows)}]({nav})** · **[视频 {len(videos)}]({index})** · **[文章 {len(reading)}]({articles})** · [遇阻 {len(blocked)}](#blocked)",
        ) + p(" · [🤖 Robotics](#robotics) · [🔎 Search & review](#find-and-check)",
              " · [🤖 机器人与具身智能](#robotics) · [🔎 查找与审查](#find-and-check)"),
        "",
        *realtime_demos(records, videos, cn),
        p(
            f"**[▶ Watch the guess change]({records['SD-073']['source']['url']})**　At 0:08 it types *wine glass*. A few strokes later it tries *hourglass*. At 0:12 the game accepts it.",
            f"**[▶ 再看这 {videos['SD-073']['seconds']} 秒]({records['SD-073']['source']['url']})**　0:08 猜酒杯，画面多了几笔，0:10 改猜沙漏，0:12 答对了。",
        ),
        "",
        *gallery(records, videos, n),
        "",
        p(
            f"↗ opens a YouTube chapter · [Three short clips]({index}#moments) · [All videos]({index})",
            f"↗ 直达 YouTube 章节 · [三个瞬间]({index}#moments) · [视频索引]({index})",
        ),
        "",
        '<a name="cua"></a>',
        "",
        p("## What changed since OpenAI’s first CUA?", "## 相比早期 CUA，新在哪里？"),
        "",
        p(
            "OpenAI’s [original computer-using agent](https://openai.com/index/computer-using-agent/) worked from successive screenshots. [Skydive](https://openai.com/index/meet-skydive/) keeps receiving desktop video and speech while it acts. Watch what happens when the next instruction depends on what just appeared.",
            "OpenAI [早期的电脑操作智能体（CUA）](https://openai.com/index/computer-using-agent/)依靠一轮轮截图决定下一步。[Skydive](https://openai.com/index/meet-skydive/) 在操作期间仍能接收桌面视频和语音。最能看出区别的，是你看到上一步的结果后，才知道下一句话该说什么。",
        ),
        "",
        p(
            f"- **Change your mind.** [Carol compares two photos]({records['SD-128']['source']['url']}) and says her cat is more orange. At 0:20, watch the color mixer.",
            f"- **看到结果再改口。** [Carol 对照两张照片]({records['SD-128']['source']['url']})，说自家的猫应该更橘。看 0:20 调色面板切到了哪里。",
        ),
        p(
            f"- **Follow the speaker.** [An ElevenLabs narration plays]({records['SD-002']['source']['url']}). Watch the blue arrow at 0:17 and the green one at 0:20.",
            f"- **跟着讲解指位置。** [ElevenLabs 朗读时]({records['SD-002']['source']['url']})，0:17 蓝箭头指向旧模型，0:20 绿箭头移到 Skydive。",
        ),
        p(
            f"- **Find the limit.** [Moving obstacles]({records['SD-129']['source']['url']}) keep coming. At 1:06 the counter shows five failures on level one.",
            f"- **看它什么时候跟不上。** [蓝点一直在移动]({records['SD-129']['source']['url']})。到 1:06，仍是第一关，失败计数已经到了 5。",
        ),
        "",
        p(
            "[OpenAI tested GPT‑6.1 Terra in both interfaces](https://openai.com/index/meet-skydive/). An OSWorld 2.1 task took about 11 minutes with the existing ChatGPT computer use feature and 2 with Skydive, at similar accuracy. The 17× figure measures time to react and click on the Default tier.",
            "[OpenAI 把同一个 GPT‑6.1 Terra 分别接到两种界面上](https://openai.com/index/meet-skydive/)。在 OSWorld 2.1 上，原有 ChatGPT 电脑操作功能每题约 11 分钟，Skydive 约 2 分钟，准确率相近。17 倍这个数字衡量的是默认档看到目标后点击的反应速度。",
        ),
        "",
        p("### From the community", "### 英文社区怎么说"),
        "",
        *reading_picks(reading, lang),
        "",
        p(
            f"[Browse all {len(reading)} articles and guides →]({articles})",
            f"[查看全部 {len(reading)} 篇博客、报道与指南 →]({articles})",
        ),
        "",
        '<a name="topics"></a>',
        "",
        p("## Browse by task", "## 按任务浏览"),
        "",
        "| " + p("Interact and create | Research and control", "互动与创作 | 研究与操作") + " |",
        "|---|---|",
    ]
    keys = list(TOPICS)
    middle = (len(keys) + 1) // 2
    for a, b in zip_longest(keys[:middle], keys[middle:]):
        right = topic(b) if b else p("[How we select cases](#method)", "[收录方法](#method)")
        out.append(f"| {topic(a)} | {right} |")
    out += [
        "",
        "　".join(MEDIUM[k] + " " + v[n] for k, v in OUTCOMES.items()),
        "",
        p(
            "Outcomes come from the original authors. Open a title for the source. Expand a section for more cases.",
            "状态依据原作者的描述。点击标题看出处，展开各类下方的列表查看更多案例。",
        ),
        "",
    ]

    def section(key, title):
        out.extend([f'<a name="{key}"></a>', "", "## " + title, ""])

    out += review_demos(records, videos, cn)
    section("blocked", p("Where it broke", "遇阻案例"))
    for r in blocked:
        out.append(f"- {case_link(r)} · {r[lang]['summary']} · *{byline(r)}*")
    out.append("")
    for cat, titles in TOPICS.items():
        here = [r for r in rows if r["category"] == cat]
        leads = LEADS[cat]
        section(cat, titles[n] + f" · {len(here)}")
        if cat == "robotics":
            out += gallery(records, videos, n, ROBOT_PICKS) + [""]
        environments = ENVIRONMENTS if cat == "robotics" else [None]
        for env in environments:
            group = [r for r in here if r.get("environment") == env]
            if not group:
                continue
            if env:
                out += [f"### {ENVIRONMENTS[env][n]} · {len(group)}", ""]
            ordered = group if env else reversed(group)
            rest = [r for r in ordered if r["id"] not in leads]
            out.extend(line(records[k]) for k in leads if records[k].get("environment") == env)
            if env and len(rest) <= 2:
                out.extend(line(r) for r in rest)
            else:
                text = p(f"Explore {len(rest)} more cases", f"展开其余 {len(rest)} 个案例")
                out += ["", "<details>", f"<summary><strong>{text}</strong></summary>", ""]
                out.extend(line(r) for r in rest)
                out += ["", "</details>"]
            out.append("")
        video_section = "#robotics" if cat == "robotics" else ""
        out += [
            p("[↑ Categories]", "[↑ 返回分类]")
            + f"({nav}) · "
            + p("[Video index]", "[视频索引]")
            + f"({index}{video_section})",
            "",
        ]
    section("method", p("How we select cases", "收录方法"))
    out += [
        p(
            f"We collect first-person accounts and attributed demonstrations of specific tasks. The sources span {dates[0]} to {dates[-1]}. We skip wish lists, general announcements and reposts without new observations.",
            f"我们收录有具体任务的亲历记录与具名演示。当前材料来自 {dates[0]} 至 {dates[-1]}。使用愿望、单纯发布消息和没有新增观察的转述均不计入。",
        ),
        "",
        p(
            "Titles link to the original source or a video chapter. Where the only evidence is a description or chapter title, we limit the claim to what it states. Official demos and press sessions are identified in the summaries. We have not independently repeated the tasks.",
            "标题指向原帖或视频章节。只有作者简介和章节信息时，摘要只写其中明确提到的操作与结果。官方演示和媒体体验在摘要中注明。维护者未逐条独立复测。",
        ),
        "",
        p(
            "A source can cover several tasks. The same video counts once, even if it has several chapters. Related sessions share a session tag in the data. For a Reddit thread, search for the word following “comment”. Neither the case counts nor the outcomes estimate population usage or success rates.",
            "同一来源可包含多个任务。视频按原片计数，一条视频的多个章节只计一次。部分同场演示用 session 字段分组。Reddit 讨论串可搜索 comment 后面的词定位。案例数量和结果分布不能代表整体使用频率或成功率。",
        ),
        "",
        p(
            "**Reported done** means the author describes reaching the immediate goal. **Partial** covers incomplete or mixed results. **Blocked** means the requested outcome failed. **Unclear** means the source does not establish the outcome.",
            "**自述完成** 表示作者描述了目标达成或产物生成。**部分完成** 包含中途受阻和有成有败的情形。**遇阻** 表示原目标明确落空。**结果未明** 表示来源没有交代足够的结果信息。",
        ),
        "",
        p("## Contribute", "## 参与贡献"),
        "",
        p(
            f"[Share a case]({issue}) with the source and the outcome, or [send a pull request](CONTRIBUTING.md). Failed attempts and corrections are especially useful.",
            f"欢迎[提交案例]({issue})或[发起 Pull Request](CONTRIBUTING.md)。请附公开来源与实际结果，尤其欢迎失败案例和勘误。",
        ),
        "",
        p(
            "Independent community project, unaffiliated with OpenAI. The [MIT license](LICENSE) covers original code and editorial material. Linked posts and media belong to their authors.",
            "本项目由社区独立维护，与 OpenAI 无隶属关系。[MIT 许可证](LICENSE)适用于仓库内的原创代码和编辑内容。外链原帖与媒体归原作者所有。",
        ),
        "",
    ]
    return "\n".join(out)


def video_index(records, videos, cn, reading):
    n = int(cn)
    lang = "zh" if cn else "en"

    def p(en, zh):
        return zh if cn else en

    yt = [k for k in videos if video_platform(video_url(k, records, videos)) == "YouTube"]
    bili = [k for k in videos if video_platform(video_url(k, records, videos)) == "Bilibili"]
    x_clips = [k for k in videos if video_platform(video_url(k, records, videos)) == "X"]
    robots = [k for k in x_clips if records[k]["category"] == "robotics"]
    clips = [k for k in x_clips if k not in robots]
    short = [k for k in clips if videos[k]["seconds"] < 60]
    long = [k for k in clips if videos[k]["seconds"] >= 60]

    def sec(key, title):
        out.extend([f'<a name="{key}"></a>', "", "## " + title, ""])

    out = [
        p("# Skydive on video", "# Skydive 视频索引"),
        "",
        p(
            "[← All cases](README.md) · [Reading list](READING.md) · [简体中文](VIDEOS.zh-CN.md)",
            "[← 返回案例库](README.zh-CN.md) · [英文阅读](READING.zh-CN.md) · [English](VIDEOS.md)",
        ),
        "",
        p(
            f"**{len(videos)} original videos** / [🤖 Robotics · {len(robots)}](#robotics) / [YouTube · {len(yt)}](#youtube) / [Bilibili · {len(bili)}](#bilibili) / [Other X shorts · {len(short)}](#short) / [Longer X clips · {len(long)}](#long)",
            f"**{len(videos)} 条原片** / [🤖 机器人 · {len(robots)}](#robotics) / [YouTube · {len(yt)}](#youtube) / [B 站 · {len(bili)}](#bilibili) / [其他 X 短片 · {len(short)}](#short) / [X 长视频 · {len(long)}](#long)",
        ),
        "",
        p(
            "YouTube and Bilibili links include chapter times where available. X links open the post. Use the clip number and seek manually. Durations cover the full recording or the linked part of a series.",
            "YouTube 和 B 站链接有章节时可直达对应操作。X 链接打开原帖，请按片段序号和时间定位。时长为整段原片或所链接分集的长度。",
        ),
        "",
    ]
    out += realtime_demos(records, videos, cn)
    out += review_demos(records, videos, cn)
    readme = "README.zh-CN.md" if cn else "README.md"

    def block(codes, show_topic=False):
        out.extend([p("| Length | Video and creator |", "| 时长 | 视频与作者 |"), "|---:|---|"])
        for code in codes:
            r = records[code]
            video = videos[code]
            url = video_url(code, records, videos)
            label = clip_label(video, cn)
            credit = md(video.get("credit", r["source"]["credit"]).lstrip("@"))
            tasks = []
            topics = []
            for child, start in video.get("chapters", {code: 0}).items():
                title = records[child][lang]["title"]
                cat = records[child]["category"]
                if cat not in topics:
                    topics.append(cat)
                when = length(start) + " " if start or len(video.get("chapters", {})) > 1 else ""
                task = f"[▶ {when}{title}]({watch(url, start)})"
                if "chapters" in video:
                    task += f" · `{child}`"
                tasks.append(task)
            by = f"*{credit}*"
            if label:
                by += f" · {label}"
            if "chapters" not in video:
                by += f" · `{code}`"
            if show_topic:
                for cat in topics:
                    by += f" · [{TOPICS[cat][n]}]({readme}#{cat})"
            out.append(f"| {length(video['seconds'])} | {'<br>'.join(tasks)}<br>{by} |")
        out.append("")

    sec("robotics", TOPICS["robotics"][n] + f" · {len(robots)}")
    out += [p(f"[All robot cases and outcomes]({readme}#robotics)", f"[查看机器人案例与结果]({readme}#robotics)"), ""]
    for env, labels in ENVIRONMENTS.items():
        group = [k for k in robots if records[k]["environment"] == env]
        if not group:
            continue
        out += [f"### {labels[n]} · {len(group)}", ""]
        block(group)
    sec("moments", p("Three moments to watch", "再看这三个瞬间"))
    out += [
        p(
            "Three excerpts from one session by Alex Volkov and Peter Gostev. Watch the typed guess, the colored arrows and the mid-song request. Times below refer to the edited clips.",
            "Alex Volkov 和 Peter Gostev 同场直播的三个片段。依次看输入框、彩色箭头和演奏途中的临时要求。时间均为剪辑后片内位置。",
        ),
        "",
    ]
    out += ["<table>"]
    for code, (_, en, zh) in MOMENTS.items():
        r = records[code]
        href = escape(r["source"]["url"])
        poster = escape(videos[code]["poster"])
        title = escape(p(en, zh))
        out += [
            "<tr>",
            f'<td width="105"><a href="{href}"><img src="{poster}" alt="{title}" width="80"></a></td>',
            '<td valign="middle">',
            f'<a href="{href}"><strong>▶ {title}</strong></a><br>',
            f"{escape(r[lang]['summary'])}<br>",
            f"<code>{length(videos[code]['seconds'])}</code> · {escape(r['source']['credit'].lstrip('@'))}",
            "</td></tr>",
        ]
    out += ["</table>", ""]
    sec("youtube", p("YouTube · workflows and chapters", "YouTube · 工作流与章节"))
    for code in sorted(yt, key=lambda k: (-len(videos[k]["chapters"]), videos[k]["seconds"])):
        m = videos[code]
        url = video_url(code, records, videos)
        credit = m.get("credit", records[code]["source"]["credit"])
        tasks = list(m["chapters"].items())
        out.append("### [" + md(credit) + "](" + url + ") · " + length(m["seconds"]))
        out.append("")
        for child, start in tasks:
            r = records[child]
            tag = "▶ " + (length(start) + "　" if start else "")
            out.append(
                f"- [{tag}{r[lang]['title']}]({watch(url, start)}) · {r['apps']} · {MEDIUM[r['status']]} {OUTCOMES[r['status']][n]} · `{child}`"
            )
        out.append("")

    sec("bilibili", p("Bilibili · workflows and chapters", "B 站 · 工作流与章节"))
    block(sorted(bili, key=lambda k: (-len(videos[k]["chapters"]), -int(k[3:]))), show_topic=True)
    sec("short", p("X · under one minute", "X · 一分钟内短片"))
    block(sorted(short, key=lambda k: videos[k]["seconds"]), show_topic=True)
    sec("long", p("X · longer demos by task", "X · 按任务看长视频"))
    for key, name in TOPICS.items():
        codes = [code for code in long if records[code]["category"] == key]
        if codes:
            out += [f"### [{name[n]}]({readme}#{key})", ""]
            block(sorted(codes, key=lambda k: videos[k]["seconds"]))
    out += [
        p(
            "Video lengths come from platform metadata. Chapters use creator-provided times where available. We sampled selected clips. Other summaries rely on creator descriptions, chapters and original posts.",
            "时长来自平台元数据，时间点取自作者章节。部分短片已抽查关键画面，其余依据作者简介、章节和原帖整理。",
        ),
        "",
        p(
            "[← All cases](README.md) · [How to contribute](CONTRIBUTING.md)",
            "[← 返回案例库](README.zh-CN.md) · [参与贡献](CONTRIBUTING.md)",
        ),
        "",
    ]
    return "\n".join(out)


def load_reading():
    items = json.loads((ROOT / "data/reading.json").read_text(encoding="utf-8"))
    seen = set()
    for r in items:
        url = r["url"]
        u = urlparse(url)
        require(u.scheme == "https" and u.hostname and not u.username and not u.password, url)
        require(url not in seen and not re.search(r"[\s<>\\()]", url), url)
        require(r["section"] in READING_SECTIONS and r["credit"].strip(), url)
        for lang in ("en", "zh"):
            for key in ("title", "summary"):
                text = r[lang][key]
                require(text.strip() and not re.search(r"[\r\n<>]", text), url)
        seen.add(url)
    require({r["section"] for r in items} == set(READING_SECTIONS), "Missing reading section")
    return items


def reading_picks(items, lang):
    for section in READING_SECTIONS:
        item = next(r for r in items if r["section"] == section)
        yield f"- [{item[lang]['title']}]({item['url']}) · {item['credit']}"


def reading_index(records, videos, cn, reading):
    lang = "zh" if cn else "en"
    out = [
        "# Skydive 英文阅读" if cn else "# Reading about Skydive",
        "",
        "[← 案例库](README.zh-CN.md) · [视频](VIDEOS.zh-CN.md) · [English](READING.md)"
        if cn
        else "[← All cases](README.md) · [Videos](VIDEOS.md) · [简体中文](READING.zh-CN.md)",
        "",
        f"**{len(reading)} 篇英文原文**。下方标题概括各篇看点。多家媒体可能报道了同一场演示，分析文章和未实测的教程不计入案例数。"
        if cn
        else f"**{len(reading)} English sources.** Each link describes what to look for. Several writers attended the same briefing. Analysis and untested tutorials are excluded from the case count.",
        "",
        " / ".join(f"[{names[int(cn)]}](#{k})" for k, names in READING_SECTIONS.items()),
        "",
    ]
    for k, names in READING_SECTIONS.items():
        out += [f'<a name="{k}"></a>', "", "## " + names[int(cn)], ""]
        for item in reading:
            if k == item["section"]:
                t = item[lang]
                out += [f"**[{t['title']}]({item['url']})** · {item['credit']}<br>{t['summary']}", ""]
    out += [
        "[对照早期 CUA 与 Skydive](README.zh-CN.md#cua) · [推荐文章](CONTRIBUTING.md)"
        if cn
        else "[How Skydive differs from early CUA](README.md#cua) · [Suggest a read](CONTRIBUTING.md)",
        "",
    ]
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the checked-in reading lists are stale")
    args = parser.parse_args()
    records = load()
    videos = load_videos(records)
    reading = load_reading()
    for prefix, renderer in [("README", render), ("VIDEOS", video_index), ("READING", reading_index)]:
        for suffix, cn in [(".md", False), (".zh-CN.md", True)]:
            path = ROOT / (prefix + suffix)
            output = renderer(records, videos, cn, reading)
            if args.check:
                require(
                    output == path.read_text(encoding="utf-8"),
                    f"Run python3 tools/render.py to update {path.name}",
                )
            else:
                path.write_text(output, encoding="utf-8")
    print(f"{len(records)} cases · {len(videos)} videos · {len(PICKS) + len(ROBOT_PICKS)} featured · {len(reading)} reads")


if __name__ == "__main__":
    main()
