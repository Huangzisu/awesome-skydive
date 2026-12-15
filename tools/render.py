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
    'live': ('Live monitoring', '实时监听与跟随'),
    'guidance': ('On-screen guidance', '指点与教学'),
    'design': ('Design and diagrams', '视觉编辑与制图'),
    'media': ('Audio and video', '音视频制作'),
    'office': ('Office and communication', '办公与通信'),
    'research': ('Research and verification', '检索与核对'),
    'data': ('Data analysis', '数据与分析'),
    'development': ('Development and testing', '软件测试与开发'),
    'desktop': ('Desktop workflows', '桌面与服务操作'),
    'games': ('Games and spatial control', '游戏与空间控制'),
}
OUTCOMES = {
    'reported': ('Reported done', '自述完成'),
    'partial': ('Partial', '部分完成'),
    'blocked': ('Blocked', '遇阻'),
    'unknown': ('Unclear', '结果未明'),
}
# Keep featured titles short enough for a three-column GitHub gallery.
PICKS = {
    'SD-017': ('Rig a 3D scorpion', '给机械蝎子绑定骨骼'),
    'SD-054': ('Hunt for bugs in a live app', '只看界面，能找到 Bug 吗？'),
    'SD-049': ('Build an Excel dashboard', '一句话做出 Excel 看板'),
    'SD-026': ('Start a track in Ableton', '用语音在 Ableton 里编曲'),
    'SD-028': ('Turn research into a video', '把查资料的过程剪成视频'),
    'SD-076': ('A 7-second Minecraft fail', '挖钻石翻车的 7 秒录像'),
}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def load():
    records = {}
    seen = set()
    for i, line in enumerate((ROOT/'data/cases.jsonl').read_text(encoding='utf-8').splitlines(), 1):
        item = json.loads(line)
        require(set(item) == {'id','category','apps','status','en','zh','source'}, f'Fields on line {i}')
        code = item['id']
        require(re.fullmatch(r'SD-[0-9]{3,}', code) and code not in records, f'Invalid or repeated ID {code}')
        require(item['category'] in TOPICS and item['status'] in OUTCOMES, code)
        s = item['source']
        require(set(s) - {'session'} == {'url','date','platform','credit'}, code)
        datetime.date.fromisoformat(s['date'])
        u = urlparse(s['url'])
        require(u.scheme == 'https' and u.hostname and not u.username and not u.password, code)
        require(u.hostname not in {'localhost','127.0.0.1','::1'} and not re.search(r'[\s<>\\()]',s['url']), code)
        if s['platform']=='X':
            require(u.hostname == 'x.com' and re.fullmatch(r'/[A-Za-z0-9_]+/status/[0-9]+',u.path), code)
            require(s['credit'].lower() == '@' + u.path.split('/')[1].lower(), code)
        for lang in ['zh','en']:
            require(set(item[lang])=={'title','summary'}, code)
        for v in [item['apps'], *item['en'].values(), *item['zh'].values(), *s.values()]:
            require(isinstance(v,str) and v.strip() and not re.search(r'[\r\n<>|]',v),code)
        key = (s['url'],item['en']['title'].casefold())
        require(key not in seen, f'Duplicate {code}')
        seen.add(key)
        records[code] = item
    return records

def load_videos(records):
    videos = json.loads((ROOT/'data/videos.json').read_text(encoding='utf-8'))
    seen = set()
    for code, media in videos.items():
        require(code in records and records[code]['source']['platform'] == 'X', code)
        require(type(media['seconds']) is int and media['seconds'] > 0, code)
        url = records[code]['source']['url']
        require(url not in seen, f'Repeated video source for {code}')
        seen.add(url)
        if 'poster' in media:
            require(re.fullmatch(r'https://pbs\.twimg\.com/[\w./-]+\.jpg',media['poster']), code)
    for code in PICKS:
        require('poster' in videos.get(code, {}), f'Missing poster for {code}')
    return videos

def duration(media):
    minutes, seconds = divmod(media['seconds'], 60)
    return f'{minutes}:{seconds:02}'

def gallery(records, videos, n):
    result = ['<table>']
    codes = list(PICKS)
    for start in range(0, len(codes), 3):
        result.append('<tr>')
        for code in codes[start:start+3]:
            title = escape(PICKS[code][n])
            source = records[code]['source']
            href = escape(source['url'])
            credit = escape(source['credit'].lstrip('@'))
            poster = escape(videos[code]['poster'])
            runtime = duration(videos[code])
            result.extend([
                '<td width="33%" valign="bottom">',
                f'<a href="{href}"><img src="{poster}" alt="{title}" width="300"></a><br>',
                f'<a href="{href}"><strong>▶ {title}</strong></a><br>',
                f'<sub>{runtime} · X / {credit}</sub>',
                '</td>',
            ])
        result.append('</tr>')
    return result + ['</table>']

