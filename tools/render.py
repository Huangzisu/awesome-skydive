"""Validate public records and render the bilingual GitHub pages. Python 3.9+."""

import argparse
import datetime
import re
from collections import Counter
from html import escape
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse

if __package__:
    from . import catalog
else:
    import catalog

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://wanli-lee.github.io/awesome-skydive/"
GUIDES = catalog.read_json(ROOT / "site" / "guides.json")
CATEGORIES = catalog.load_topics()
NAVIGATION = catalog.load_navigation(CATEGORIES)
LEADS = {key: picks for section in NAVIGATION.values() for key, picks in section["categories"].items()}
TOPICS = {key: (CATEGORIES[key]["en"], CATEGORIES[key]["zh"]) for key in LEADS}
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


require = catalog.require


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
    if host in {"bilibili.com", "m.bilibili.com"}:
        return "bili:" + u.path.strip("/") + ":" + parse_qs(u.query).get("p", ["1"])[0]
    if host == "redd.it" and u.path.strip("/"):
        return "reddit:" + u.path.strip("/")
    if host in {"reddit.com", "old.reddit.com", "m.reddit.com"}:
        path = u.path.strip("/").split("/")
        if "comments" in path:
            path = path[path.index("comments") + 1:]
            if path:
                comment = path[-1] if len(path) >= 3 else parse_qs(u.query).get("comment", [""])[0]
                return "reddit:" + path[0] + (":" + comment if comment else "")
    query = [(k, v) for k, v in parse_qs(u.query).items()
             if not k.startswith("utm_") and k not in {"fbclid", "gclid"}]
    return host + u.path.rstrip("/") + str(sorted(query))


def load():
    lines = (ROOT / "data/cases.jsonl").read_text(encoding="utf-8").splitlines()
    return validate_records([catalog.parse(line) for line in lines])


def validate_records(items):
    records = {}
    seen = set()
    for i, item in enumerate(items, 1):
        fields = {"id", "category", "topic", "apps", "status", "en", "zh", "source"}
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
        require(set(s) - {"session", "unavailable"} == {"url", "date", "platform", "credit"}, code)
        require(datetime.date.fromisoformat(s["date"]).isoformat() == s["date"], f"Use YYYY-MM-DD for {code}")
        if "unavailable" in s:
            checked = datetime.date.fromisoformat(s["unavailable"])
            require(checked.isoformat() == s["unavailable"] and s["date"] <= s["unavailable"],
                    f"Invalid date of source check for {code}")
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
            require(catalog.plain(v) and "](" not in v and "![" not in v, f"Use plain text for {code}")
        for lang in ("en", "zh"):
            key = (source_key(s["url"]), lang, normalize_title(item[lang]["title"]))
            require(key not in seen, f"Duplicate source and {lang} title for {code}")
            seen.add(key)
        records[code] = item
    return records


# Keep featured titles short enough for a three-column GitHub gallery.
PICKS = {
    "SD-074": ("Play StarCraft II", "星际争霸 II"),
    "SD-127": ("DJ together", "人机打碟"),
    "SD-256": ("Switch guitar styles", "吉他换风格"),
    "SD-559": ("Retry a grab", "重抓纸团"),
    "SD-803": ("Find a shelf", "小车找书架"),
    "SD-806": ("Talk to a ring", "用戒指切应用"),
}
ROBOT_PICKS = {
    "SD-558": ("Put away a pen", "把笔放回笔筒"),
    "SD-228": ("Switch to yellow", "改口要黄块"),
    "SD-229": ("Retry a failed boot", "自检失败再重试"),
}
MOMENTS = {
    "SD-073": (8, "A wine glass becomes an hourglass", "酒杯变沙漏"),
    "SD-002": (17, "Arrows follow the narration", "箭头跟着旁白走"),
    "SD-027": (20, "Speed up mid-song", "弹到一半喊加速"),
}
REALTIME = {
    "SD-547": (
        "✋ Bilibili by gesture",
        "✋ 手势控制 B 站",
        "At 0:15 the overlay lists four gestures, including how to enter and leave full screen. Watch the camera inset. An open palm pauses the scene at 0:29. After a fist, playback resumes by 0:32.",
        "0:15 列出四种手势，双指张开进入全屏，捏合退出。留意右下角的小窗，0:29 张掌后夜景停住，握拳后 0:32 画面继续播放。",
    ),
    "SD-268": (
        "🪶 Fold a crane",
        "🪶 跟着折纸鹤",
        "Red paper above, white paper below. OpenAI’s Annie Ma [confirms](https://x.com/annietma/status/2132596864444928159) Skydive paused the tutorial several times when she fell behind. Stay for the 8/10 verdict at 1:53.",
        "上面教折红鹤，下面是真人在折白鹤。OpenAI 员工 Annie Ma 在[回复](https://x.com/annietma/status/2132596864444928159)里确认，跟不上时助手多次主动暂停。最后半秒，成品得了 8 分。",
    ),
    "SD-001": (
        "🎙️ Catch “um”",
        "🎙️ 抓口头禅",
        "At 0:11 it tags the wrong person. At 0:30 the clip jumps ahead 13 minutes. Alex says it caught his next “um” after a game while transcribing Peter.",
        "0:11 标错人。0:30 剪辑跳到 13 分钟后。Alex 说，玩过一轮游戏后，助手在转写 Peter 的话时又抓到了自己的一声“嗯”。",
    ),
    "SD-003": (
        "🎥 Live replies",
        "🎥 弹幕互动",
        "Peter asks for reactions to selected comments. A skeptical viewer’s message appears at 0:16. The reply at 0:19 uses ElevenLabs.",
        "Peter 先要求挑几条评论回应。0:16 画面中有观众质疑演示，0:19 回复标明语音来自 ElevenLabs。",
    ),
    "SD-856": (
        "💵 Count banknotes",
        "💵 对着镜头数钱",
        "Watch the list beside Photo Booth. At 6:33 three notes total ₺80. Twenty seconds later the six entries add up to ₺350, the budget for the next grocery task.",
        "看 Photo Booth 旁边的清单。6:33 三笔合计 80 里拉。20 秒后六笔加起来是 350 里拉，正好是接下来买早餐的预算。",
    ),
    "SD-789": (
        "💬 Two speakers, two languages",
        "💬 两个人，两种字幕",
        "At 0:52 the labels Sam and Han appear. Chinese text appears on the right at 1:16, then an English bubble about hot pot on the left at 1:52. Translation accuracy is unverified.",
        "0:52 标出 Sam 和 Han。1:16 右侧出现中文，1:52 左侧冒出聊火锅的英文气泡。未核对逐句翻译。",
    ),
    "SD-536": (
        "🏈 Read a play",
        "🏈 边看比赛边标注",
        "Finn asks for play-by-play notes. By 22:02 an overlay explains how the defense closed a running lane. The tactical reading is unverified.",
        "Finn 要求逐回合标注。22:02 画面上已经出现防守方怎样堵住跑动路线的解释。战术判断是否正确仍待核实。",
    ),
    "SD-417": (
        "🧱 Disrupt the build",
        "🧱 推倒刚搭的积木塔",
        "At 0:08 the blocks are stacked. By 0:12 they are scattered. The creator says he knocked them over in a shared simulation, using a Quest while Skydive used a Mac.",
        "0:08 积木叠成塔，0:12 已经散开。作者说是他戴着 Quest 推倒的，助手从 Mac 操作同一仿真场景。",
    ),
    "SD-790": (
        "⛳ Cue a sound effect",
        "⛳ 看球赛配音效",
        "A mini-golf video plays beside RallyFM. At 1:23 the pointer and status both show “Womp womp.” This OpenAI employee demo does not establish spoken commentary.",
        "迷你高尔夫录像旁开着 RallyFM 音效板。1:23 指针和状态栏同时指向“Womp womp”。这是 OpenAI 员工演示，未确认是否另有语音解说。",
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
        "On a mirrored iPhone, Sharma asks to pay on delivery and then to drop two packs of cookies. At 25:18, in the middle of drawing the Mona Lisa, he says the order has arrived.",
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
        "At 1:17 the simulated arm holds red. At 1:18 the instruction changes to yellow. It releases red at 1:23. By 1:43 yellow is on the tower. Parts play at 2×.",
        "1:17 仿真机械臂已夹住红块，1:18 出现换黄色的指令。1:23 它放下红块，1:43 黄块已在塔上。部分画面为两倍速。",
    ),
    "SD-127": (
        "🎧 DJ duet",
        "🎧 人机打碟",
        "Julian and Skydive share the decks. Compare the track labels at 0:08, 1:18 and 2:31 as the mix changes.",
        "Julian 和 Skydive 共用一套 DJ 台。对比 0:08、1:18 和 2:31 两侧的曲名和波形。",
    ),
    "SD-074": (
        "🎮 StarCraft II",
        "🎮 星际争霸",
        "Peter Yang shows a win against the computer. He reports losses on hard difficulty and points to weak control of individual units.",
        "Peter Yang 展示了《星际争霸 II》的胜局。他说困难难度下，微操仍然吃亏。",
    ),
}
# Seek to the exchange inside longer chapters. X posts only support manual seeking.
LIVE_CUES = {"SD-856": 6 * 60 + 25, "SD-381": 18 * 60 + 30, "SD-350": 23 * 60 + 39}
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

