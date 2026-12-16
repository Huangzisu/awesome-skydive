"""Validate public records and render the bilingual GitHub pages. Python 3.9+."""

import argparse
import datetime
import re
from collections import Counter
from html import escape
from itertools import zip_longest
from pathlib import Path
from urllib.parse import parse_qs, urlparse

if __package__:
    from . import work
else:
    import work

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = work.load_topics()
TOPICS = {key: (v["en"], v["zh"]) for key, v in CATEGORIES.items()}
CROSSWALK = work.Crosswalk()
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


require = work.require


def normalize_title(title):
    return re.sub(r"[\W_]+", "", title.casefold())


def source_key(url):
    """Compare native IDs across mirrors, tracking parameters and time links."""
    u = urlparse(url)
    host = (u.hostname or "").lower().removeprefix("www.")
    if host in {"x.com", "twitter.com", "mobile.twitter.com"}:
        match = re.search(r"/status/(\d+)", u.path)
        if match:
            return "x:" + match[1]
    if host in {"youtube.com", "m.youtube.com", "youtu.be"}:
        video = parse_qs(u.query).get("v", [u.path.rstrip("/").split("/")[-1]])[0]
        return "yt:" + video
    if host == "bilibili.com":
        return "bili:" + u.path.strip("/") + ":" + parse_qs(u.query).get("p", ["1"])[0]
    if host in {"reddit.com", "old.reddit.com"}:
        path = u.path.strip("/").split("/")
        if "comments" in path:
            path = path[path.index("comments") + 1:]
            if len(path) >= 3:
                return "reddit:" + path[0] + ":" + path[-1]
    query = [(k, v) for k, v in parse_qs(u.query).items()
             if not k.startswith("utm_") and k not in {"fbclid", "gclid"}]
    return host + u.path.rstrip("/") + str(sorted(query))


def load():
    lines = (ROOT / "data/cases.jsonl").read_text(encoding="utf-8").splitlines()
    return validate_records([work.parse(line) for line in lines])


def validate_records(items):
    records = {}
    seen = set()
    for i, item in enumerate(items, 1):
        fields = {"id", "category", "topic", "apps", "status", "en", "zh", "source"}
        if "work" in item:
            fields.add("work")
            CROSSWALK.validate(item["work"], item["id"])
        if item.get("category") == "robotics":
            fields.add("environment")
            require(item.get("environment") in ENVIRONMENTS, f"Robot environment on line {i}")
        require(set(item) == fields, f"Fields on line {i}")
        code = item["id"]
        require(re.fullmatch(r"SD-[0-9]{3,}", code) and code not in records
                and int(code[3:]) > 0 and code == f"SD-{int(code[3:]):03d}",
                f"Invalid or repeated ID {code}")
        require(item["category"] in TOPICS and item["status"] in OUTCOMES, code)
        require(item["topic"] in CATEGORIES[item["category"]]["topics"],
                f"Unknown topic {item['topic']} in {item['category']} for {code}")
        s = item["source"]
        require(set(s) - {"session"} == {"url", "date", "platform", "credit"}, code)
        require(datetime.date.fromisoformat(s["date"]).isoformat() == s["date"], f"Use YYYY-MM-DD for {code}")
        u = urlparse(s["url"])
        require(u.scheme == "https" and u.hostname and not u.username and not u.password, code)
        require(
            u.hostname not in {"localhost", "127.0.0.1", "::1"} and not re.search(r"[\s<>\\()]", s["url"]),
            code,
        )
        require(video_platform(s["url"]) in ("Blog", s["platform"]), f"Check source platform for {code}")
        if s["platform"] == "X":
            require(u.hostname == "x.com" and not u.query and not u.fragment
                    and re.fullmatch(r"/[A-Za-z0-9_]+/status/[0-9]+", u.path), code)
            require(s["credit"].lower() == "@" + u.path.split("/")[1].lower(), code)
        for lang in ["zh", "en"]:
            require(set(item[lang]) == {"title", "summary"}, code)
        for v in [item["apps"], *item["en"].values(), *item["zh"].values(), *s.values()]:
            require(work.plain(v) and "](" not in v and "![" not in v, f"Use plain text for {code}")
        for lang in ("en", "zh"):
            key = (source_key(s["url"]), lang, normalize_title(item[lang]["title"]))
            require(key not in seen, f"Duplicate source and {lang} title for {code}")
            seen.add(key)
        records[code] = item
    return records


