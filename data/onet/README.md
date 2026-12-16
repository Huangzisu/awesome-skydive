# How the work index is built · 职业与行业索引

[Job families](../../OCCUPATIONS.md) · [职业大类](../../OCCUPATIONS.zh-CN.md) · [Industries](../../INDUSTRIES.md) · [行业](../../INDUSTRIES.zh-CN.md)

Every case has one [activity and subtopic](../TOPICS.md). Occupational matches and industry context are optional, independent annotations. A role describes the **action**. A sector describes the **setting**. We do not infer the person’s job title, employer or a successful deployment.

每条案例有一个操作主题。职业看**做了什么**，行业看**在哪类业务中发生**。两者都可以留空。按证据标注，不猜测作者任职情况，不以演示推断上线。

| Question · 问题 | Field · 字段 | Evidence · 判断依据 |
|---|---|---|
| Did someone try the action? 是否直接做了这一步？ | `direct` | The action and its purpose match an occupational task. A failed attempt can qualify. 目的和操作都吻合，失败也可收。 |
| Was only a similar step shown? 只有相像的步骤？ | `related` | A different role, a simplified analogue or part of the task. 角色不同、简化模拟或只完成外围步骤。 |
| Is the business context clear? 行业明确吗？ | `industry` + `side` | One O*NET OnLine industry code with `work`, `customer` or `demo`. 每条至多一个行业，分从业侧、用户侧、练习与模拟。 |

- SD-410 reads census data and draws a county map. Two geography tasks map to one case in family 19. 同一案例可对应多项任务，同一大类去重。
- SD-378 uses the patient side of Zocdoc. We record industry 62 with `customer`. The clinic's scheduling task remains open. 患者预约只计入医疗行业用户侧。
- SD-226 operates physical robot arms. This is an operation example and a related packing task. A factory deployment would need separate evidence. 操作真机直接命中机器人任务，礼盒装配只作为包装作业的相近示例。

A family counts a case once, preferring direct matches. A case can belong to multiple families, so never add family totals to estimate unique cases. Distinct case IDs, occupations and Task IDs have separate counts. The outcome stays in `status`. Empty groups mean no matching record here.

同类中直接匹配优先。跨类不能直接相加。案例、职业、任务各自去重。结果仍由 `status` 表示。空白只反映本库尚缺记录。

## Data and reproducibility · 数据与复核

- [Job families](https://www.onetonline.org/find/family) and [industries](https://www.onetonline.org/find/industry) supply two different code systems. The navigation groups follow O*NET OnLine, including grouped industries and Government (93). Do not treat the two-digit keys as interchangeable.
- [occupations.tsv](occupations.tsv) retains the codes, titles and Task IDs from the [O*NET® 31.1 Database](https://www.onetcenter.org/database.html). All 1,016 occupations are listed. 923 have 18,838 task statements across 22 families. Family 55 has no published Task Statements in this release.
- [families.json](families.json) stores English, Chinese and a task to request. [industries.json](industries.json) stores both names and two editorial prompts. These prompts are invitations for reports and never contribute to case counts.
- [tasks.json](tasks.json) contains short editorial descriptions in English and Chinese. [roles.zh-CN.json](roles.zh-CN.json) supplies Chinese names for selected roles. Add a label for a new Task ID after comparing the original statement. The English occupation title is the fallback.
- 中文标签与任务短语是社区编辑的译写。职业大类和行业使用不同的编号体系。征集方向不计入案例。可先用编号查原始职业条目，再补充对应任务的短语。

<a name="browse"></a>

## Find cases and open calls · 查询案例和征集方向

Run from the project root with Python 3.9 or later. These examples work offline. 在仓库根目录运行，使用 Python 3.9 以上版本，无需联网。

```sh
python3 tools/onet.py --role "Geographers"
python3 tools/onet.py --role 17-2199.08
python3 tools/onet.py --task 5503
python3 tools/onet.py --family 51 --match direct --video
python3 tools/onet.py --industry 62 --side customer --app Zocdoc
python3 tools/onet.py --category robotics --topic grasp --status partial
python3 tools/onet.py --family 17 --app FreeCAD --jsonl
python3 tools/onet.py --gaps
```

- `--family`, `--role` and `--task` select one occupational scope. Combine it with an industry, side, app, [topic](../TOPICS.md) or outcome. `--video` requires an indexed recording. `--jsonl` emits one original row per case.
- `--match direct` and `--match related` use the strongest match **within that scope**. For example, a robot task can match engineering directly and packing only indirectly. `--match unmapped` finds cases without an occupational link. `--gaps` lists families without direct matches and industries without provider-side reports.
- 职业范围用 `--family`、`--role` 或 `--task` 三选一，可叠加行业、角色、应用、[主题](../TOPICS.md)和结果。`--video` 只保留有索引原片的记录，`--jsonl` 按案例输出原始数据，每个编号一行。
- `--match direct` 和 `--match related` 以所选职业范围内最强的证据为准。操作机器人可以直接对应工程任务，同时只与包装工相近。`--match unmapped` 查看尚未建立职业对应的记录。`--gaps` 列出缺少直接记录的职业大类与缺少从业侧记录的行业。

To verify the compact file byte for byte, save the official [occupation CSV](https://www.onetcenter.org/dl_files/database/db_31_1_csv/occupation_data.csv) and [task CSV](https://www.onetcenter.org/dl_files/database/db_31_1_csv/task_statements.csv) together outside the repo, preserving their names. Run `python3 tools/onet.py --verify /path/to/csv-folder`. This checks the source mapping only. Case assignments require human review.

把两份官方 CSV 原名保存在仓库外同一目录，运行上述校验命令可复核职业及任务归属。案例与职业之间的对应关系由社区审核。

## Attribution · 署名

Adapted from the [O*NET® 31.1 Database](https://www.onetcenter.org/database.html) by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA), developed by the National Center for O*NET Development. Used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). O*NET® is a trademark of USDOL/ETA. Awesome Skydive selected fields, grouped Task IDs, translated names, paraphrased tasks and added the links to cases. USDOL/ETA has not approved, endorsed or tested these changes. See the [database license](https://www.onetcenter.org/license_db.html).

本目录中的 O*NET 数据及其改编内容适用 CC BY 4.0。原始案例、录屏和外链文章的权利归各自作者。