# The time points to the visible result. The chapter can start earlier.
WORK_PICKS = {
    "SD-247": (217, "Accounting", "会计",
               "CPA Hector Garcia shows four charges and an attached PDF in QuickBooks. The total is $782.",
               "会计师 Hector Garcia 演示录单。QuickBooks 里有四笔费用和一份 PDF 附件，合计 782 美元。"),
    "SD-841": (None, "Care", "照护",
               "A care manager reads numbers aloud to fill a form at work and still wants to check each value.",
               "照护专员把数字念给助手，由它逐栏填写日常工作表单，自己仍想核实数字。"),
    "SD-421": (33, "Printing", "印前",
               "A shop owner turns square artwork into a circular ornament file. No physical print is shown.",
               "店主把方图改成圆形水晶挂饰的印刷文件。未展示实物。"),
    "SD-481": (264, "Construction", "施工",
               "A Procore training project shows eight regular hours and one hour of overtime on a daily log.",
               "在 Procore 练习项目中，施工日志里的工时卡列出 8 小时常规工时和 1 小时加班。"),
    "SD-884": (11, "Sales calls", "销售电话",
               "A sample script appears at 0:11. Alex says it was ready before he hung up. The call itself is off camera.",
               "0:11 显示示例话术。Alex 说挂断前就备好了下一通电话的话术，通话本身未入镜。"),
    "SD-241": (396, "Real estate", "房产",
               "A property search in Hakata returns 139 listings. The first listing reaches a PDF export dialog.",
               "博多区房源筛选出 139 条结果，打开第一套房的资料后，进入 PDF 导出窗口。"),
    "SD-886": (64, "Holiday hours", "营业公告",
               "Williams returns to the page preview at 3:24. Comnexa now lists the holiday hours and phone coverage on its website.",
               "3:24，Williams 切回网页预览。Comnexa 官网可以查到圣诞营业时间和电话值班安排。"),
    "SD-879": (117, "Event listing", "活动送审",
               "A Shenzhen event moves from Luma to 观猹. The new listing is still awaiting review at 1:57.",
               "深圳站活动从 Luma 转到观猹，1:57 新活动仍在审核中。"),
    "SD-885": (None, "Time tracking", "工时分摊",
               "Hoursly’s founder says the system split human and agent time across client projects with one manual adjustment.",
               "Hoursly 创始人说，系统把人工工时和智能体用时分到各客户项目，自己手动调整了一处。"),
    "SD-882": (None, "Company files", "公司档案",
               "Mat tells Skydive which files to review or delete. Skydive reports about 60% progress on a 4 TB drive.",
               "用户口头指定哪些文件一起看、哪些可以删。整理 4 TB 硬盘时，Skydive 自报进度约六成。"),
    "SD-854": (284, "Quotes", "报价",
               "A Google Sheets demo lays out quantity, unit price and tax. The quote still has no line items.",
               "Google 表格演示中，报价单已有数量、单价和税额栏。商品行还是空的。"),
    "SD-863": (160, "Monthly reporting", "月报",
               "Tax accountant Yusuke Arai handles sign-in and asks for a memo on monthly profit and loss in freee. He uses no client records.",
               "税理士荒井悠辅亲自登录后，让助手根据 freee 月度损益表写分析。演示未接入客户资料。"),
    "SD-751": (43, "Drafting", "建筑",
               "A canopy appears in a FreeCAD house model after the window is widened.",
               "FreeCAD 里先改窗宽，再给住宅模型的入口加雨棚。"),
    "SD-853": (192, "Registration", "工商登记",
               "Korea’s Hometax portal lists the link for sole proprietors. The demo shows no completed filing.",
               "韩国 Hometax 列出个人经营者登记入口。演示未展示提交申请。"),
    "SD-855": (1079, "Retail", "零售",
               "A cosmetics sales demo shows two charts in Google Sheets, one by salesperson and one by category.",
               "美妆销售演示里，Google 表格用两张图分别比较销售员和商品类别的销售额。"),
    "SD-777": (280, "Ads", "广告",
               "A paused campaign tops the Meta Ads ranking by purchase value. The figures reach an email draft.",
               "Meta 广告按购买金额排名，第一名已停投。数字随后进入邮件草稿。"),
    "SD-410": (146, "Geography", "地理",
               "County housing values appear on an R map. Watch the filter change at 2:40.",
               "用 R 按县绘制住房价值地图。2:40 调整筛选范围，大片县被筛掉。"),
    "SD-742": (539, "Sales", "销售",
               "A Google Doc lists prospects and flags contacts to check. No outreach is shown.",
               "Google 文档列出潜在客户，单列待核实的联系人。未展示实际联络。"),
    "SD-748": (None, "Recruiting", "招聘",
               "Kim says he posted this job opening on LinkedIn entirely by voice.",
               "Kim 称自己全程用语音发布了这条带申请入口的领英招聘帖。"),
    "SD-881": (None, "Billing checks", "计费核查",
               "A SaaS owner reports watching the billing checks for about ten minutes. Total runtime is unknown.",
               "一名 SaaS 经营者说，核查计费时自己看了约十分钟。全程用时不详。"),
    "SD-883": (None, "Event operations", "活动运营",
               "An events director reports sending a batch of emails and a Slack update by voice. No receipts are shown.",
               "活动总监说自己口述发了一批邮件，也在 Slack 更新了团队进度。未见送达回执。"),
    "SD-880": (None, "Campaign research", "投放准备",
               "Skydive misses a strategy document in Notion. Hyeonji finds it and hands it over.",
               "准备新功能广告时，Skydive 在 Notion 里没找到策略文档，最后由使用者找到并交给助手。"),
    "SD-755": (None, "Data entry", "录单",
               "Three receipts become 15 fields and a ₩57,200 total on a test form.",
               "三张收据填进测试表的 15 栏，合计 57,200 韩元。"),
    "SD-303": (443, "Tours", "导游",
               "Four stops on a Kamakura itinerary are numbered as the map moves. Travel times are unverified.",
               "地图移动时，助手给镰仓一日游的四站编号。建议的车程未核实。"),
    "SD-400": (None, "Repair", "维修",
               "While diagnosing a printer connection, Skydive takes itself offline. The user turns Wi-Fi back on.",
               "排查打印机连接时，助手关掉 Wi-Fi，自己也断线了。用户动手重连。"),
}


