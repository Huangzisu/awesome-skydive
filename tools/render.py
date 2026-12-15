"""Validate public records and render both GitHub reading lists. Python 3.9+."""
import argparse
import datetime
import json
from collections import Counter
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
# Hand-picked starting points. The links and source credits come from the records.
PICKS = {
    'SD-001': ('Can it remember whose voice to listen for after a game?', '玩过一局游戏后，还记得该听谁说话吗？'),
    'SD-013': ('From pantry measurements to a drawer model and cut list', '量完厨房尺寸，直接拿到抽屉模型和下料单'),
    'SD-054': ('Find a bug by using an app and record what happened', '只看界面找 Bug，并录下操作过程'),
    'SD-062': ('The right app was already open. The agent launched an old copy.', '想继续原来的会话，助手却打开了旧版 Codex'),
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

def render(records, cn):
    rows = list(records.values())
    n = int(cn)
    lang = 'zh' if cn else 'en'
    counts = Counter(r['category'] for r in rows)
    urls = len({r['source']['url'] for r in rows})
    posts = len({r['source']['url'] for r in rows if r['source']['platform']=='X'})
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
        pick('A community collection of [OpenAI Skydive](https://openai.com/index/meet-skydive/) workflows, demos and failures. Each entry links back to the person who tried it.',
             '一份由社区整理的 [OpenAI Skydive](https://openai.com/index/meet-skydive/) 使用案例集。收录真实操作、公开演示和失败经历，每条都附原始来源。'), '',
        pick(f'**{len(rows)} cases** across **{len(counts)} categories** · {urls} source links, including {posts} posts on X.',
             f'**{len(rows)} 个案例** · **{len(counts)} 类场景** · {urls} 个来源链接，其中包含 {posts} 条 X 帖子。'), '',
        pick('## Start here','## 从这几条看起'), '',
    ]
    for code, desc in PICKS.items():
        if code in records:
            r = records[code]
            out.append(f"- **{r['apps']}** · {link(r, desc[n])}")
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
        out.extend([pick('| Case and source | What happened | Outcome |','| 场景与原帖 | 实际经历 | 作者反馈 |'),'|---|---|'])
        for r in rows:
            if r['category']!=cat:
                continue
            s,c = r['source'],r[lang]
            credit = s['credit'].replace('@', '') if s['platform']=='X' else s['credit']
            credit = credit.replace('_',r'\_')
            out.append(f"| **{link(r,c['title'])}**<br>{r['apps']} | {c['summary']} | {labels(r)}<br>{s['platform']} · {credit}<br>{r['id']} |")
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

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='Fail if the checked-in reading lists are stale')
    args = parser.parse_args()
    records = load()
    for name,cn in [('README.md',False),('README.zh-CN.md',True)]:
        path = ROOT/name
        output = render(records,cn)
        if args.check:
            require(output == path.read_text(encoding='utf-8'), f'Run python3 tools/render.py to update {name}')
        else:
            path.write_text(output,encoding='utf-8')
    print(f'{len(records)} cases · {len(set(r["source"]["url"] for r in records.values()))} distinct sources · two reading lists')

if __name__ == '__main__':
    main()