# Keep featured titles short enough for a three-column GitHub gallery.
PICKS = {
    "SD-417": ("Knock down a virtual tower", "推倒它刚搭的积木塔"),
    "SD-424": ("Draw to a beatbox", "听口技画音响"),
    "SD-448": ("Two hearts left", "两颗心，切水桶灭火"),
    "SD-127": ("Mix a DJ set", "一起打碟"),
    "SD-159": ("Rename a live stream", "直播改名"),
    "SD-074": ("Play StarCraft II", "星际争霸"),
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
    "SD-414": (
        "✏️ Draw the next word",
        "✏️ 画图接龙",
        "Why draw a watermelon after an eggplant? In Japanese, nasu ends where suika begins. Each player has to recognize the previous sketch before drawing a reply.",
        "茄子后面为什么画西瓜？茄子读 nasu，西瓜读 suika。轮到谁，谁就要认出上一幅图，用日语尾音接着画。",
    ),
    "SD-381": (
        "🛒 Change an order",
        "🛒 下单前改口",
        "On a mirrored phone, Sharma changes how to pay, then drops two packs of cookies. At 25:18, in the middle of drawing the Mona Lisa, he says the order has arrived.",
        "手机镜像里的订单快结账了，作者改成货到付款，又让它删两包饼干。到 25:18，正画着蒙娜丽莎，作者说东西到了。",
    ),
    "SD-461": (
        "↩️ Resume the table",
        "↩️ 回去做表",
        "Feras starts a league table at 2:37 and asks for an Illustrator lesson at 7:04. He labels 8:24 as a return to the table on Skydive’s own initiative. The chapter list cannot rule out another prompt.",
        "作者在 2:37 开始做联赛表，7:04 改学 Illustrator 渐变。他把 8:24 标成助手自己回来接着做表。仅凭章节不能排除中间又提示过。",
    ),
    "SD-313": (
        "⏱️ Airbnb tic-tac-toe",
        "⏱️ 看房下棋",
        "At 20:10 the host is on photo 27 of 29. A six-move board stays on the left. On the right a two-second countdown has reached one.",
        "20:10 房源相册翻到第 27 张。左边井字棋盘已有六子，右边两秒倒计时跳到了 1。中间仍能看房。",
    ),
    "SD-350": (
        "🪟 Four windows",
        "🪟 四窗切换",
        "Watch the status switch from GeoGuessr to scrolling Shorts. At 24:36 the street-view guess is in. The runner is still on screen. The video is edited.",
        "留意顶部提示从猜地点变成刷 Shorts。到 24:36，右下角的街景有了结果，左下角的跑酷仍在继续。片子有剪辑。",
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
# Seek to the exchange inside longer chapters. X posts only support manual seeking.
LIVE_CUES = {"SD-381": 18 * 60 + 30, "SD-350": 23 * 60 + 39}
# These are points of interest inside recordings, independent of the creator's chapters.
REVIEW = {
    "SD-420": (23, "Test the timer", "验收倒计时",
               "Claude Code reports 41 passing tests. A real countdown ends with no visible Stop button. Watch the bug go back to Claude Code at 0:28. By 0:39 the button is there.",
               "Claude Code 报告 41 项单测通过，十秒倒计时一响，停止键却不见了。0:28 把问题交回 Claude Code。0:39 再试，停止键已经出现。"),
    "SD-422": (30, "Find the owl", "从缩略图找猫头鹰",
               "Look at the second thumbnail in the top row. The name starts out as an ID. By the last frame it reads フクロウ.jpeg, Japanese for owl.",
               "看 Finder 第一排第二张。文件名起先是一串编号，片尾改成了日语的「フクロウ.jpeg」。"),
    "SD-455": (78, "Compare two pictures", "两张图找不同",
               "Use the second recording. The counter stalls at 14/15. It reaches 15 at 1:28. The player says they gave hints for the last one or two differences.",
               "看第二段。进度卡在 14/15，到 1:28 才找齐。作者说，最后一两处是自己口头提示的。"),
    "SD-402": (110, "Spot a scroll bug", "检查页面切换",
               "Switch settings in AITuber OnAir. The new category opens halfway down the page. A note in the lower right points out why you might miss its heading.",
               "看右下角的提示。切换设置分类后，页面还停在原来的滚动位置。新分类的标题可能已经在屏幕外了。"),
    "SD-396": (11, "Mark a drawing", "圈注机械图",
               "Red for surface finish, blue for hole notes. On the second sheet, look for green circles around the geometric tolerances. This is a mock drawing.",
               "模拟图纸上，红圈是表面粗糙度，蓝圈是孔的加工说明。翻到第二页，几何公差框周围多了绿圈。"),
    "SD-410": (160, "Filter a map", "筛选统计地图",
               "A spoken change to the range filters the county map. At 4:24, hover reveals Butler County, Kansas. The values come from a Census query in R.",
               "用 R 取到美国人口普查局的数据后，作者口头改变价格区间，图上的县随之减少。4:24 悬停可见堪萨斯州巴特勒县。"),
    "SD-365": (165, "Catch a crop", "发现裁切",
               "The enlarged A slips out of frame at 2:50. Six seconds later it fits. The [creator](https://x.com/shinoko0000/status/2132776370262405151) credits Skydive with requesting the fix.",
               "放大 AI 后，2:50 字母 A 越界，六秒后回到画面里。[作者](https://x.com/shinoko0000/status/2132776370262405151)说助手自己发出了修正指令。"),
    "SD-360": (10, "Check the pivot", "核对透视表",
               "Find the 19-second recording in the article. At 0:10 the total is 2,296,000. At 0:18 compare the five bars with the rows.",
               "看文内 19 秒的录屏。0:10 合计为 2,296,000。0:18 对照表格检查五条横柱。"),
    "SD-310": (1465, "Check the edit", "验收修图",
               "The brief says 30% smaller. The assistant estimates 13% less width and 9% less height. Check item 9 of its recap.",
               "要求把狗缩小 30%。看复盘第九项，助手自估宽只缩了 13%、高只缩了 9%。"),
    "SD-319": (348, "Critique a cover", "评封面",
               "It gives the thumbnail 7.5/10. A face and a skydiver stand out. Where is the AI? The creator asks for a Mac and a cursor.",
               "助手给了 7.5 分。人脸和跳伞都醒目，AI 在哪儿？作者接着要求加一台 Mac 和光标。"),
    "SD-330": (108, "Explain a photo", "看图讲解",
               "Follow the yellow line into the Seagull Nebula. At 2:10 a diagram appears beside the photo.",
               "顺着黄线找海鸥星云。2:10，照片旁出现一张解释形成过程的示意图。"),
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
    "live": ("SD-417", "SD-450", "SD-414", "SD-334"),
    "robotics": ("SD-226", "SD-228", "SD-229", "SD-078"),
    "guidance": ("SD-330", "SD-356"),
    "design": ("SD-454", "SD-128"),
    "services": ("SD-381", "SD-238"),
    "engineering": ("SD-194", "SD-199", "SD-421"),
    "media": ("SD-127", "SD-344"),
    "office": ("SD-104", "SD-029"),
    "research": ("SD-422", "SD-411", "SD-248"),
    "data": ("SD-410", "SD-326", "SD-237"),
    "development": ("SD-420", "SD-402", "SD-266"),
    "desktop": ("SD-355", "SD-165"),
    "games": ("SD-448", "SD-455", "SD-129"),
}
# Follow-ups clarify an existing task. They add neither a case nor an indexed video.
FOLLOWUPS = {
    "SD-021": ("Sharma’s Final Cut Pro chapter", "作者的 Final Cut Pro 完整章节",
               "https://www.youtube.com/watch?v=ufDPeZyYPAo&t=232s"),
    "SD-051": ("Sharma compares topics in the channel data", "按选题重新整理频道数据",
               "https://www.youtube.com/watch?v=ufDPeZyYPAo&t=451s"),
    "SD-097": ("I Love Me · excerpt credited by the filmmakers", "《I Love Me》片方署名的剪辑片段",
               "https://x.com/THE_GOOD_BAD_X/status/2132643427216969999"),
    "SD-248": ("Presenter’s cross-post, itinerary at 5:45", "作者同步版，5:45 看行程看板",
               "https://x.com/xiaohuiyuan/status/2132799766807355847"),
    "SD-268": ("Annie Ma on automatic pauses", "Annie Ma 说明暂停时机",
               "https://x.com/annietma/status/2132596864444928159"),
    "SD-332": ("Player’s reconstruction", "玩家整理的对话记录",
               "https://gist.github.com/mtklein/2f0c84c25202bc872beb7d8a2af04ba0"),
    "SD-333": ("Test log and operator attribution", "测试日志及操作者记录",
               "https://github.com/Hooraydaydayup/skydive2robot/blob/main/test/general_pickup/acceptance.json"),
    "SD-339": ("Published clip", "原帖片段",
               "https://x.com/AlexFinn/status/2132624959583461882"),
    "SD-345": ("Nimrod’s full match and voice-over note", "Nimrod 的完整对局与配音说明",
               "https://www.youtube.com/watch?v=UhvI0QAg4No"),
    "SD-348": ("Author on the second display", "作者关于扩展屏的回复",
               "https://x.com/reach_vb/status/2132601974558454211"),
    "SD-354": ("Creator on demonstrating an edit", "作者说明如何先做示范",
               "https://www.reddit.com/r/ChatGPT/comments/1ylku3a/i_let_chatgpt_take_over_my_computer_with_openai/"),
    "SD-365": ("Creator on the correction", "作者解释谁发出了修正指令",
               "https://x.com/shinoko0000/status/2132776370262405151"),
    "SD-366": ("Creator on the voice-over", "作者说明后配旁白",
               "https://x.com/tonari_ai_memo/status/2132768360173564098"),
    "SD-372": ("Post visible at 0:45", "实拍原帖 · 0:45",
               "https://x.com/binhara/status/2132639786749792432"),
    "SD-417": ("Try the depth control", "试试作者的深度滑杆", "https://skydive.h4nk.com/"),
    "SD-418": ("Player’s account", "作者复盘", "https://skydive.h4nk.com/"),
    "SD-419": ("Creator’s original comment", "作者原始说明", "https://news.ycombinator.com/item?id=50907195"),
    "SD-424": ("Daichi’s longer video", "Daichi 的长版视频", "https://www.youtube.com/watch?v=ol4G_cK59A0"),
    **{f"SD-{n}": ("Korean viewing notes", "韩文观片记录", "https://itcollectors.com/chatgpt-skydive-how-to-use/")
       for n in (434, 435, 436)},
    "SD-447": ("Player on late-game combat", "作者复盘后期战斗", "https://x.com/huntertcarver/status/2132628964724424949"),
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
    if not second or video_platform(url) not in ("YouTube", "Bilibili"):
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
    return {"www.youtube.com": "YouTube", "www.bilibili.com": "Bilibili", "x.com": "X"}.get(urlparse(url).hostname, "Blog")


def source_group(r):
    return r["source"].get("session") or r["source"]["url"]


def load_videos(records):
    return validate_videos(records, work.read_json(ROOT / "data/videos.json"))


def validate_videos(records, videos):
    seen = set()
    covered = set()
    for code, media in videos.items():
        require(code in records and set(media) <= {"seconds", "poster", "chapters", "url", "credit", "attachment", "timing", "embedded"}, code)
        require(type(media["seconds"]) is int and media["seconds"] > 0, code)
        url = video_url(code, records, videos)
        yt = re.fullmatch(r"https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})", url)
        bili = re.fullmatch(r"https://www\.bilibili\.com/video/BV[A-Za-z0-9]{10}(?:\?p=[1-9]\d*)?", url)
        if "timing" in media:
            require(yt and media["timing"] == "observed" and "chapters" in media, f"Check cue origin for {code}")
        if "embedded" in media:
            require(set(media) <= {"seconds", "embedded", "attachment"} and media["embedded"] is True, code)
            source = records[code]["source"]
            require(video_platform(url) == "Blog" and source["platform"] not in {"X", "YouTube", "Bilibili"}, code)
        elif yt or bili:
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
            require(child == code or records[child]["source"]["url"] in
                    {url, records[code]["source"]["url"]}, f"Unrelated recording for {child}")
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
    require(set(LEADS) == set(TOPICS), "Check category leads")
    for cat, codes in LEADS.items():
        require(len(set(codes)) == len(codes) and all(records[c]["category"] == cat for c in codes), cat)
    for code, (en, zh, url) in FOLLOWUPS.items():
        require(code in records and en and zh and url.startswith("https://"), f"Check follow-up for {code}")
    require(set(LIVE_CUES) <= set(REALTIME), "Unlisted live cue")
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
            start = LIVE_CUES.get(code, start)
            require(0 <= start < videos[key]["seconds"], f"Check live timestamp for {code}")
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
        platform = records[key]["source"]["platform"] if videos[key].get("embedded") else video_platform(url)
        time = f" · {length(t)}" if t else ""
        lines.append(f"| **[{entry[n+1]}]({watch(url, t)})**<br>{platform}{time} | {entry[n+3]} |")
    return lines + [""]


# The directory groups named interfaces, independently of the task categories.
# Keep these as exact app labels. A single task may visit several interfaces.
APP_SECTIONS = {
    "images": ("Photos and design", "查图与设计", (
        "Adobe Illustrator", "Affinity", "Blender", "Canva", "Excalidraw", "Figma",
        "Freeform", "Google Flow", "Google Photos", "Lightroom", "Microsoft Paint", "Studio website builder",
        "Photo Booth", "Photos", "Photoshop", "tldraw", "Kleki", "Meshy", "Pixelmator Pro", "Preview",
        "Stampin", "Topaz Gigapixel", "ウェブポ",
    )),
    "video": ("Video and streaming", "视频与直播", (
        "CapCut", "DaVinci Resolve", "Descript", "Filmora", "Final Cut Pro", "iMovie",
        "Kdenlive", "OBS", "Premiere Pro", "QuickTime Player", "Screen Studio", "Higgsfield", "Kling",
        "Twitch", "YouTube", "YouTube Live", "YouTube Shorts", "YouTube Studio", "AITuber OnAir", "Frame.io", "VODForge", "剪映",
    )),
    "audio": ("Music and voice", "音乐与语音", (
        "Ableton Live", "Apple Music", "BlackHole", "DJ decks", "ElevenLabs",
        "ElevenLabs Music", "FL Studio", "GarageBand", "Logic Pro", "MuseScore",
        "ClipVision Studio", "Guitoro", "Spotify", "Suno", "Virtual piano",
    )),
    "work": ("Documents and data", "文档与数据", (
        "Apple Numbers", "Excel", "Google Docs", "Google Drive", "Google Sheets",
        "Google Slides", "Keynote", "Notes", "Pages", "PowerPoint", "QuickBooks Online",
        "TextEdit", "TradingView", "Word", "CoinGlass", "Linden", "Calendar", "Jedit", "TechnoEdge CMS",
        "Calculator", "Positron", "R", "tidycensus", "WPS Office",
    )),
    "messages": ("Messaging and social", "通信与社区", (
        "Discord", "Feishu", "Gmail", "Google Calendar", "Google Meet", "KakaoTalk",
        "Messages", "Notion Calendar", "OrcaBot", "Reddit", "Slack", "Threads",
        "Hacker News", "LINUX DO", "Naver Blog", "backspace.fm", "note", "WeChat", "WhatsApp", "X", "X Analytics",
        "FaceTime", "LINE", "Typefully", "Zoom",
    )),
    "lookup": ("Search, maps and services", "检索、地图与服务", (
        "Airbnb", "Al Jazeera", "Amazon", "Google Maps", "Google Search",
        "Axios", "BBC", "Blinkit", "Google Flights", "The Guardian", "The New York Times", "The Washington Post", "Zocdoc",
        "DoorDash", "Fast.com", "Google Reviews", "Japan Airlines", "Jeju Air", "Korean Air", "Oregon Coast Trail",
        "Japan Meteorological Agency", "NASA APOD", "NBS website",
        "Nuremberg Opera seating chart", "PAN application portal", "Renfe",
        "Northline demo form", "SUUMO", "Swiggy", "Target", "TripMate", "Turo", "Umai Eats", "Wikipedia", "ふれんず BtoB",
    )),
    "coding": ("Code and AI tools", "开发与 AI 工具", (
        "AlgoLab", "Amp for Mac", "Apple Intelligence", "ChatGPT", "Claude", "Claude Code", "Codex",
        "Gemini", "Gemini Notebook", "GitHub", "GitHub Actions", "Google Antigravity", "Google Cloud", "Linear", "Sora",
        "T3 Code", "Terminal", "Unreal Engine", "VibeBar", "VS Code", "Clock Replica", "WebXR", "Lolipop! web hosting",
    )),
    "machines": ("Engineering and robotics", "工程与机器人", (
        "AutoCAD", "Bambu Studio", "FreeCAD", "JLC EDA", "KLayout", "LTspice", "MolmoAct2 · YAM", "Panda Bench", "RP1 simulator",
        "Procore", "RoboDojo", "Robot Use · Server assembly", "RoboTwin 2.0",
        "Runtime · robot arm", "SolidCraft", "Sonny · 6-DOF control", "sysid.tools", "Unitree G1",
    )),
    "assist": ("Speech and accessibility", "语音与辅助功能", (
        "BUSY Bar", "Dive Bar", "Hey Skydive", "macOS Live Speech", "Siri", "Skydive Speech",
        "VoiceOver", "WeChat Input", "EnviousWispr Local",
    )),
    "desktop": ("Desktop and remote control", "桌面与跨设备", (
        "Activity Monitor", "AirDrop", "AirPods", "AltTab", "Android screen mirroring", "App Store", "Chrome Remote Desktop", "Finder",
        "Meta Quest", "Raycast", "Xbox Remote Play",
        "Chrome", "Dock", "iCloud Drive", "iPhone Mirroring", "macOS Screen Sharing", "Moonlight", "Pop!_OS",
        "Remote Buddy", "Remote Desktop", "Screens 5", "Shortcuts", "Spotlight",
        "Safari", "Skydive Remote", "System Settings", "UU Remote", "Windows File Explorer",
    )),
    "play": ("Games and live controls", "游戏与动态操控", (
        "2048", "Baldur’s Gate 3", "Chess.com", "Chrome Dino", "Civilization VI", "Clash Royale",
        "Balatro", "Celeste", "Fiftieth Floor", "Gamer Physical Clinic", "League of Legends", "Spot the Diff · Dream Style",
        "Drawize", "FPVSIM (browser)", "GeForce NOW", "GeoGuessr", "Hearthstone", "Chess", "NYT Games",
        "Minecraft", "Minesweeper", "Mobalytics", "Slay the Spire", "StarCraft II",
        "Teamfight Tactics", "TFT mobile", "The World’s Hardest Game", "World of Warcraft",
        "Blue Archive", "Cyberpunk 2077", "Ellie", "Find Pekora", "Genshin Impact Cloud", "GTA 6",
        "Hearthline", "Little War Game", "Mahjong Soul", "Marchwire", "Medieval II: Total War", "Moon Goons",
        "Plants vs. Zombies", "Pool Champs", "Reversi", "Rome: Total War Remastered", "Snake", "Snake.io",
        "Quito Drive", "Sudoku", "TypeRacer", "Wuthering Waves", "Zenless Zone Zero",
    )),
}
APP_ALIASES = {
    "ChatGPT for macOS": "ChatGPT", "ChatGPT image editing": "ChatGPT",
    "Illustrator": "Adobe Illustrator", "Numbers": "Apple Numbers", "Slides": "Google Slides",
    "Freeform (iPad + Mac)": "Freeform", "WeChat for Mac": "WeChat",
    "Remote desktop": "Remote Desktop", "macOS settings": "System Settings",
    "macOS Accessibility settings": "System Settings",
    "Zenless Zone Zero (cloud gaming in a browser)": "Zenless Zone Zero",
}


def grouped_apps(records):
    names = [name for _, _, apps in APP_SECTIONS.values() for name in apps]
    result = {name: [] for name in names}
    require(len(names) == len(result), "Duplicate directory label")
    require(set(APP_ALIASES.values()) <= set(names), "Unknown app alias target")
    for code, r in records.items():
        # A search for X must not match Excel.
        labels = r["apps"]
        parts = [labels] if labels in APP_ALIASES else labels.split(" + ")
        for name in dict.fromkeys(APP_ALIASES.get(part, part) for part in parts):
            if name in result:
                result[name].append(code)
    for name, codes in result.items():
        require(codes, f"No case for {name} in the app directory")
    return result


def work_nav(cn):
    if cn:
        return "[按职业](OCCUPATIONS.zh-CN.md) · [按行业](INDUSTRIES.zh-CN.md)"
    return "[Occupations](OCCUPATIONS.md) · [Industries](INDUSTRIES.md)"


def work_index(records, videos, cn, industry):
    lang = "zh" if cn else "en"
    n = int(cn)

    def entry(code):
        r = records[code]
        link = r["source"]["url"]
        key, t = clip_for(code, videos)
        tag = ""
        if key in videos:
            url = video_url(key, records, videos)
            if url == link:
                link = watch(url, t)
                tag = "▶ "
        env = ENVIRONMENTS[r["environment"]][n] + " · " if "environment" in r else ""
        return (f"{env}[{tag}{r[lang]['title']}]({link}) · {OUTCOMES[r['status']][n]} · "
                f"{byline(r)} · `{code}`")

    return CROSSWALK.codes(records).directory(cn, industry, entry)


def app_index(records, videos, cn, reading):
    n = int(cn)
    lang = "zh" if cn else "en"
    apps = grouped_apps(records)
    unique = {code for codes in apps.values() for code in codes}

    def p(en, zh):
        return zh if cn else en

    def entry(code):
        r = records[code]
        key, t = clip_for(code, videos)
        link = r["source"]["url"]
        tag = ""
        author = byline(r)
        if key in videos:
            media = videos[key]
            url = video_url(key, records, videos)
            link = watch(url, t)
            if "credit" in media:
                author = video_platform(url) + " · " + md(media["credit"].lstrip("@"))
            cue = clip_label(media, cn) or (length(t) if t else "")
            tag = "▶ " + (cue + " " if cue else "")
        status = r["status"]
        return (f"[{tag}{r[lang]['title']}]({link})<br>"
                f"{MEDIUM[status]} {OUTCOMES[status][n]} · {author} · `{code}`")

    out = [
        '<a name="directory"></a>', "",
        p("# Skydive by app", "# 按应用找 Skydive 案例"), "",
        work_nav(cn) + " · " + p("[← All cases](README.md) · [Videos](VIDEOS.md) · [简体中文](APPS.zh-CN.md)",
          "[← 全部案例](README.zh-CN.md) · [视频](VIDEOS.zh-CN.md) · [English](APPS.md)"), "",
        p(f"**{len(apps)} apps and interfaces · {len(unique)} distinct tasks**",
          f"**{len(apps)} 个应用与界面 · {len(unique)} 项不同任务**"), "",
        p("Search with ⌘F or Ctrl+F. Cross-app tasks appear under each app with the same ID. ▶ links to a video or the article hosting it.",
          "用 ⌘F 或 Ctrl+F 搜软件名。跨应用任务沿用同一编号。▶ 打开原片或带录屏的原文。"), "",
    ]
    for key, section in APP_SECTIONS.items():
        names = section[2]
        sample = sorted(names, key=lambda name: -len(apps[name]))[:3]
        out.append(f"- **[{section[n]}](#{key})** · {len(names)}　{' / '.join(sample)}")
    out += ["", p("X times are manual cues. Outcomes apply to the whole task. [How to read the labels](README.md#method)",
                  "X 需手动定位。状态对应整项任务。[如何理解结果](README.zh-CN.md#method)")]
    for key, section in APP_SECTIONS.items():
        out += ["", f'<a name="{key}"></a>', "", "## " + section[n], "",
                p("| App or interface | Original demos and reports |", "| 应用或界面 | 原始演示与实测 |"), "|---|---|"]
        for name in sorted(section[2], key=str.casefold):
            examples = "<br><br>".join(entry(code) for code in reversed(apps[name]))
            out.append(f"| **{md(name)}** | {examples} |")
        out += ["", p("[↑ Directory](#directory)", "[↑ 返回应用目录](#directory)")]
    return "\n".join(out + [""])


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

    issue = work.ISSUE
    coverage = CROSSWALK.codes(records)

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
        more = FOLLOWUPS.get(r["id"])
        followup = f" · [{more[n]}]({more[2]})" if more else ""
        return (
            f"- {case_link(r)} · {MEDIUM[status]} {OUTCOMES[status][n]}<br>"
            f"{r[lang]['summary']}<br>{r['apps']} · *{byline(r)}* · `{r['id']}`{followup}"
        )

    blocked = [r for r in rows if r["status"] == "blocked"]
    out = [
        "# ![Awesome Skydive](assets/awesome-skydive.svg)",
        "",
        p("[简体中文](README.zh-CN.md)", "[English](README.md)")
        + p(" · **[Occupations](OCCUPATIONS.md)** · **[Industries](INDUSTRIES.md)** · [Tasks](#topics) · [Apps](APPS.md)",
            " · **[按职业](OCCUPATIONS.zh-CN.md)** · **[按行业](INDUSTRIES.zh-CN.md)** · [按任务](#topics) · [按应用](APPS.zh-CN.md)")
        + " · "
        + p("[Submit a case]", "[提交案例]")
        + f"({issue}) · "
        + p("[Get the data]", "[数据]")
        + "(data/cases.jsonl)" + p(" · [Contribute](CONTRIBUTING.md)", " · [贡献指南](CONTRIBUTING.zh-CN.md)"),
        "",
        p(
            "Community examples of [OpenAI Skydive](https://openai.com/index/meet-skydive/). Follow the original demos and firsthand accounts to see what people tried, where they stepped in and how it ended.",
            "[OpenAI Skydive](https://openai.com/index/meet-skydive/) 社区案例库。跟着原始演示和一手记录，看大家尝试了什么、何时接手、最后发生了什么。",
        ),
        "",
        p(
            f"**[{len(rows)} cases]({nav})** · **[{len(videos)} videos]({index})** · **[{len(reading)} reads]({articles})** · [{len(blocked)} failures](#blocked)",
            f"**[案例 {len(rows)}]({nav})** · **[视频 {len(videos)}]({index})** · **[文章 {len(reading)}]({articles})** · [遇阻 {len(blocked)}](#blocked)",
        ) + p(" · [🤖 Robotics](#robotics) · [🔎 Search & review](#find-and-check)",
              " · [🤖 机器人与具身智能](#robotics) · [🔎 查找与审查](#find-and-check)"),
        "",
        *gallery(records, videos, n),
        "",
        p(
            f"[Live interaction](#realtime) · [What changed?](#cua) · [Three short clips]({index}#moments) · [All videos]({index})　↗ YouTube chapter",
            f"[实时互动](#realtime) · [和早期 CUA 有什么不同](#cua) · [三个瞬间]({index}#moments) · [视频索引]({index})　↗ 直达 YouTube 章节",
        ),
        "",
        *coverage.families_with_links(cn),
        *realtime_demos(records, videos, cn),
        p(
            f"**[▶ Watch the guess change]({records['SD-073']['source']['url']})**　At 0:08 it types *wine glass*. A few strokes later it tries *hourglass*. At 0:12 the game accepts it.",
            f"**[▶ 再看这 {videos['SD-073']['seconds']} 秒]({records['SD-073']['source']['url']})**　0:08 猜酒杯，画面多了几笔，0:10 改猜沙漏，0:12 答对了。",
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
            "[OpenAI tested GPT‑6.1 Terra in both interfaces](https://openai.com/index/meet-skydive/). On OSWorld 2.1, task time fell from about 11 minutes to 2 at similar accuracy. A separate test measured how quickly the model clicked in response to new information. Skydive was 17× faster on Default and 26× on Fastest, compared with ChatGPT computer use on Fast.",
            "[OpenAI 用同一个 GPT‑6.1 Terra 测了两种界面](https://openai.com/index/meet-skydive/)。在 OSWorld 2.1 上，每题耗时从约 11 分钟降到 2 分钟，准确率相近。另一项测试单独测量从看到新信息到点击的反应速度。相比 ChatGPT 电脑操作的 Fast 档，Skydive 的 Default 档快 17 倍，Fastest 档快 26 倍。",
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
        p(f"Every case has one primary task. Browse {len(TOPICS)} groups and {sum(len(v['topics']) for v in CATEGORIES.values())} subtopics, or [find a job or industry](#work).",
          f"每个案例只归入一个主要任务。共 {len(TOPICS)} 组、{sum(len(v['topics']) for v in CATEGORIES.values())} 个细分主题。也可[按职业或行业找](#work)。"),
        "",
        "| " + p("Interaction and daily work | Design, engineering and controls", "互动与日常任务 | 创作、工程与操作") + " |",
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
            spotlight = [records[k] for k in leads if records[k].get("environment") == env]
            out.extend(line(r) for r in spotlight)
            if spotlight:
                out.append("")
            for slug, labels in CATEGORIES[cat]["topics"].items():
                subset = [r for r in reversed(group) if r["topic"] == slug and r["id"] not in leads]
                if not subset:
                    continue
                text = f"{labels[n]} · {len(subset)}"
                out += ["<details>", f"<summary><strong>{escape(text)}</strong></summary>", ""]
                out.extend(line(r) for r in subset)
                out += ["", "</details>", ""]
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
            f"欢迎[提交案例]({issue})或[发起 Pull Request](CONTRIBUTING.zh-CN.md)。请附公开来源与实际结果，尤其欢迎失败案例和勘误。",
        ),
        "",
        p(
            "Independent community project, unaffiliated with OpenAI. The [MIT license](LICENSE) covers original code and editorial material. Linked posts and media belong to their authors. [O*NET data credits and CC BY 4.0](data/onet/README.md).",
            "本项目由社区独立维护，与 OpenAI 无隶属关系。[MIT 许可证](LICENSE)适用于仓库内的原创代码和编辑内容。外链原帖与媒体归原作者所有。[O*NET 数据署名与 CC BY 4.0 许可](data/onet/README.md)。",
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
    embedded = [k for k, m in videos.items() if m.get("embedded")]
    robots = [k for k in x_clips if records[k]["category"] == "robotics"]
    clips = [k for k in x_clips if k not in robots]
    short = [k for k in clips if videos[k]["seconds"] < 60]
    long = [k for k in clips if videos[k]["seconds"] >= 60]

    def sec(key, title):
        out.extend([f'<a name="{key}"></a>', "", "## " + title, ""])

    out = [
        p("# Skydive on video", "# Skydive 视频索引"),
        "",
        work_nav(cn) + " · " + p(
            "[← All cases](README.md) · [Browse by app](APPS.md) · [Reading list](READING.md) · [简体中文](VIDEOS.zh-CN.md)",
            "[← 返回案例库](README.zh-CN.md) · [按应用查找](APPS.zh-CN.md) · [英文阅读](READING.zh-CN.md) · [English](VIDEOS.md)",
        ),
        "",
        p(
            f"**{len(videos)} original videos** / [🤖 Robotics · {len(robots)}](#robotics) / [YouTube · {len(yt)}](#youtube) / [Bilibili · {len(bili)}](#bilibili) / [Other X shorts · {len(short)}](#short) / [Longer X clips · {len(long)}](#long)",
            f"**{len(videos)} 条原片** / [🤖 机器人 · {len(robots)}](#robotics) / [YouTube · {len(yt)}](#youtube) / [B 站 · {len(bili)}](#bilibili) / [其他 X 短片 · {len(short)}](#short) / [X 长视频 · {len(long)}](#long)",
        ) + (f" / [{p('In articles', '文内录屏')} · {len(embedded)}](#embedded)" if embedded else ""),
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
        cue = p(" · times from footage", " · 按画面定位") if m.get("timing") == "observed" else ""
        out.append("### [" + md(credit) + "](" + url + ") · " + length(m["seconds"]) + cue)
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
    if embedded:
        sec("embedded", p("Recordings in the original articles", "原文内嵌录屏"))
        block(embedded, show_topic=True)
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
            "Durations come from platform metadata. YouTube entries use creator chapters or, where marked, times we located in the footage. We sampled selected clips. Other summaries rely on descriptions, chapters and original posts.",
            "时长来自平台元数据。YouTube 优先采用作者章节，标有「按画面定位」的时间点来自抽查画面。其余摘要依据作者简介、章节和原帖整理。",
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
    items = work.read_json(ROOT / "data/reading.json")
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
        work_nav(cn) + " · [← 案例库](README.zh-CN.md) · [按应用查找](APPS.zh-CN.md) · [视频](VIDEOS.zh-CN.md) · [English](READING.md)"
        if cn
        else work_nav(cn) + " · [← All cases](README.md) · [Browse by app](APPS.md) · [Videos](VIDEOS.md) · [简体中文](READING.zh-CN.md)",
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
        "另看[交互设计师](https://x.com/Gavmn/status/2132557245913395223) Cameron Burgess 的[设计展示](https://x.com/supercgeek/status/2132564401391869975)。0:14，箭头指着快速选择工具，旁边写着如何给樱花枝条加蒙版。片中没有展示抠图结果。"
        if cn
        else "Also watch [interaction designer](https://x.com/Gavmn/status/2132557245913395223) Cameron Burgess’s [design reel](https://x.com/supercgeek/status/2132564401391869975). At 0:14 an arrow points to Quick Selection beside instructions for masking a cherry branch. The reel does not show the finished mask.",
        "",
        "[对照早期 CUA 与 Skydive](README.zh-CN.md#cua) · [推荐文章](CONTRIBUTING.md)"
        if cn
        else "[How Skydive differs from early CUA](README.md#cua) · [Suggest a read](CONTRIBUTING.md)",
        "",
    ]
    return "\n".join(out)


def topic_guide():
    out = ["# Task categories · 任务分类", "",
           "[Contribute](../CONTRIBUTING.md) · [贡献指南](../CONTRIBUTING.zh-CN.md)", "",
           "Choose one category and a topic from the same row group. "
           "Job and industry labels are optional. 选一个主类和该类内的细分主题。职业、行业标签可选。", ""]
    for cat, spec in CATEGORIES.items():
        out += [f"## {spec['en']} · {spec['zh']}", "",
                f"`category` → `{cat}`", "", spec["guide"]["en"], "", spec["guide"]["zh"], "",
                "| `topic` | English | 中文 |", "|---|---|---|"]
        for key, (en, zh) in spec["topics"].items():
            out.append(f"| `{key}` | {en} | {zh} |")
        out.append("")
    return "\n".join(out)


def pages(records, videos, reading):
    output = {"data/TOPICS.md": topic_guide()}
    for suffix, cn in [(".md", False), (".zh-CN.md", True)]:
        for prefix, renderer in [("README", render), ("VIDEOS", video_index),
                                 ("READING", reading_index), ("APPS", app_index)]:
            output[prefix + suffix] = renderer(records, videos, cn, reading)
        for prefix, industry in [("OCCUPATIONS", False), ("INDUSTRIES", True)]:
            output[prefix + suffix] = work_index(records, videos, cn, industry)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on stale generated pages")
    args = parser.parse_args()
    records = load()
    videos = load_videos(records)
    reading = load_reading()
    for name, output in pages(records, videos, reading).items():
        path = ROOT / name
        if args.check:
            require(path.is_file() and output == path.read_text(encoding="utf-8"),
                    f"Run python3 tools/render.py to update {name}")
        else:
            path.write_text(output, encoding="utf-8")
    stats = CROSSWALK.codes(records)
    print(f"{stats.direct_families} job families with direct matches · "
          f"{stats.direct_roles} occupations · {len(stats.tasks)} tasks · "
          f"{stats.work_sectors} industries with work-side cases")
    print(f"{len(records)} cases · {len(videos)} videos · {len(PICKS) + len(ROBOT_PICKS)} featured · {len(reading)} reads")


if __name__ == "__main__":
    main()