def load_references():
    """Related evidence adds neither a case nor an indexed video."""
    refs = {}
    for item in catalog.read_json(ROOT / "data/references.json"):
        require(set(item) == {"url", "en", "zh", "cases"}, "Check reference fields")
        url = item["url"]
        u = urlparse(url)
        require(u.scheme == "https" and u.hostname and not u.username and not u.password
                and not re.search(r"[\s<>\\()]", url), url)
        require(catalog.plain(item["en"]) and catalog.plain(item["zh"]), url)
        require(isinstance(item["cases"], list) and item["cases"], url)
        for code in item["cases"]:
            require(code not in refs, f"Multiple supporting links for {code}")
            refs[code] = (item["en"], item["zh"], url)
    return refs


FOLLOWUPS = load_references()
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
    return validate_videos(records, catalog.read_json(ROOT / "data/videos.json"))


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
            require(yt and media["timing"] in {"observed", "transcript"} and "chapters" in media,
                    f"Check cue origin for {code}")
            if media["timing"] == "transcript":
                require(code in FOLLOWUPS, f"Link the transcript for {code}")
        if "embedded" in media:
            require(set(media) <= {"seconds", "embedded", "attachment", "chapters"} and media["embedded"] is True, code)
            source = records[code]["source"]
            require(video_platform(url) == "Blog" and source["platform"] not in {"X", "YouTube", "Bilibili"}, code)
        elif yt or bili:
            require("chapters" in media and "attachment" not in media, code)
            require(("url" in media) == ("credit" in media), code)
            if "url" in media:
                require(records[code]["source"]["platform"] != video_platform(url) and bool(media["credit"]), code)
            else:
                require(records[code]["source"]["platform"] == video_platform(url), code)
        else:
            source = records[code]["source"]
            if source["platform"] == "X":
                require("credit" not in media, f"Use the X author from {code}")
            else:
                require("url" in media and media.get("credit"), f"Credit the X recording for {code}")
            author = re.fullmatch(r"https://x\.com/([A-Za-z0-9_]+)/status/[0-9]+", url)
            require(author and ("@" + author[1]).lower() == media.get("credit", source["credit"]).lower(), code)
        chapters = media.get("chapters", {code: 0})
        require(code in chapters, code)
        for child, start in chapters.items():
            require(child in records and child not in covered, child)
            require(source_group(records[code]) == source_group(records[child]), child)
            child_source = records[child]["source"]
            if media.get("embedded"):
                require(child_source["url"] == url, f"Wrong host post for embedded clip {child}")
            require("unavailable" not in child_source, f"Unavailable source in video index: {child}")
            if child_source["platform"] in {"X", "YouTube", "Bilibili"}:
                require(child == code or child_source["url"] == url, f"Unrelated recording for {child}")
            require(type(start) is int and 0 <= start < media["seconds"], child)
            covered.add(child)
        attachment = media.get("attachment", 1)
        require(type(attachment) is int and attachment > 0, code)
        require((url, attachment) not in seen, f"Repeated video source for {code}")
        seen.add((url, attachment))
        if "poster" in media:
            if yt:
                base = f"https://i.ytimg.com/vi/{yt[1]}/"
                require(media["poster"] in (base + "mqdefault.jpg", base + "maxresdefault.jpg"), code)
            elif bili:
                require(re.fullmatch(r"https://i[0-2]\.hdslb\.com/bfs/archive/[a-f0-9]+\.(jpg|png|webp)",
                                     media["poster"]), code)
            else:
                require(re.fullmatch(r"https://pbs\.twimg\.com/[\w./-]+\.jpg", media["poster"]), code)
    for code, r in records.items():
        if r["source"]["platform"] in ("YouTube", "Bilibili") and "unavailable" not in r["source"]:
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
        for code in codes:
            require(code in records and records[code]["category"] == cat,
                    f"Featured case {code} must belong to {cat}")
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
            platform = video_platform(url)
            seek = start and platform in {"YouTube", "Bilibili"}
            runtime = length(video["seconds"])
            icon = "↗" if seek else "▶"
            # Keep each line short enough for the mobile three-column gallery.
            lines = [platform, ("全长 " if n else "Full ") + runtime] if seek else [f"{platform} · <code>{runtime}</code>"]
            if records[code]["category"] == "robotics":
                lines.append(ENVIRONMENTS[records[code]["environment"]][n])
            if seek:
                lines.append(("起点 " if n else "Start ") + length(start))
            elif code in GUIDES or start:
                focus = GUIDES[code]["steps"][0][0] if code in GUIDES else start
                lines.append(("定位 " if n else "Seek ") + length(focus))
            result.extend(
                [
                    '<td width="33%" valign="top">',
                    f'<a href="{href}" title="{credit}"><img src="{poster}" alt="{title} · {credit}" width="300"></a><br>',
                    f'<a href="{href}" title="{credit}"><strong>{icon} {title}</strong></a><br>',
                    "<br>".join(lines),
                    "</td>",
                ]
            )
        result.append("</tr>")
    return result + ["</table>"]


def browser_url(cn, **selection):
    return SITE + "?" + urlencode({"lang": "zh" if cn else "en", **selection})


def work_demos(records, videos, cn):
    out = ['<a name="work"></a>', "",
           "## 工作场景速览" if cn else "## Skydive at work", "",
           ("这份精选包含演示和实际业务。[只看从业者实测](FIELDWORK.zh-CN.md)" if cn else
            "These picks include both demos and fieldwork. [See practitioner accounts only](FIELDWORK.md)"), "",
           f"[{'筛选工作实例' if cn else 'Filter work examples'} ↗]({browser_url(cn, view='cases', collection='work')})", "",
           "| 场景 | 现场记录 |" if cn else "| Workflow | What happened |", "|---|---|"]
    header = out[-2:]
    visible = 6
    for i, (code, (cue, en, zh, outcome, result)) in enumerate(WORK_PICKS.items()):
        if i == visible:
            count = len(WORK_PICKS) - visible
            label = f"再看 {count} 个工作实例" if cn else f"Explore {count} more work examples"
            out += ["", "<details>", f"<summary><strong>{label}</strong></summary>", "", *header]
        r = records[code]
        link = r["source"]["url"]
        source = r["source"]["platform"]
        if cue is not None:
            key, _ = clip_for(code, videos)
            require(0 <= cue < videos[key]["seconds"], f"Check work timestamp for {code}")
            url = video_url(key, records, videos)
            # Embedded recordings keep the byline platform of the original post.
            host = source if videos[key].get("embedded") else video_platform(url)
            source = f"▶ {host} · {length(cue)}"
            link = watch(url, cue)
        out.append(f"| [{zh if cn else en}](#{r['category']}) | "
                   f"**[{source}]({link})**　{result if cn else outcome} |")
    if len(WORK_PICKS) > visible:
        out += ["", "</details>"]
    return out + [""]