def render(records, videos, cn):
    rows = list(records.values())
    n = int(cn)
    lang = 'zh' if cn else 'en'
    counts = Counter(r['category'] for r in rows)
    index = 'VIDEOS.zh-CN.md' if cn else 'VIDEOS.md'
    def pick(en, zh):
        return zh if cn else en
    def link(r, label):
        return f"[{label}]({r['source']['url']})"
    def topic(k):
        return f'[{TOPICS[k][n]}](#{k}) · {counts[k]}'
    def labels(r):
        return OUTCOMES[r['status']][n]
    issue = 'https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml'
    out = [
        '# 🪂 Awesome Skydive', '',
        pick('**English** · [简体中文](README.zh-CN.md)', '[English](README.md) · **简体中文**') + '　/　'
        + pick('[Submit a case]', '[提交案例]') + f'({issue})　/　'
        + pick('[Get the data]', '[下载数据]') + '(data/cases.jsonl)', '',
        pick('What happens when people put [OpenAI Skydive](https://openai.com/index/meet-skydive/) to work on their Macs?',
             '大家都在用 [OpenAI Skydive](https://openai.com/index/meet-skydive/) 操作 Mac 做什么？'), '',
        pick(f'**[{len(videos)} videos]({index})** · **[{len(rows)} cases](#browse-by-task)** · **{len(counts)} categories** · [Where it broke](#blocked)',
             f'**[{len(videos)} 条视频]({index})** · **[{len(rows)} 个案例](#按任务浏览)** · **{len(counts)} 类场景** · [遇阻案例](#blocked)'), '',
        pick('## Skydive in action','## 精选视频'), '',
        *gallery(records, videos, n), '',
        pick(f'**[Browse all {len(videos)} videos →]({index})** · Click a thumbnail to watch the original post on X.',
             f'**[查看全部 {len(videos)} 条视频 →]({index})** · 点击封面，前往 X 原帖播放。'),
    ]
    out += ['',pick('## Browse by task','## 按任务浏览'),'',
            '| '+pick('Interaction and creation | Research and control','互动与创作 | 研究与操作')+' |','|---|---|']
    keys = list(TOPICS)
    half = len(keys)//2
    for a,b in zip(keys[:half],keys[half:]):
        out.append(f'| {topic(a)} | {topic(b)} |')
    out += ['',pick('> Outcomes reflect what the source reported. A completed workflow may still produce errors. No case has been independently rerun for this list.',
                    '> 结果以作者自述为准。即使操作完成，产物也可能有错。维护者尚未逐条复测。'), '',
            pick('[Jump to all blocked cases](#blocked) · [How we select cases](#method)',
                 '[直接看遇阻案例](#blocked) · [收录方法](#method)'), '']
    def section(anchor,title):
        out.extend([f'<a name="{anchor}"></a>', '', '## '+title, ''])
    section('blocked',pick('Where it broke','遇阻案例'))
    for r in rows:
        if r['status']=='blocked':
            out.append(f"- {link(r,r['apps'])} — {r[lang]['summary']}")
    out += ['']
    for cat, names in TOPICS.items():
        section(cat,names[n])
        out.extend([pick('| Case and source | What happened | Outcome |','| 场景与原帖 | 实际经历 | 作者反馈 |'),'|---|---|---|'])
        for r in rows:
            if r['category']!=cat:
                continue
            s,c = r['source'],r[lang]
            credit = s['credit'].replace('@', '') if s['platform']=='X' else s['credit']
            credit = credit.replace('_',r'\_')
            prefix = f"▶ {duration(videos[r['id']])} · " if r['id'] in videos else ''
            out.append(f"| **{link(r,prefix+c['title'])}**<br>{r['apps']} | {c['summary']} | {labels(r)}<br>{s['platform']} · {credit}<br>{r['id']} |")
        out.extend(['',pick('[Back to categories](#browse-by-task)','[返回分类](#按任务浏览)'), ''])
    section('method',pick('How we select cases','收录方法'))
    out += [pick('The initial collection covers December 14–15, 2026. It draws on first-person accounts and demos in English, Chinese and Japanese from X, Reddit, Hacker News, GitHub and personal blogs. We exclude wish lists and reposts that add no observations.',
                 '首批收录 2026 年 12 月 14 至 15 日的公开体验与演示，涵盖 X、Reddit、Hacker News、GitHub 与个人博客上的中英日文材料。仅表达使用意愿、没有新增观察的转述均未计入。'), '',
            pick('One source can document several tasks. Six entries share one livestream, grouped under `altryne-live` in the data. Some Reddit links open a thread. Search the thread for the word after “comment”. Early adopters and public demos are overrepresented. Do not infer usage frequency or product success rates from this list.',
                 '一条来源可以包含多个任务。其中六条来自同场直播，数据中以 `altryne-live` 分组。部分 Reddit 链接指向讨论串，可以用 comment 后面的词定位评论。早期用户与演示占比较高，样本分布不能代表使用频率或产品成功率。'), '',
            pick('**Reported done** means the author describes accomplishing the immediate task. **Partial** covers incomplete or mixed results. **Blocked** means the requested outcome failed. **Unclear** means the source does not establish the outcome.',
                 '**自述完成** 表示作者描述了目标达成或产物生成。**部分完成** 包含中途受阻和有成有败的情形。**遇阻** 表示明确没达成原目标。**结果未明** 表示来源没有交代足够的结果信息。'), '',
            pick('## Contribute','## 参与贡献'), '',
            pick(f'[Suggest a case]({issue}) with a public link and what happened, or [send a pull request](CONTRIBUTING.md). Corrections and failed attempts are welcome.',
                 f'欢迎[提交案例]({issue})或[发起 Pull Request](CONTRIBUTING.md)。请附公开链接和实际结果，也欢迎失败案例与勘误。'), '',
            pick('Independent community project, unaffiliated with OpenAI. The [MIT license](LICENSE) covers the original code and editorial material here. Linked posts and media belong to their respective authors.',
                 '本项目由社区独立维护，与 OpenAI 无隶属关系。[MIT 许可证](LICENSE)适用于仓库内的原创代码和编辑内容。外链原帖与媒体的权利归原作者所有。'), '']
    return '\n'.join(out)

