"""Validate public records and render both GitHub reading lists. Python 3.9+."""

import argparse
import datetime
import json
from collections import Counter
from html import escape
from pathlib import Path
import re
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
TOPICS = {
    "live": ("Live monitoring", "实时监听与跟随"),
    "guidance": ("On-screen guidance", "指点与教学"),
    "design": ("Design and diagrams", "视觉编辑与制图"),
    "media": ("Audio and video", "音视频制作"),
    "office": ("Office and communication", "办公与通信"),
    "research": ("Research and verification", "检索与核对"),
    "data": ("Data analysis", "数据与分析"),
    "development": ("Development and testing", "软件测试与开发"),
    "desktop": ("Desktop workflows", "桌面与服务操作"),
    "games": ("Games and spatial control", "游戏与空间控制"),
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
        require(
            set(item) == {"id", "category", "apps", "status", "en", "zh", "source"}, f"Fields on line {i}"
        )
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
    "SD-054": ("UI bug hunt", "找 Bug"),
    "SD-017": ("Rig a scorpion", "骨骼绑定"),
    "SD-049": ("Excel dashboard", "Excel 看板"),
    "SD-082": ("A stray $7", "多出的 $7"),
    "SD-091": ("Schedule a ski trip", "安排滑雪"),
    "SD-093": ("SVG to Keynote", "做幻灯片"),
}
# Put two distinctive examples in view. The rest are one click away.
LEADS = {
    "live": ("SD-001", "SD-113"),
    "guidance": ("SD-006", "SD-109"),
    "design": ("SD-011", "SD-013"),
    "media": ("SD-083", "SD-114"),
    "office": ("SD-104", "SD-029"),
    "research": ("SD-040", "SD-089"),
    "data": ("SD-049", "SD-081"),
    "development": ("SD-082", "SD-112"),
    "desktop": ("SD-062", "SD-117"),
    "games": ("SD-098", "SD-086"),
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
    return url + (f"&t={second}s" if second else "")


def length(seconds):
    m, s = divmod(seconds, 60)
    return f"{m}:{s:02}"


def md(s):
    return s.replace("_", r"\_").replace("[", r"\[").replace("]", r"\]")


def byline(r):
    s = r["source"]
    return s["platform"] + " · " + md(s["credit"].lstrip("@"))


def video_platform(url):
    return "YouTube" if urlparse(url).hostname == "www.youtube.com" else "X"


def source_group(r):
    return r["source"].get("session") or r["source"]["url"]


def load_videos(records):
    videos = json.loads((ROOT / "data/videos.json").read_text(encoding="utf-8"))
    seen = set()
    covered = set()
    for code, media in videos.items():
        require(code in records and set(media) <= {"seconds", "poster", "chapters", "url", "credit"}, code)
        require(type(media["seconds"]) is int and media["seconds"] > 0, code)
        url = video_url(code, records, videos)
        yt = re.fullmatch(r"https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})", url)
        if yt:
            require("chapters" in media and code in media["chapters"], code)
            require(("url" in media) == ("credit" in media), code)
            if "url" in media:
                require(records[code]["source"]["platform"] != "YouTube" and bool(media["credit"]), code)
            for child, start in media["chapters"].items():
                require(child in records and child not in covered, child)
                require(source_group(records[code]) == source_group(records[child]), child)
                require(child == code or records[child]["source"]["url"] == url, child)
                require(type(start) is int and 0 <= start < media["seconds"], child)
                covered.add(child)
        else:
            require(set(media) <= {"seconds", "poster"} and records[code]["source"]["platform"] == "X", code)
        require(url not in seen, f"Repeated video source for {code}")
        seen.add(url)
        if "poster" in media:
            if yt:
                require(media["poster"] == f"https://i.ytimg.com/vi/{yt[1]}/mqdefault.jpg", code)
            else:
                require(re.fullmatch(r"https://pbs\.twimg\.com/[\w./-]+\.jpg", media["poster"]), code)
    for code, r in records.items():
        if r["source"]["platform"] == "YouTube":
            require(code in covered, f"Unindexed YouTube case {code}")
    featured = set()
    for code in PICKS:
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


def gallery(records, videos, n):
    result = ["<table>"]
    codes = list(PICKS)
    for start in range(0, len(codes), 3):
        result.append("<tr>")
        for code in codes[start : start + 3]:
            title = escape(PICKS[code][n])
            key, start = clip_for(code, videos)
            video = videos[key]
            url = video_url(key, records, videos)
            href = escape(watch(url, start))
            credit = escape(video.get("credit", records[code]["source"]["credit"]))
            poster = escape(video["poster"])
            runtime = length(video["seconds"])
            label = "YT" if video_platform(url) == "YouTube" else "X"
            result.extend(
                [
                    '<td width="33%" valign="top">',
                    f'<a href="{href}" title="{credit}"><img src="{poster}" alt="{title} · {credit}" width="300"></a><br>',
                    f'<a href="{href}" title="{credit}"><strong>▶ {title}</strong></a><br>',
                    f"<code>{runtime}</code> {label}",
                    "</td>",
                ]
            )
        result.append("</tr>")
    return result + ["</table>"]


def render(records, videos, cn):
    rows = list(records.values())
    n = int(cn)
    lang = "zh" if cn else "en"
    counts = Counter(r["category"] for r in rows)
    index = "VIDEOS.zh-CN.md" if cn else "VIDEOS.md"
    nav = "#topics"
    dates = sorted(r["source"]["date"] for r in rows)

    def p(en, zh):
        return zh if cn else en

    issue = "https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml"
    chapters = {
        child: (code, time) for code, m in videos.items() for child, time in m.get("chapters", {}).items()
    }

    def case_link(r):
        code = r["id"]
        title = r[lang]["title"]
        link = r["source"]["url"]
        if code in chapters and r["source"]["platform"] == "YouTube":
            _, t = chapters[code]
            link = watch(link, t)
            title = "▶ " + title
        elif code in videos and code not in chapters:
            title = "▶ " + title
        extra = ""
        if code in chapters and r["source"]["platform"] != "YouTube":
            clip, t = chapters[code]
            extra = " · [▶ " + p("Watch", "视频") + "](" + watch(video_url(clip, records, videos), t) + ")"
        return f"**[{title}]({link})**" + extra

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
            "A community collection of [OpenAI Skydive](https://openai.com/index/meet-skydive/) use cases, videos, and firsthand reports. Each entry links to the original source and describes what worked, what failed, or where someone stepped in.",
            "[OpenAI Skydive](https://openai.com/index/meet-skydive/) 社区案例库，收录真实使用场景、演示视频和用户实测。每条案例都附原始出处，记录实际结果、遇到的问题和需要人工接手的地方。",
        ),
        "",
        p(
            f"**[{len(videos)} videos]({index})** · **[{len(rows)} cases]({nav})** · **[{len(blocked)} failures](#blocked)** · [How we curate](#method)",
            f"**[{len(videos)} 条视频]({index})** · **[{len(rows)} 个案例]({nav})** · **[{len(blocked)} 条遇阻](#blocked)** · [收录方法](#method)",
        ),
        "",
        *gallery(records, videos, n),
        "",
        p(
            f"[YouTube chapters]({index}#youtube) / [Under 1 min]({index}#short) / [All videos →]({index})",
            f"[YouTube 章节]({index}#youtube) / [一分钟内短片]({index}#short) / [全部视频 →]({index})",
        ),
        "",
        '<a name="topics"></a>',
        "",
        p("## Browse by task", "## 按任务浏览"),
        "",
        "| " + p("Create and collaborate | Research and control", "互动与创作 | 研究与操作") + " |",
        "|---|---|",
    ]
    keys = list(TOPICS)
    for a, b in zip(keys[:5], keys[5:]):
        out.append(f"| {topic(a)} | {topic(b)} |")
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

    section("blocked", p("Where it broke", "遇阻案例"))
    for r in blocked:
        out.append(f"- {case_link(r)} · {r[lang]['summary']} · *{byline(r)}*")
    out.append("")
    for cat, titles in TOPICS.items():
        here = [r for r in rows if r["category"] == cat]
        leads = LEADS[cat]
        rest = [r for r in reversed(here) if r["id"] not in leads]
        section(cat, titles[n] + f" · {len(here)}")
        for k in leads:
            out.append(line(records[k]))
        if rest:
            text = p(f"Explore {len(rest)} more cases", f"展开其余 {len(rest)} 个案例")
            out += ["", "<details>", f"<summary><strong>{text}</strong></summary>", ""]
            out.extend(line(r) for r in rest)
            out += ["", "</details>"]
        out += [
            "",
            p("[↑ Categories]", "[↑ 返回分类]")
            + f"({nav}) · "
            + p("[Video index]", "[视频索引]")
            + f"({index})",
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


def video_index(records, videos, cn):
    n = int(cn)
    lang = "zh" if cn else "en"

    def p(en, zh):
        return zh if cn else en

    yt = [k for k in videos if video_platform(video_url(k, records, videos)) == "YouTube"]
    clips = [k for k in videos if k not in yt]
    short = [k for k in clips if videos[k]["seconds"] < 60]
    long = [k for k in clips if videos[k]["seconds"] >= 60]

    def sec(key, title):
        out.extend([f'<a name="{key}"></a>', "", "## " + title, ""])

    out = [
        p("# Skydive on video", "# Skydive 视频索引"),
        "",
        p(
            "[← All cases](README.md) · [简体中文](VIDEOS.zh-CN.md)",
            "[← 返回案例库](README.zh-CN.md) · [English](VIDEOS.md)",
        ),
        "",
        p(
            f"**{len(videos)} original videos** / [{len(yt)} on YouTube](#youtube) / [{len(short)} under a minute](#short) / [{len(long)} longer clips](#long)",
            f"**{len(videos)} 条原片** / [YouTube · {len(yt)}](#youtube) / [一分钟内 · {len(short)}](#short) / [长视频 · {len(long)}](#long)",
        ),
        "",
        p(
            "Choose a chapter to jump to the action, or pick a short clip by runtime. Each source is listed once. Times beside creators are full video lengths.",
            "点击时间点直达对应操作，也可以按时长选短片。同一视频只收录一次，作者旁的时间为原片总时长。",
        ),
        "",
    ]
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

    def block(codes, show_topic=False):
        out.extend([p("| Length | Video and creator |", "| 时长 | 视频与作者 |"), "|---:|---|"])
        for code in sorted(codes, key=lambda k: videos[k]["seconds"]):
            r = records[code]
            title = r[lang]["title"]
            url = r["source"]["url"]
            credit = md(r["source"]["credit"].lstrip("@"))
            topic = f" · [{TOPICS[r['category']][n]}]({readme}#{r['category']})" if show_topic else ""
            out.append(
                f"| {length(videos[code]['seconds'])} | [▶ {title}]({url})<br>*{credit}* · `{code}`{topic} |"
            )
        out.append("")

    readme = "README.zh-CN.md" if cn else "README.md"
    sec("short", p("X · under one minute", "X · 一分钟内短片"))
    block(short, show_topic=True)
    sec("long", p("X · longer demos by task", "X · 按任务看长视频"))
    for key, name in TOPICS.items():
        codes = [code for code in long if records[code]["category"] == key]
        if codes:
            out += [f"### [{name[n]}]({readme}#{key})", ""]
            block(codes)
    out += [
        p(
            "Video lengths come from platform metadata. Chapters use creator-provided times where available. Descriptions, chapter listings and original posts inform the summaries. We have not reviewed every frame.",
            "时长来自平台元数据，时间点取自作者章节。摘要基于视频简介、章节和原帖，未逐帧核验全部内容。",
        ),
        "",
        p(
            "[← All cases](README.md) · [How to contribute](CONTRIBUTING.md)",
            "[← 返回案例库](README.zh-CN.md) · [参与贡献](CONTRIBUTING.md)",
        ),
        "",
    ]
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the checked-in reading lists are stale")
    args = parser.parse_args()
    records = load()
    videos = load_videos(records)
    for prefix, renderer in [("README", render), ("VIDEOS", video_index)]:
        for suffix, cn in [(".md", False), (".zh-CN.md", True)]:
            path = ROOT / (prefix + suffix)
            output = renderer(records, videos, cn)
            if args.check:
                require(
                    output == path.read_text(encoding="utf-8"),
                    f"Run python3 tools/render.py to update {path.name}",
                )
            else:
                path.write_text(output, encoding="utf-8")
    print(f"{len(records)} cases · {len(videos)} videos · {len(PICKS)} featured")


if __name__ == "__main__":
    main()
