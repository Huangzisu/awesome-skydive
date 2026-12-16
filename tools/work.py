"""Offline O*NET crosswalk. Occupational tasks, industry contexts and activities are independent."""

import csv
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlencode

BASE = Path(__file__).resolve().parents[1] / "data"
ISSUE = "https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml"
ONLINE = "https://www.onetonline.org"
SIDES = {
    "work": ("Work or provider side", "从业侧"),
    "customer": ("Customer or public side", "用户侧"),
    "demo": ("Practice or simulation", "练习与模拟"),
}
SOC = re.compile(r"\d{2}-\d{4}\.\d{2}")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    data = {}
    for key, value in pairs:
        require(key not in data, f"Repeated JSON field {key!r}")
        data[key] = value
    return data


def parse(text):
    return json.loads(text, object_pairs_hook=unique_keys)


def read_json(path):
    return parse(path.read_text(encoding="utf-8"))


def plain(value):
    return isinstance(value, str) and value.strip() and not re.search(r"[<>\r\n|]", value)


def load_topics(path=BASE / "topics.json"):
    topics = read_json(path)
    for key, group in topics.items():
        require(SLUG.fullmatch(key) and set(group) == {"en", "zh", "guide", "topics"}, key)
        require(group["topics"] and set(group["guide"]) == {"en", "zh"}, key)
        for lang in ("en", "zh"):
            require(plain(group[lang]) and plain(group["guide"][lang]), key)
        for slug, pair in group["topics"].items():
            require(SLUG.fullmatch(slug) and isinstance(pair, list) and len(pair) == 2
                    and all(plain(s) for s in pair), f"{key}/{slug}")
    return topics


class Crosswalk:
    """Read the small 31.1 ID index once. Never infer an occupation from an app."""

    def __init__(self, folder=BASE / "onet"):
        self.families = read_json(folder / "families.json")
        self.industries = read_json(folder / "industries.json")
        self.roles_zh = read_json(folder / "roles.zh-CN.json")
        self.roles = {}
        self.role_of = {}
        self.with_tasks = defaultdict(set)
        with (folder / "occupations.tsv").open(encoding="utf-8", newline="") as data:
            rows = csv.reader(data, delimiter="\t")
            require(next(rows) == ["soc", "title", "task_ids"], "Occupation header")
            for soc, title, numbers in rows:
                require(SOC.fullmatch(soc) and soc not in self.roles and plain(title), soc)
                self.roles[soc] = title
                if not numbers:
                    continue
                self.with_tasks[soc[:2]].add(soc)
                for number in numbers.split(","):
                    value = int(number)
                    require(value > 0 and value not in self.role_of, f"Duplicate task ID {value}")
                    self.role_of[value] = soc
        require(len(self.roles) == 1016 and len(self.role_of) == 18838
                and sum(map(len, self.with_tasks.values())) == 923, "O*NET 31.1 size mismatch")
        require(set(self.families) == {code[:2] for code in self.roles}
                and set(self.with_tasks) == set(self.families) - {"55"}, "Job family mismatch")
        require(set(self.industries) == set("11 21 22 23 31 42 44 48 51 52 53 54 55 56 61 62 71 72 81 93".split()),
                "Industry codes must match the O*NET OnLine industry directory")
        for key, values in self.industries.items():
            require(isinstance(values, list) and len(values) == 4 and all(map(plain, values)), key)
        self.labels = {}
        for key, pair in read_json(folder / "tasks.json").items():
            task = int(key)
            require(key == str(task) and task in self.role_of and isinstance(pair, list)
                    and len(pair) == 2 and all(map(plain, pair)), f"Check task label {key}")
            self.labels[task] = pair
        for code, title in self.roles_zh.items():
            require(code in self.roles and plain(title), code)
        for key, (name, zh, seek) in self.families.items():
            require(plain(name) and plain(zh), key)
            if key == "55":
                require(seek is None, "Family 55 has no Task Statements in 31.1")
            else:
                require(type(seek) is int and seek in self.labels and self.role_of[seek][:2] == key,
                        f"Check requested task for family {key}")

    def validate(self, tag, code):
        require(isinstance(tag, dict) and tag and set(tag) <= {"direct", "related", "industry", "side"},
                f"{code} invalid work fields")
        seen = set()
        for kind in ("direct", "related"):
            if kind not in tag:
                continue
            ids = tag[kind]
            require(isinstance(ids, list) and ids, f"{code} empty {kind} list")
            for task in ids:
                require(type(task) is int and task in self.labels and task not in seen,
                        f"{code} unknown, unlabeled or repeated Task ID {task}")
                seen.add(task)
        if "industry" in tag or "side" in tag:
            require(tag.get("industry") in self.industries and tag.get("side") in SIDES,
                    f"{code} supply an industry code and its evidence side")

    def codes(self, records):
        return Coverage(self, records)