def video_index(records, videos, cn):
    n = int(cn)
    lang = 'zh' if cn else 'en'
    out = ['# Skydive 视频索引' if cn else '# Skydive video index', '',
           '[← 返回案例库](README.zh-CN.md) · [English](VIDEOS.md)' if cn else
           '[← All cases](README.md) · [简体中文](VIDEOS.zh-CN.md)', '',
           f'共 {len(videos)} 条，按场景分组，每组从短到长。点击标题前往 X 原帖。时长取整到秒，指整段视频的长度。' if cn else
           f'{len(videos)} videos grouped by task, shortest first in each group. Titles open the original posts on X. Times are full clip lengths rounded to the nearest second.', '',
           '标记依据为原帖的视频附件信息。部分视频涉及多个任务，反馈按原作者描述整理。' if cn else
           'The video tag comes from attachment metadata. A clip may cover multiple tasks. Outcomes reflect the author’s report.', '']
    for key, name in TOPICS.items():
        codes = sorted((c for c in videos if records[c]['category']==key),
                       key=lambda c: videos[c]['seconds'])
        if not codes:
            continue
        out.extend(['## '+name[n], '',
                    '| 时长 | 视频原帖 | 场景 | 作者 |' if cn else '| Length | Watch on X | App or context | Creator |',
                    '|---:|---|---|---|'])
        for code in codes:
            r = records[code]
            title = r[lang]['title']
            s = r['source']
            credit = s['credit'].lstrip('@').replace('_',r'\_')
            out.append(f"| {duration(videos[code])} | [▶ {title}]({s['url']}) | {r['apps']} | {credit} |")
        out.append('')
    return '\n'.join(out)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='Fail if the checked-in reading lists are stale')
    args = parser.parse_args()
    records = load()
    videos = load_videos(records)
    for prefix, renderer in [('README', render), ('VIDEOS', video_index)]:
        for suffix,cn in [('.md',False),('.zh-CN.md',True)]:
            path = ROOT/(prefix+suffix)
            output = renderer(records,videos,cn)
            if args.check:
                require(output == path.read_text(encoding='utf-8'), f'Run python3 tools/render.py to update {path.name}')
            else:
                path.write_text(output,encoding='utf-8')
    print(f'{len(records)} cases · {len(videos)} videos · {len(PICKS)} featured')

if __name__ == '__main__':
    main()