def launch_replay(records, videos):
    # The public launch is a separate source from Viticci's first-person briefing report.
    start = 13 * 60 + 7
    require(start < videos["SD-147"]["seconds"], "Check the Photo Booth chapter")
    return (f"DLO launch replay · {length(start)}", f"DLO 公开发布会回看 · {length(start)}",
            watch(video_url("SD-147", records, videos), start))


def realtime_demos(records, videos, cn, compact=False):
    n = int(cn)
    lines = [
        '<a name="realtime"></a>',
        "",
        "## 环境不会停下来等模型思考" if cn else "## Demos where timing matters",
        "",
        f"[{'筛选实时互动' if cn else 'Filter live interactions'} ↗]({browser_url(cn, collection='live')})",
        "",
        "| 实时演示 | 现场发生了什么 |" if cn else "| Live demo | What to watch for |",
        "|---|---|",
    ]
    visible = 6
    folded = compact and len(REALTIME) > visible
    header = lines[-2:]
    for i, (code, entry) in enumerate(REALTIME.items()):
        if folded and i == visible:
            count = len(REALTIME) - visible
            label = f"再看 {count} 段实时互动" if cn else f"Watch {count} more live interactions"
            lines += ["", "<details>", f"<summary><strong>{label}</strong></summary>", "", *header]
        source = records[code]["source"]
        url = source["url"]
        note = entry[n + 2]
        if code == "SD-113":
            replay = launch_replay(records, videos)
            credit = source["platform"] + (" 报道" if cn else " report")
            note += f" [{replay[n]}]({replay[2]})"
        else:
            key, start = clip_for(code, videos)
            start = LIVE_CUES.get(code, start)
            require(0 <= start < videos[key]["seconds"], f"Check live timestamp for {code}")
            url = watch(video_url(key, records, videos), start)
            if video_platform(url) == "YouTube":
                credit = f"YT ↗ {length(start)}"
            else:
                credit = f"{video_platform(url)} · {length(videos[key]['seconds'])}"
        lines.append(f"| **[{entry[n]}]({url})**<br>{credit} | {note} |")
    if folded:
        lines += ["", "</details>"]
    return lines + [""]