class Coverage:
    """Count a case once per family. Direct takes precedence within a family."""

    def __init__(self, ref, records):
        self.ref = ref
        self.by_task = defaultdict(lambda: defaultdict(list))
        self.sectors = {key: {side: [] for side in SIDES} for key in ref.industries}
        self.family = {key: {"direct": set(), "related": set()} for key in ref.families}
        self.occupations = defaultdict(set)
        self.tasks = set()
        for code, record in records.items():
            tag = record.get("work", {})
            if "industry" in tag:
                self.sectors[tag["industry"]][tag["side"]].append(code)
            for kind in ("direct", "related"):
                for task in tag.get(kind, []):
                    soc = ref.role_of[task]
                    self.by_task[task][kind].append(code)
                    self.family[soc[:2]][kind].add(code)
                    if kind == "direct":
                        self.occupations[soc[:2]].add(soc)
                        self.tasks.add(task)
        for matches in self.family.values():
            matches["related"] -= matches["direct"]
        self.direct = set().union(*(v["direct"] for v in self.family.values()))
        self.related_only = set().union(*(v["related"] for v in self.family.values())) - self.direct
        self.direct_families = sum(bool(v["direct"]) for v in self.family.values())
        self.direct_roles = sum(map(len, self.occupations.values()))
        self.sector_counts = {side: sum(len(v[side]) for v in self.sectors.values()) for side in SIDES}
        self.work_sectors = sum(bool(v["work"]) for v in self.sectors.values())

    def families_with_links(self, cn, examples=()):
        """Small, phone-friendly directory for the project front page."""
        n = int(cn)
        ext = ".zh-CN.md" if cn else ".md"
        jobs = "OCCUPATIONS" + ext
        industries = "INDUSTRIES" + ext

        def p(en, zh):
            return zh if cn else en

        def group(label, names, dest, stem, counts):
            if not counts:
                return []
            links = []
            for key, count in counts:
                total = f" ({count})" if count else ""
                links.append(f"[{names[key][n]}]({dest}#{stem}-{key}){total}")
            return [f"- **{label}**　" + " · ".join(links)]

        out = [
            '<a name="work"></a>', "",
            p("## Find a demo by job or industry", "## 按职业或行业找演示"), "",
            p(f"**[O*NET® occupations]({jobs})** · {len(self.direct)} cases match tasks in "
              f"{self.direct_roles} occupations across {self.direct_families} of {len(self.ref.with_tasks)} job families. "
              f"[Find a gap to fill]({jobs}#gaps).",
              f"**[O*NET® 职业目录]({jobs})** · {len(self.direct)} 条案例直接对应 {self.direct_roles} 个职业的任务，"
              f"覆盖有任务说明的 {len(self.ref.with_tasks)} 个大类中的 {self.direct_families} 类。"
              f"[查看还缺哪些实测]({jobs}#gaps)。"), "",
            *examples,
        ]
        jobs_with_tasks = [(key, len(matches["direct"])) for key, matches in self.family.items()
                           if key in self.ref.with_tasks]
        for present, label in [(True, p("Direct matches", "有直接实测")),
                               (False, p("Still looking", "待补直接实测"))]:
            out += group(label, self.ref.families, jobs, "soc",
                         [(key, count) for key, count in jobs_with_tasks if bool(count) == present])
        out += ["", p(f"**[All {len(self.sectors)} industries]({industries})** · {self.work_sectors} have examples "
                      f"from the provider side. [Contribute to the others]({industries}#gaps).",
                      f"**[全部 {len(self.sectors)} 个行业]({industries})** · {self.work_sectors} 个有从业侧记录。"
                      f"[为其他行业补充实测]({industries}#gaps)。"), ""]
        for group_id, label in [("work", p("Provider side", "有从业侧记录")),
                                ("other", p("Customer or practice only", "仅用户侧或模拟")),
                                ("empty", p("No examples yet", "还没有案例"))]:
            selected = []
            for key, sides in self.sectors.items():
                kind = "work" if sides["work"] else "other" if any(sides.values()) else "empty"
                if group_id == kind:
                    selected.append((key, len(sides["work"])))
            out += group(label, self.ref.industries, industries, "industry", selected)
        return out + ["", p(f"A booking on the [patient side]({industries}#industry-62) leaves [clinic scheduling]({jobs}#soc-31) open for a staff demo. "
                             f"[Sources and licensing](data/onet/README.md)",
                             f"[患者挂号]({industries}#industry-62)是医疗行业的用户体验。[诊所端排班]({jobs}#soc-31)要看工作人员的操作。"
                             f"[数据来源与许可](data/onet/README.md)"), ""]


    def directory(self, cn, industry, entry):
        """Render a bilingual index with a source link for every match."""
        n = int(cn)
        ext = ".zh-CN.md" if cn else ".md"
        prefix = "INDUSTRIES" if industry else "OCCUPATIONS"
        other = "OCCUPATIONS" if industry else "INDUSTRIES"
        groups = self.ref.industries if industry else self.ref.families
        stem = "industry" if industry else "soc"
        selector = "industry?i=" if industry else "family?f="

        def p(en, zh):
            return zh if cn else en

        def name(k):
            return f"[{k} · {groups[k][n]}](#{stem}-{k})"

        def seek(k, task=None):
            tag = f"Industry {k} · {groups[k][n]}" if industry else (
                f"O*NET-SOC {self.ref.role_of[task]} · Task {task} · {self.ref.labels[task][n]}")
            link = ISSUE + "&" + urlencode({"work": tag})
            prompt = groups[k][2 + n] if industry else self.ref.labels[task][n]
            return f"[{prompt}]({link})"

        def role(task):
            code = self.ref.role_of[task]
            title = self.ref.roles[code]
            if cn:
                title = self.ref.roles_zh.get(code, title)
            return f"[{title}]({ONLINE}/link/summary/{code}) · " + f"`{code}`"

        switch = p("Job families", "职业大类") if industry else p("Industries", "行业")
        title = p("Skydive by industry", "按行业找 Skydive 案例") if industry else p(
            "Skydive by occupation", "按职业找 Skydive 案例")
        translation = prefix + (".md" if cn else ".zh-CN.md")
        out = [
            '<a name="directory"></a>', "", "# " + title, "",
            f"[{p('← All cases', '← 全部案例')}](README{ext}) · [{switch}]({other}{ext}) · "
            f"[{p('Apps', '应用')}](APPS{ext}) · [{p('Open calls', '征集方向')}](#gaps) · "
            f"[{p('简体中文', 'English')}]({translation})", "",
        ]
        if industry:
            counts = self.sector_counts
            out += [
                p(f"**{len(groups)} industries** in the [O*NET® OnLine directory]({ONLINE}/find/industry). "
                  f"{self.work_sectors} have a provider-side example.",
                  f"按 [O*NET® OnLine 行业目录]({ONLINE}/find/industry)列出 **{len(groups)} 个行业**。"
                  f"其中 {self.work_sectors} 个有从业侧记录。"), "",
                p("Each case with a clear industry context appears once here. Work means a task on the service or production side. "
                  "A customer uses that service. Practice covers training projects, mock sites and simulations. "
                  "The setting does not establish anyone’s employer or a production deployment.",
                  "只有行业背景明确的案例才进本页，每条只列一次。从业侧指提供服务或制作产品，用户侧指使用服务，练习与模拟包括教学项目、测试站和仿真。"
                  "标签不推断雇主或实际部署情况。"), "",
                p("| Industry | Work | User / Demo |", "| 行业 | 从业侧 | 用户侧 / 模拟 |"), "|---|---:|---:|",
            ]
            for k, sides in self.sectors.items():
                out.append(f"| {name(k)} | **{len(sides['work'])}** | "
                           f"{len(sides['customer'])} / {len(sides['demo'])} |")
            out.append(f"| **{p('Total', '合计')}** | **{counts['work']}** | "
                       f"{counts['customer']} / {counts['demo']} |")
        else:
            total_roles = sum(map(len, self.ref.with_tasks.values()))
            out += [
                p(f"**{self.direct_families} of {len(self.ref.with_tasks)} families** with task descriptions have direct matches. "
                  f"**{len(self.direct)} distinct cases** match {len(self.tasks)} tasks in {self.direct_roles} occupations.",
                  f"有任务说明的 {len(self.ref.with_tasks)} 个职业大类里，**{self.direct_families} 类有直接案例**。"
                  f"去重后共 **{len(self.direct)} 条案例**，对应 {self.direct_roles} 个职业的 {len(self.tasks)} 项任务。"), "",
                p(f"Another {len(self.related_only)} cases have only a related match. "
                  f"[Filter by job, app or outcome](data/onet/README.md#browse).",
                  f"另有 {len(self.related_only)} 条只有相近操作。"
                  f"[按职业、软件或结果筛选](data/onet/README.md#browse)。"), "",
                p(f"[O*NET® 31.1](data/onet/README.md) covers {total_roles:,} occupations with {len(self.ref.role_of):,} task descriptions. "
                  f"The [official directory]({ONLINE}/find/family) also includes family 55, which has no task descriptions in this release.",
                  f"[O*NET® 31.1](data/onet/README.md) 中 {total_roles:,} 个职业有任务说明，共 {len(self.ref.role_of):,} 项。"
                  f"[官方目录]({ONLINE}/find/family)另列 55 类，该版无对应任务说明。"), "",
                p("**Direct** means the source describes an attempt at that action, including failed attempts and demos. "
                  "**Related only** means a similar step or different role. Each case counts once per family, with direct taking priority. "
                  "One case can span families. The match says nothing about the author’s job or the success of the task.",
                  "**直接**指原作者尝试过这项操作，包括失败和演示。**仅相近**指只做了相似步骤或角色不同。"
                  "同一案例在每类只计一次，优先计直接，可跨类。匹配依据是操作，作者职业和任务成败需另看来源。"), "",
                p("| Job family | Direct | Related only |",
                  "| 职业大类 | 直接 | 仅相近 |"), "|---|---:|---:|",
            ]
            for k, matches in self.family.items():
                size = len(self.ref.with_tasks.get(k, ()))
                if size:
                    hits = len(self.occupations[k])
                    roles = p(f"{hits} of {size} roles matched", f"直接覆盖 {hits} / {size} 个职业")
                    out.append(f"| {name(k)}<br>{roles} | **{len(matches['direct'])}** | {len(matches['related'])} |")
                else:
                    out.append(f"| {name(k)} | — | — |")
        out += ["", '<a name="gaps"></a>', "", p("## Where examples are missing", "## 还缺哪些实测"), "",
                p("These are requests for firsthand reports. Follow a link to share a public source, the steps and the outcome.",
                  "以下是尚缺实测的征集方向。点击任务名填入公开来源、操作与结果即可投稿。"), ""]
        for k, values in groups.items():
            if industry:
                if not self.sectors[k]["work"]:
                    out.append(f"- {name(k)}　{seek(k)}")
            elif values[2] and not self.family[k]["direct"]:
                out.append(f"- {name(k)}　{seek(k, values[2])}")
        out += ["", p("Titles open the original source. ▶ marks video. Follow the case ID for the full notes.",
                      "点击标题打开原始来源。▶ 表示视频。点案例编号可读完整记录。"), ""]
        for k, values in groups.items():
            out += [f'<a name="{stem}-{k}"></a>', "", f"## {k} · {values[n]}", ""]
            directory = f"[{p('O*NET directory', '官方目录')}]({ONLINE}/find/{selector}{k})"
            if industry:
                sides = self.sectors[k]
                if any(sides.values()):
                    for side, ids in sides.items():
                        if ids:
                            out += [f"**{SIDES[side][n]} · {len(ids)}**", ""]
                            out += ["- " + entry(c) for c in reversed(ids)] + [""]
                else:
                    out += [p("No records yet.", "暂无记录。"), ""]
                out += [p("Wanted", "征集") + " · " + seek(k), ""]
            elif k not in self.ref.with_tasks:
                out += [p("Listed for completeness. No Task Statements in release 31.1.",
                          "保留官方分类。31.1 版未收录该类的任务说明。"), ""]
            else:
                tasks = [tid for tid in self.by_task if self.ref.role_of[tid][:2] == k]
                tasks.sort(key=lambda tid: (self.ref.role_of[tid], tid))
                if not tasks:
                    out += [p("No direct or related cases yet.", "暂无直接或相近案例。"), ""]
                last = None
                for tid in tasks:
                    soc = self.ref.role_of[tid]
                    if last != soc:
                        out += ["### " + role(tid), ""]
                        last = soc
                    out += [f'<a name="task-{tid}"></a>', "", f"**{self.ref.labels[tid][n]}** · Task {tid}", ""]
                    for kind, badge in [("direct", ""), ("related", p("Related · ", "相近 · "))]:
                        out += ["- " + badge + entry(c) for c in reversed(self.by_task[tid].get(kind, ()))]
                    out += [""]
                task = values[2]
                out += [p("Wanted", "征集") + " · " + role(task) + f" · {seek(k, task)} · Task {task}", ""]
            out += [f"[{p('↑ Directory', '↑ 返回目录')}](#directory) · {directory}", ""]
        return "\n".join(out + [attribution(cn), ""])


def attribution(cn):
    if cn:
        return ("职业编码与任务选自美国劳工部就业与培训管理局（USDOL/ETA）的 "
                "[O*NET® 31.1 数据库](https://www.onetcenter.org/database.html)，依 "
                "[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 使用。"
                "O*NET® 是 USDOL/ETA 的商标。社区选编、翻译并关联了案例。USDOL/ETA 未批准、背书或测试这些修改。"
                "[来源与版本](data/onet/README.md)")
    return ("Adapted from the [O*NET® 31.1 Database](https://www.onetcenter.org/database.html) by the U.S. Department of Labor, "
            "Employment and Training Administration (USDOL/ETA), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). "
            "O*NET® is a trademark of USDOL/ETA. We selected, translated and linked tasks to cases. "
            "USDOL/ETA has not approved, endorsed or tested these changes. [Sources and version](data/onet/README.md)")