def review_demos(records, videos, cn):
    n = int(cn)
    lines = [
        '<a name="find-and-check"></a>', "",
        "## 查找与审查" if cn else "## Search and review", "",
        f"[{'筛选查找与审查演示' if cn else 'Filter search and review demos'} ↗]({browser_url(cn, collection='review')})", "",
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
APP_DIRECTORY = catalog.read_json(ROOT / "data/apps.json")
APP_SECTIONS = APP_DIRECTORY["sections"]
APP_ALIASES = APP_DIRECTORY["aliases"]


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
            require(name.strip() and "|" not in name, f"Check application label for {code}")
            result.setdefault(name, []).append(code)
    for name, codes in result.items():
        require(codes, f"No case for {name} in the app directory")
    return result


# GitHub scrolls to hidden anchors inside closed <details> without opening them.
# Stable numeric ranges keep links independent of topic edits and file size.
NOTE_BATCH = 250


def note_file(code, cn):
    first = ((int(code[3:]) - 1) // NOTE_BATCH) * NOTE_BATCH + 1
    suffix = ".zh-CN.md" if cn else ".md"
    return f"CASES-{first:04d}-{first + NOTE_BATCH - 1:04d}{suffix}"


def note_link(code, cn, label=None):
    text = label or f"`{code}`"
    return f"[{text}](data/{note_file(code, cn)}#{code.lower()})"


def original(r, records, videos, cn):
    code = r["id"]
    title = r["zh" if cn else "en"]["title"]
    link = r["source"]["url"]
    if "unavailable" in r["source"]:
        label = "原帖暂不可用" if cn else "Source unavailable"
        return f"**{title}** · {label} ({r['source']['unavailable']})"
    clip, t = clip_for(code, videos)
    if clip not in videos:
        return f"**[{title}]({link})**"
    url = video_url(clip, records, videos)
    label = clip_label(videos[clip], cn)
    if url != link:
        label = label or ("视频" if cn else "Watch")
        return f"**[{title}]({link})** · [▶ {label}]({watch(url, t)})"
    suffix = " · " + label if label else ""
    return f"**[▶ {title}]({watch(url, t)})**" + suffix


def related_link(code, cn):
    item = FOLLOWUPS.get(code)
    if not item:
        return ""
    title = search_title(item[2])
    label = item[int(cn)]
    if title:
        label = (f"原帖打不开时，可登录后搜「{md(title)}」" if cn else
                 f"If the link fails, sign in and search for “{md(title)}”")
    return f" · [{label}]({item[2]})"


def search_title(url):
    """Keep the exact title usable when a Xiaohongshu link requires a signed-in browser."""
    parsed = urlparse(url)
    if parsed.hostname == "www.xiaohongshu.com" and parsed.path == "/search_result":
        params = parse_qs(parsed.query, keep_blank_values=True)
        require(set(params) <= {"keyword", "source"} and len(params.get("keyword", [])) == 1, url)
        title = params["keyword"][0]
        require(catalog.plain(title), "Use a plain note title")
        return title
    return ""


def case_notes(records, videos, cn):
    """Newest cases first, with stable links back to each category."""
    n = int(cn)
    lang = "zh" if cn else "en"
    ext = ".zh-CN.md" if cn else ".md"
    batches = {}
    tracks = catalog.tracks(records)
    for code in sorted(records, key=lambda x: int(x[3:]), reverse=True):
        batches.setdefault(note_file(code, cn), []).append(code)

    def p(en, zh):
        return zh if cn else en

    def span(codes):
        return f"{codes[-1][3:]}–{codes[0][3:]}"

    pages = {}
    for name, codes in batches.items():
        nav = " · ".join(f"**{span(group)}**" if target == name else f"[{span(group)}]({target})"
                         for target, group in batches.items())
        out = ['<a name="top"></a>', "", "# " + p("Case notes", "实测记录") + " · " + span(codes), "",
               p("[← All cases](../README.md) · [Categories](../README.md#topics) · [App index](../APPS.md)",
                 "[← 案例库](../README.zh-CN.md) · [按场景](../README.zh-CN.md#topics) · [按应用](../APPS.zh-CN.md)")
               + f" · [{p('简体中文', 'English')}]({note_file(codes[0], not cn)})", "", nav, "",
               p("Newest IDs first. Titles open the source. Each note describes the result and any human intervention.",
                 "按收录编号倒序，点击标题看来源。每条记录说明操作结果和人工介入情况。"), ""]
        for code in codes:
            r = records[code]
            cat = r["category"]
            status = r["status"]
            env = ENVIRONMENTS[r["environment"]][n] + " · " if "environment" in r else ""
            links = [f"[{TOPICS[cat][n]}](../README{ext}#{cat})",
                     CATEGORIES[cat]["topics"][r["topic"]][n]]
            track = tracks[code]
            if "field" in track:
                links.append(f"[{p('Fieldwork', '真实业务实测')}](../FIELDWORK{ext}#{code.lower()})")
            elif track.get("sample"):
                links.append(p("Demo with sample data", "公开 Demo · 测试数据"))
            elif track["track"] == "archive":
                links.append(p("Archived · Needs more evidence", "待核记录"))
            out += [f'<a name="{code.lower()}"></a>', "",
                    f"`{code}`　{original(r, records, videos, cn)} · {MEDIUM[status]} {OUTCOMES[status][n]}", "",
                    r[lang]["summary"], "",
                    f"{env}{r['apps']} · *{byline(r)}* · {r['source']['date']}{related_link(code, cn)}<br>"
                    + " · ".join(links), "", "---", ""]
        pages["data/" + name] = "\n".join(out + [nav, "", p("[↑ Top](#top)", "[↑ 回到顶部](#top)"), ""])
    return pages


def source_link(code, records, url, cn):
    origin = records[code]["source"]["url"]
    if origin == url:
        return ""
    label = "原文" if cn else "Account"
    return f" · [{label}]({origin})"


def app_sections(apps):
    """Keep new labels discoverable until their section is assigned."""
    sections = dict(APP_SECTIONS)
    named = {name for _, _, labels in sections.values() for name in labels}
    others = sorted(apps.keys() - named, key=lambda label: (label.casefold(), label))
    if others:
        sections["other"] = ("Other interfaces and tools", "其他界面与工具", others)
    return sections


def app_index(records, videos, cn, reading):
    n = int(cn)
    lang = "zh" if cn else "en"
    readme = "README.zh-CN.md" if cn else "README.md"
    apps = grouped_apps(records)
    unique = {code for codes in apps.values() for code in codes}
    sections = app_sections(apps)

    def p(en, zh):
        return zh if cn else en

    def entry(code):
        r = records[code]
        key, t = clip_for(code, videos)
        link = r["source"]["url"]
        tag = extra = ""
        author = byline(r)
        if key in videos:
            media = videos[key]
            url = video_url(key, records, videos)
            extra = source_link(code, records, url, cn)
            link = watch(url, t)
            if "credit" in media:
                author = video_platform(url) + " · " + md(media["credit"].lstrip("@"))
            cue = clip_label(media, cn) or (length(t) if t else "")
            tag = "▶ " + (cue + " " if cue else "")
        status = r["status"]
        cat = r["category"]
        title = (original(r, records, videos, cn) if "unavailable" in r["source"]
                 else f"[{tag}{r[lang]['title']}]({link}){extra}")
        return (f"{title}<br>"
                f"{MEDIUM[status]} {OUTCOMES[status][n]} · [{TOPICS[cat][n]}]({readme}#{cat})"
                f" · {author} · {note_link(code, cn)}")

    out = [
        '<a name="directory"></a>', "",
        p("# Skydive by app", "# 按应用找 Skydive 案例"), "",
        f"**[{p('Choose an app ↗', '打开应用选择器 ↗')}]({browser_url(cn, view='cases', pick='apps')})** · "
        + p("[← All cases](README.md) · [By task](README.md#topics) · [Videos](VIDEOS.md) · [简体中文](APPS.zh-CN.md)",
          "[← 全部案例](README.zh-CN.md) · [按场景](README.zh-CN.md#topics) · [视频](VIDEOS.zh-CN.md) · [English](APPS.md)"), "",
        p(f"**{len(apps)} app and interface labels · {len(unique)} distinct tasks**",
          f"**{len(apps)} 个应用与界面标签 · {len(unique)} 项不同任务**"), "",
        p("Use ⌘F or Ctrl+F. The same task can appear under several tools. Follow ▶ to watch or the case ID to read the outcome. Generic labels such as “Browser” identify interfaces when the specific app is unknown.",
          "用 ⌘F 或 Ctrl+F 搜索。跨应用任务沿用同一编号。▶ 打开原片或带录屏的原文，点编号看结果。软件名未公开时保留 Browser 等通用界面名。"), "",
    ]
    # Keep links to the former catch-all section useful once all labels have a home.
    if "other" not in sections:
        out.insert(0, '<a name="other"></a>')
    for key, section in sections.items():
        names = section[2]
        sample = sorted(names, key=lambda name: -len(apps[name]))[:3]
        out.append(f"- **[{section[n]}](#{key})** · {len(names)}　{' / '.join(sample)}")
    out += ["", p("X times are manual cues. Outcomes apply to the whole task. [How to read the labels](README.md#method)",
                  "X 需手动定位。状态对应整项任务。[如何理解结果](README.zh-CN.md#method)")]
    for key, section in sections.items():
        out += ["", f'<a name="{key}"></a>', "", "## " + section[n], "",
                f"[{p('Filter these cases ↗', '筛选这组案例 ↗')}]({browser_url(cn, view='cases', appGroup=key)})", "",
                p("| App or interface | Original demos and reports |", "| 应用或界面 | 原始演示与实测 |"), "|---|---|"]
        for name in sorted(section[2], key=str.casefold):
            examples = "<br><br>".join(entry(code) for code in reversed(apps[name]))
            out.append(f"| **{md(name)}** | {examples} |")
        out += ["", p("[↑ Directory](#directory)", "[↑ 返回应用目录](#directory)")]
    return "\n".join(out + [""])


def video_groups(records, videos):
    """Index a recording once in each category represented by its chapters."""
    groups = {key: [] for key in TOPICS}
    for code, media in reversed(videos.items()):
        categories = {records[c]["category"] for c in media.get("chapters", {code: 0})}
        for cat in categories:
            groups[cat].append(code)
    return groups


def video_anchor(cat):
    return "robotics" if cat == "robotics" else f"watch-{cat}"


def task_directory(records, cn, recordings=None):
    """The two directories share labels and ordering, but count different units."""
    lang = "zh" if cn else "en"
    counts = Counter(r["category"] for r in records.values())
    if recordings is None:
        heading = "按场景找案例" if cn else "Browse by task"
        hint = ("数字为案例数，每条按主要目标归入一个场景。点标题看原帖，点编号看结果。" if cn else
                "Counts show cases by main goal. Open a title for the source or a case ID for the outcome.")
    else:
        heading = "按场景看视频" if cn else "Watch by task"
        hint = ("数字为原片数。同一原片可以跨场景，每个场景只列相关片段，总数按原片去重。" if cn else
                "Counts show original videos. A video can span several tasks. Each section shows only relevant chapters.")
    out = ['<a name="topics"></a>', "", "## " + heading, "", hint, ""]
    for section in NAVIGATION.values():
        links = []
        for key in section["categories"]:
            total = counts[key] if recordings is None else len(recordings[key])
            if total:
                anchor = key if recordings is None else video_anchor(key)
                links.append(f"[{TOPICS[key][int(cn)]}\u00a0{total}](#{anchor})")
        if links:
            out += [f"**{section[lang]}**<br>" + " · ".join(links), ""]
    return out


def fieldwork_index(records, videos, cn):
    """Keep the evidence review usable on GitHub without the interactive browser."""
    tracks = catalog.tracks(records)
    field = [code for code, track in tracks.items() if track["track"] == "field"]
    n = int(cn)
    lang = "zh" if cn else "en"
    suffix = ".zh-CN.md" if cn else ".md"
    out = [
        "# 真实业务实测" if cn else "# Skydive in real work",
        "",
        ("[← 案例库](README.zh-CN.md) · [English](FIELDWORK.md)" if cn
         else "[← All cases](README.md) · [简体中文](FIELDWORK.zh-CN.md)")
        + f" · [{'筛选实测' if cn else 'Filter fieldwork'} ↗]({browser_url(cn, track='field')})",
        "",
        (f"{len(field)} 条任务。逐条核对经办者、实际工作和可描述的结果，包括遇阻或人工接手。"
         "画面只支持可见步骤，公开产物只能证明产物存在。未独立核实的环节以当事人自述为准。" if cn else
         f"{len(field)} tasks with an identified practitioner, a real work assignment and a documented result. "
         "This includes failures and human handoffs. Footage supports visible steps only. "
         "A public output confirms its existence. Other claims are attributed to the practitioner."),
        "",
    ]
    for cat, names in TOPICS.items():
        codes = [key for key in reversed(field) if records[key]["category"] == cat]
        if not codes:
            continue
        out += [f"## {names[n]} · {len(codes)}", ""]
        for code in codes:
            row, detail = records[code], tracks[code]["field"]
            basis = catalog.EVIDENCE[detail["basis"]][n]
            role = detail["role"][n]
            if "role_url" in detail:
                role = f"[{md(role)}]({detail['role_url']})"
            out += [f'<a name="{code.lower()}"></a>', "",
                    f"{original(row, records, videos, cn)} · {OUTCOMES[row['status']][n]}", "",
                    f"{role} · *{byline(row)}* · {row['source']['date']} · "
                    f"{note_link(code, cn)}{related_link(code, cn)}", "",
                    row[lang]["summary"], "", f"**{basis}**　{detail['scope'][n]}", ""]
    return "\n".join(out)


def render(records, videos, cn, reading):
    rows = list(records.values())
    n = int(cn)
    lang = "zh" if cn else "en"
    recordings = video_groups(records, videos)
    index = "VIDEOS.zh-CN.md" if cn else "VIDEOS.md"
    articles = "READING.zh-CN.md" if cn else "READING.md"
    nav = "#topics"
    dates = sorted(r["source"]["date"] for r in rows)

    def p(en, zh):
        return zh if cn else en

    submit_pr = browser_url(cn, submit="pr")

    def case_link(r):
        return original(r, records, videos, cn)

    def line(r, short=False):
        status = r["status"]
        code = r["id"]
        title = f"- {case_link(r)} · {MEDIUM[status]} {OUTCOMES[status][n]}"
        if short:
            return f"{title} · *{byline(r)}* · {note_link(code, cn)}"
        return (f"{title}<br>{r[lang]['summary']}<br>{r['apps']} · *{byline(r)}*"
                f" · {note_link(code, cn)}{related_link(code, cn)}")

    newest = max(records, key=lambda x: int(x[3:]))
    blocked = [r for r in rows if r["status"] == "blocked"]
    counts = Counter(row["track"] for row in catalog.tracks(records).values())
    out = [
        f"# [![Awesome Skydive](assets/awesome-skydive.svg)]({browser_url(cn)})",
        "",
        f"**[{p('▶ Browse demos ↗', '▶ 打开演示筛选器 ↗')}]({browser_url(cn)})** · "
        + p("[简体中文](README.zh-CN.md)", "[English](README.md)")
        + p(" · [By task](#topics) · [At work](#work) · [Apps](APPS.md)",
            " · [按场景](#topics) · [工作实例](#work) · [按应用](APPS.zh-CN.md)")
        + " · "
        + p("[Submit via PR]", "[通过 PR 投稿]")
        + f"({submit_pr}) · "
        + p("[Data]", "[数据]")
        + "(data/cases.jsonl)" + p(" · [Contribute](CONTRIBUTING.md)", " · [贡献指南](CONTRIBUTING.zh-CN.md)"),
        "",
        p(
            "Community examples of [OpenAI Skydive](https://openai.com/index/meet-skydive/). Browse original demos and firsthand accounts by app, task and outcome. See where people stepped in and what happened next.",
            "[OpenAI Skydive](https://openai.com/index/meet-skydive/) 社区案例库。按应用、场景和结果筛选原片与一手记录，看大家尝试了什么、何时接手、最后做到了哪一步。",
        ),
        "",
        p(
            f"**[{len(rows)} cases]({nav})** · **[{len(videos)} videos]({index})** · **[{len(reading)} reads]({articles})** · [{len(blocked)} failures](#blocked)",
            f"**[案例 {len(rows)}]({nav})** · **[视频 {len(videos)}]({index})** · **[文章 {len(reading)}]({articles})** · [遇阻 {len(blocked)}](#blocked)",
        ) + f" · [{p('Latest', '最新收录')}](data/{note_file(newest, cn)})"
        + p(" · [🤖 Robotics](#robotics) · [🔎 Visual review](#find-and-check)",
            " · [🤖 具身](#robotics) · [🔎 查图与审查](#find-and-check)"),
        "",
        p(
            f"**[Public demos · {counts['demo']}]({browser_url(cn, track='demo')})** · "
            f"**[Fieldwork · {counts['field']}]({browser_url(cn, track='field')})** · "
            f"[Evidence notes](FIELDWORK.md) · [Archive · {counts['archive']}]({browser_url(cn, track='archive')})",
            f"**[公开 Demo · {counts['demo']}]({browser_url(cn, track='demo')})** · "
            f"**[真实业务实测 · {counts['field']}]({browser_url(cn, track='field')})** · "
            f"[实测证据说明](FIELDWORK.zh-CN.md) · [待核记录 · {counts['archive']}]({browser_url(cn, track='archive')})",
        ),
        "",
        p(
            "Demos describe operations you can try, including tests with sample data. Fieldwork requires a practitioner doing real work with a concrete outcome. Each task counts once. Incomplete evidence stays in the archive.",
            "公开 Demo 收录可照着尝试的操作，允许测试数据。业务实测要求本人经办、任务真实、结果明确。每项任务只计一次，证据不足的记录保留在待核区。",
        ),
        "",
        *gallery(records, videos, n),
        "",
        p(
            f"[Live interaction](#realtime) · [What changed?](#cua) · [Three short clips]({index}#moments) · [All videos]({index})　X · full length　↗ YouTube chapter",
            f"[实时互动](#realtime) · [和早期 CUA 有什么不同](#cua) · [三个瞬间]({index}#moments) · [视频索引]({index})　X 后的时间为全长，↗ 直达 YouTube 章节",
        ),
        "",
        *task_directory(records, cn),
        *work_demos(records, videos, cn),
        *realtime_demos(records, videos, cn, compact=True),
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
        p(
            f"[Watch six clicks side by side]({records['SD-586']['source']['url']}). At 0:05 Skydive has finished all six. The previous Codex control has clicked twice. The team timed one run per tool from the first click to the sixth, covering five intervals. Skydive took 3.71 seconds and Codex took 16.18.",
            f"[看六次点击的同屏对照]({records['SD-586']['source']['url']})。视频到 0:05，Skydive 已点完 6 个按钮，旧版 Codex 才点完 2 个。团队给每种工具各测一轮，从首击到第六击共五个间隔，分别用时 3.71 秒和 16.18 秒。",
        ),
        "",
        p("### From the community", "### 社区实测与解读"),
        "",
        *reading_picks(reading, lang),
        "",
        p(
            f"[Browse all {len(reading)} articles and guides →]({articles})",
            f"[查看全部 {len(reading)} 篇博客、报道与指南 →]({articles})",
        ),
        "",
        "　".join(MEDIUM[k] + " " + v[n] for k, v in OUTCOMES.items()),
        "",
        p("Titles open the source. Case IDs open the outcome, author and supporting evidence.",
          "点标题看原帖或演示，点编号看结果、作者和补充证据。"),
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
        actions = []
        if recordings[cat]:
            count = len(recordings[cat])
            actions.append(p(f"[▶ Watch {count} {'video' if count == 1 else 'videos'}]({index}#{video_anchor(cat)})",
                             f"[▶ 看本类的 {count} 条原片]({index}#{video_anchor(cat)})"))
        actions.append(f"[{p('Filter cases ↗', '筛选本类案例 ↗')}]({browser_url(cn, view='cases', category=cat)})")
        actions.append(p(f"[All categories]({nav})", f"[返回分类]({nav})"))
        out += [" · ".join(actions), ""]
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
                text = f"{labels[n]} · " + p(f"{len(subset)} more", f"另 {len(subset)} 条")
                out += ["<details>", f"<summary><strong>{escape(text)}</strong></summary>", ""]
                out.extend(line(r, short=True) for r in subset)
                out += ["", "</details>", ""]
        out += [p("[↑ Categories]", "[↑ 返回分类]") + f"({nav}) · "
                + p("[Video index]", "[视频索引]") + f"({index})", ""]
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
            f"**[Submit a case via PR]({submit_pr})** with one file. Include the original source, what the user tried and the outcome. [Contribution guide](CONTRIBUTING.md) · [Share a lead by Issue]({catalog.ISSUE})",
            f"**[通过 PR 投稿]({submit_pr})**，只需新增一个文件。请附上原始来源、操作过程和实际结果。[贡献指南](CONTRIBUTING.zh-CN.md) · [用 Issue 提供线索]({catalog.ISSUE})",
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
    embedded = [k for k, m in videos.items() if m.get("embedded")]
    short = [k for k in x_clips if videos[k]["seconds"] < 60]
    long = [k for k in x_clips if videos[k]["seconds"] >= 60]
    # Each platform owns a recording once. A thematic view can span platforms
    # and include only the relevant chapters of a mixed-topic recording.
    recordings = video_groups(records, videos)
    robots = recordings["robotics"]
    require(Counter(yt + bili + short + long + embedded) == Counter(videos.keys()),
            "Every recording must have one platform section")

    def sec(key, title):
        out.extend([f'<a name="{key}"></a>', "", "## " + title, ""])

    out = [
        p("# Skydive on video", "# Skydive 视频索引"),
        "",
        f"**[{p('▶ Filter videos ↗', '▶ 打开视频筛选器 ↗')}]({browser_url(cn)})** · " + p(
            "[← All cases](README.md) · **[By task](#topics)** · [By app](APPS.md) · [Reading list](READING.md) · [简体中文](VIDEOS.zh-CN.md)",
            "[← 返回案例库](README.zh-CN.md) · **[按场景](#topics)** · [按应用](APPS.zh-CN.md) · [延伸阅读](READING.zh-CN.md) · [English](VIDEOS.md)",
        ),
        "",
        p(
            f"**{len(videos)} original videos** · [YouTube · {len(yt)}](#youtube) · [Bilibili · {len(bili)}](#bilibili) · [X shorts · {len(short)}](#short) · [Longer X clips · {len(long)}](#long)",
            f"**{len(videos)} 条原片** · [YouTube · {len(yt)}](#youtube) · [B 站 · {len(bili)}](#bilibili) · [X 短片 · {len(short)}](#short) · [X 长视频 · {len(long)}](#long)",
        ) + (f" · [{p('In posts', '文内录屏')} · {len(embedded)}](#embedded)" if embedded else ""),
        "",
        p(f"[🤖 Robotics across platforms · {len(robots)}](#robotics) · [Timing](#realtime) · [Visual review](#find-and-check)",
          f"[🤖 跨平台机器人演示 · {len(robots)}](#robotics) · [实时互动](#realtime) · [查图与审查](#find-and-check)"),
        "",
        p(
            "YouTube and Bilibili links include chapter times where available. For X and embedded videos, open the original post and seek to the listed time. Durations cover the recording or the linked part of a series. Case IDs open the notes.",
            "YouTube 和 B 站链接有章节时可直达对应操作。X 和文内录屏请打开原帖，按标注时间手动定位。时长为整段原片或所链接分集的长度。点案例编号可读实测结果。",
        ),
        "",
    ]
    out += task_directory(records, cn, recordings)
    out += realtime_demos(records, videos, cn)
    out += review_demos(records, videos, cn)
    readme = "README.zh-CN.md" if cn else "README.md"

    def block(codes, show_topic=False, environment=None, category=None):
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
                if category and records[child]["category"] != category:
                    continue
                if environment and records[child].get("environment") != environment:
                    continue
                title = records[child][lang]["title"]
                cat = records[child]["category"]
                if cat not in topics:
                    topics.append(cat)
                when = length(start) + " " if start else ""
                task = f"[▶ {when}{title}]({watch(url, start)})"
                task += source_link(child, records, url, cn)
                if category or environment:
                    status = records[child]["status"]
                    task += f" · {MEDIUM[status]} " + note_link(child, cn, OUTCOMES[status][n])
                elif "chapters" in video:
                    task += " · " + note_link(child, cn)
                tasks.append(task)
            by = f"*{credit}*"
            if label:
                by += f" · {label}"
            if environment or category:
                platform = r["source"]["platform"] if video.get("embedded") else video_platform(url)
                by = f"{platform} · {by}"
            elif "chapters" not in video:
                by += " · " + note_link(code, cn)
            if show_topic:
                for cat in topics:
                    by += f" · [{TOPICS[cat][n]}]({readme}#{cat})"
            out.append(f"| {length(video['seconds'])} | {'<br>'.join(tasks)}<br>{by} |")
        out.append("")

    sec("robotics", TOPICS["robotics"][n] + f" · {len(robots)}")
    robot_links = [f"[{label[n]} ↗]({browser_url(cn, category='robotics', env=key)})"
                   for key, label in ENVIRONMENTS.items()]
    robot_links.append(p(f"[All robot cases and outcomes]({readme}#robotics)", f"[查看机器人案例与结果]({readme}#robotics)"))
    out += [" · ".join(robot_links), ""]
    for env, labels in ENVIRONMENTS.items():
        group = [k for k in robots
                 if any(records[c].get("environment") == env for c in videos[k].get("chapters", {k: 0}))]
        if not group:
            continue
        out += [f"### {labels[n]} · {len(group)}", ""]
        block(group, environment=env)
    out += [p("[↑ Watch by task](#topics)", "[↑ 按场景看视频](#topics)"), ""]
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
        tasks = sorted(m["chapters"].items(), key=lambda item: item[1])
        cue = p(" · times from footage", " · 按画面定位") if m.get("timing") == "observed" else ""
        if m.get("timing") == "transcript":
            evidence = FOLLOWUPS[code]
            cue = p(" · approximate times from ", " · 约略时间来自") + f"[{evidence[n]}]({evidence[2]})"
        out.append("### [" + md(credit) + "](" + url + ") · " + length(m["seconds"]) + cue)
        out.append("")
        for child, start in tasks:
            r = records[child]
            tag = "▶ " + (length(start) + "　" if start else "")
            out.append(
                f"- [{tag}{r[lang]['title']}]({watch(url, start)}){source_link(child, records, url, cn)}"
                f" · {r['apps']} · {MEDIUM[r['status']]} {OUTCOMES[r['status']][n]} · {note_link(child, cn)}"
            )
        out.append("")

    sec("bilibili", p("Bilibili · workflows and chapters", "B 站 · 工作流与章节"))
    block(sorted(bili, key=lambda k: (-len(videos[k]["chapters"]), -int(k[3:]))), show_topic=True)
    if embedded:
        sec("embedded", p("Videos in posts and articles", "原文内嵌录屏"))
        block(embedded, show_topic=True)
    sec("short", p("X · under one minute", "X · 一分钟内短片"))
    block(sorted(short, key=lambda k: videos[k]["seconds"]), show_topic=True)
    sec("long", p("X · longer demos by task", "X · 按任务看长视频"))
    for key, name in TOPICS.items():
        codes = [code for code in long if records[code]["category"] == key]
        if codes:
            out += [f"### [{name[n]}]({readme}#{key})", ""]
            block(sorted(codes, key=lambda k: videos[k]["seconds"]))
    for cat, codes in recordings.items():
        if cat == "robotics" or not codes:
            continue
        sec(video_anchor(cat), f"{TOPICS[cat][n]} · {len(codes)}")
        out += [f"[{p('Filter videos ↗', '筛选本类视频 ↗')}]({browser_url(cn, category=cat)}) · "
                + p(f"[All cases and outcomes]({readme}#{cat}) · [↑ Watch by task](#topics)",
                  f"[本类全部案例和结果]({readme}#{cat}) · [↑ 按场景看视频](#topics)"), ""]
        block(codes, category=cat)
    out += [
        p(
            "Durations come from platform metadata. YouTube times come from creator chapters, selected frames or transcripts. Transcript times are approximate. Some accounts rely on the creator’s description alone.",
            "时长来自平台元数据。YouTube 时间点来自作者章节、抽查画面或逐字稿。逐字稿时间为近似值。部分摘要只有作者描述可供核对。",
        ),
        "",
        p(
            "[← All cases](README.md) · [How to contribute](CONTRIBUTING.md)",
            "[← 返回案例库](README.zh-CN.md) · [参与贡献](CONTRIBUTING.zh-CN.md)",
        ),
        "",
    ]
    return "\n".join(out)


def load_reading():
    items = catalog.read_json(ROOT / "data/reading.json")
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
    sources = {}
    for code, row in records.items():
        sources.setdefault(source_key(row["source"]["url"]), []).append(code)
        if code in FOLLOWUPS:
            sources.setdefault(source_key(FOLLOWUPS[code][2]), []).append(code)
    out = [
        "# Skydive 延伸阅读" if cn else "# Reading about Skydive",
        "",
        "[← 案例库](README.zh-CN.md) · [按场景](README.zh-CN.md#topics) · [按应用查找](APPS.zh-CN.md) · [视频](VIDEOS.zh-CN.md) · [English](READING.md)"
        if cn
        else "[← All cases](README.md) · [By task](README.md#topics) · [By app](APPS.md) · [Videos](VIDEOS.md) · [简体中文](READING.zh-CN.md)",
        "",
        f"**{len(reading)} 篇原始资料**。下方标题概括各篇看点。多家媒体可能报道了同一场演示，分析文章和未实测的教程不计入案例数。"
        if cn
        else f"**{len(reading)} original sources.** Each link describes what to look for. Several writers attended the same briefing. Analysis and untested tutorials are excluded from the case count.",
        "",
        " / ".join(f"[{names[int(cn)]}](#{k})" for k, names in READING_SECTIONS.items()),
        "",
    ]
    for k, names in READING_SECTIONS.items():
        out += [f'<a name="{k}"></a>', "", "## " + names[int(cn)], ""]
        for item in reading:
            if k == item["section"]:
                t = item[lang]
                text = f"**[{t['title']}]({item['url']})** · {item['credit']}<br>{t['summary']}"
                related = sources.get(source_key(item["url"]), [])
                links = []
                for code in dict.fromkeys(related):
                    category = TOPICS[records[code]["category"]][int(cn)]
                    links.append(note_link(code, cn, f"{category} · {code}"))
                if links:
                    text += "<br>" + " / ".join(links)
                out += [text, ""]
    out += [
        "另看[交互设计师](https://x.com/Gavmn/status/2132557245913395223) Cameron Burgess 的[设计展示](https://x.com/supercgeek/status/2132564401391869975)。0:14，箭头指着快速选择工具，旁边写着如何给樱花枝条加蒙版。片中没有展示抠图结果。"
        if cn
        else "Also watch [interaction designer](https://x.com/Gavmn/status/2132557245913395223) Cameron Burgess’s [design reel](https://x.com/supercgeek/status/2132564401391869975). At 0:14 an arrow points to Quick Selection beside instructions for masking a cherry branch. The reel does not show the finished mask.",
        "",
        "[对照早期 CUA 与 Skydive](README.zh-CN.md#cua) · [推荐文章](CONTRIBUTING.zh-CN.md)"
        if cn
        else "[How Skydive differs from early CUA](README.md#cua) · [Suggest a read](CONTRIBUTING.md)",
        "",
    ]
    return "\n".join(out)


def topic_guide(records):
    """Give contributors one concrete example for each accepted category and topic."""
    out = ['<a name="top"></a>', "", "# Choose a task · 选择场景", "",
           "[Contribute](../CONTRIBUTING.md) · [贡献指南](../CONTRIBUTING.zh-CN.md) · "
           "[Browse](../README.md#topics) · [浏览案例](../README.zh-CN.md#topics)", "",
           "Choose a category for the user’s main goal, then pick a topic in that section. "
           "Each example opens a real case. Issue submissions can describe the goal in plain language.", "",
           "按主要目标选场景，再选下属主题。表中示例可直达真实案例。提交 Issue 时用自己的话描述即可。", ""]
    for group in NAVIGATION.values():
        links = [f"[{TOPICS[c][0]} · {TOPICS[c][1]}](#{c})" for c in group["categories"]]
        out.append(f"- **{group['en']} · {group['zh']}**　" + " / ".join(links))
    for cat, picks in LEADS.items():
        spec = CATEGORIES[cat]
        out += ["", f'<a name="{cat}"></a>', "", f"## {spec['en']} · {spec['zh']}", "",
                f"`category` → `{cat}`　[↑ Index · 目录](#top)", "", spec["guide"]["en"], "",
                spec["guide"]["zh"], "", "| `topic` | Task and example · 任务与示例 |", "|---|---|"]
        examples = {}
        for code in [*picks, *records]:
            record = records[code]
            if record["category"] == cat:
                examples.setdefault(record["topic"], code)
        for key, (en, zh) in spec["topics"].items():
            require(key in examples, f"No example for {cat}/{key}")
            code = examples[key]
            anchor = code.lower()
            out.append(f"| `{key}` | {en} · {zh}<br>[{code}]({note_file(code, False)}#{anchor})"
                       f" · [中文]({note_file(code, True)}#{anchor}) |")
    return "\n".join(out + [""])


def pages(records, videos, reading):
    output = {"data/TOPICS.md": topic_guide(records)}
    for suffix, cn in [(".md", False), (".zh-CN.md", True)]:
        output["FIELDWORK" + suffix] = fieldwork_index(records, videos, cn)
        output.update(case_notes(records, videos, cn))
        for prefix, renderer in [("README", render), ("VIDEOS", video_index),
                                 ("READING", reading_index), ("APPS", app_index)]:
            output[prefix + suffix] = renderer(records, videos, cn, reading)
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
    print(f"{len(NAVIGATION)} groups · {len(CATEGORIES)} categories · {sum(len(v['topics']) for v in CATEGORIES.values())} topics")
    print(f"{len(records)} cases · {len(videos)} videos · {len(PICKS) + len(ROBOT_PICKS)} featured · {len(reading)} reads")


if __name__ == "__main__":
    main()
