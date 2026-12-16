"""Look up occupational examples offline or check the compact index against two 31.1 CSVs."""

import argparse
from collections import defaultdict
import csv
import json
from pathlib import Path

if __package__:
    from . import render, work
else:
    import render
    import work


def csv_index(folder):
    def rows(filename):
        with (folder / filename).open(encoding="utf-8-sig", newline="") as stream:
            yield from csv.DictReader(stream)

    roles, tasks, seen = {}, defaultdict(list), set()
    for row in rows("occupation_data.csv"):
        code = row["O*NET-SOC Code"]
        work.require(code not in roles, f"Duplicate role {code}")
        roles[code] = row["Title"]
    for row in rows("task_statements.csv"):
        code, task = row["O*NET-SOC Code"], int(row["Task ID"])
        work.require(code in roles and task not in seen, f"Check source row {code} / {task}")
        tasks[code].append(task)
        seen.add(task)
    lines = ["soc\ttitle\ttask_ids"]
    for code, title in sorted(roles.items()):
        lines.append("\t".join([code, title, ",".join(map(str, sorted(tasks[code]))) or '""']))
    return "\n".join(lines) + "\n"


def gaps(index):
    """Use the same counting and evidence thresholds as the published directories."""
    ref = index.ref
    for key, match in index.family.items():
        en, zh, task = ref.families[key]
        if task and not match["direct"]:
            print(f"SOC {key} · {en} · {zh} · Task {task} · " + " / ".join(ref.labels[task]))
    for key, sides in index.sectors.items():
        if not sides["work"]:
            en, zh, request, prompt = ref.industries[key]
            print(f"Industry {key} · {en} · {zh} · {request} / {prompt}")


def matching_tasks(record, tasks=None):
    """Return the strongest match within the requested roles, never across unrelated ones."""
    context = record.get("work", {})
    for match in ("direct", "related"):
        hits = [i for i in context.get(match, []) if tasks is None or i in tasks]
        if hits:
            return match, hits
    return "unmapped", []


def main(argv=None):
    ref = render.CROSSWALK
    cli = argparse.ArgumentParser(description=__doc__)
    options = cli.add_mutually_exclusive_group()
    options.add_argument("--verify", type=Path, metavar="CSV_FOLDER", help="Compare the O*NET 31.1 CSV files")
    options.add_argument("--gaps", action="store_true", help="Print open calls for occupations and industries")
    options.add_argument("--family", choices=ref.families, help="Two-digit occupational family")
    options.add_argument("--role", metavar="NAME_OR_CODE", help="Job title, Chinese name or SOC prefix")
    options.add_argument("--task", type=int, metavar="ID", help="Official O*NET Task ID")
    cli.add_argument("--industry", choices=ref.industries, help="O*NET OnLine industry code")
    cli.add_argument("--side", choices=work.SIDES, help="Industry context")
    cli.add_argument("--match", choices=("direct", "related", "unmapped"), help="Strength of the occupational match")
    cli.add_argument("--app", help="App or interface text. Single letters such as X and R match whole names")
    cli.add_argument("--category", choices=render.CATEGORIES)
    cli.add_argument("--topic", help="Topic slug from data/TOPICS.md")
    cli.add_argument("--status", choices=render.OUTCOMES)
    cli.add_argument("--video", action="store_true", help="Only cases with an indexed recording")
    cli.add_argument("--jsonl", action="store_true", help="Print matching case records once each")
    args = cli.parse_args(argv)
    if not any(v is not None and v is not False for v in vars(args).values()):
        cli.error("Use --gaps or a case filter. See --help")
    if (args.verify or args.gaps) and any((args.industry, args.side, args.match, args.app, args.category,
                                          args.topic, args.status, args.video, args.jsonl)):
        cli.error("Use --verify and --gaps separately from case filters")
    if args.verify:
        data = (work.BASE / "onet/occupations.tsv").read_bytes()
        if data != csv_index(args.verify).encode("utf-8"):
            cli.error("The index differs from the supplied CSVs")
        print(f"Verified {len(ref.roles):,} occupations and {len(ref.role_of):,} task links")
        return
    records = render.load()
    if args.gaps:
        gaps(ref.codes(records))
        return
    if args.topic and not any(args.topic in spec["topics"] for cat, spec in render.CATEGORIES.items()
                              if not args.category or cat == args.category):
        cli.error("No such topic in the selected categories. See data/TOPICS.md")
    tasks = None
    if args.task is not None:
        if args.task not in ref.role_of:
            cli.error("Unknown Task ID")
        tasks = {args.task}
        roles = [ref.role_of[args.task]]
    elif args.role or args.family:
        q = (args.role or args.family).casefold()
        roles = [code for code, title in ref.roles.items()
                 if code.startswith(q) or (args.role and
                    (q in title.casefold() or q in ref.roles_zh.get(code, "").casefold()))]
        if not roles:
            cli.error("No occupation matched")
        domain = set(roles)
        tasks = {task for task, soc in ref.role_of.items() if soc in domain}
    if tasks is not None and args.match == "unmapped":
        cli.error("Unmapped cases have no occupational match. Remove the occupation filter")
    if not args.jsonl:
        if args.family:
            print(f"SOC {args.family} · " + " · ".join(ref.families[args.family][:2]))
            if args.family not in ref.with_tasks:
                print("No Task Statements in this release")
        if args.role or args.task is not None:
            for soc in roles:
                print(f"{soc} · {ref.roles[soc]} {ref.roles_zh.get(soc, '')}")
                print(f"{work.ONLINE}/link/summary/{soc}")
        if args.task is not None:
            print(f"Task {args.task} · " + " · ".join(ref.labels.get(args.task, ["No editorial label yet"])))
        if args.industry:
            print(f"Industry {args.industry} · " + " · ".join(ref.industries[args.industry][:2]))
    videos = render.load_videos(records)
    app_hits = None
    if args.app:
        q = args.app.casefold()
        app_hits = {c for name, ids in render.grouped_apps(records).items()
                    if name.casefold() == q or (len(q) > 1 and q in name.casefold()) for c in ids}
        if len(q) > 1:
            app_hits.update(c for c, r in records.items() if q in r["apps"].casefold())
    count = 0
    for code, row in records.items():
        tag = row.get("work", {})
        match, ids = matching_tasks(row, tasks)
        if (tasks is not None and not ids) or (args.match and args.match != match):
            continue
        if app_hits is not None and code not in app_hits:
            continue
        if any(getattr(args, field) and getattr(args, field) != where.get(field)
               for field, where in (("category", row), ("topic", row), ("status", row),
                                    ("industry", tag), ("side", tag))):
            continue
        key, cue = render.clip_for(code, videos)
        if args.video and key not in videos:
            continue
        count += 1
        if args.jsonl:
            print(json.dumps(row, ensure_ascii=False))
            continue
        print(f"{code} · {row['apps']} · {row['en']['title']} · {row['zh']['title']}")
        industry = f" · {tag['industry']}/{tag['side']}" if "industry" in tag else ""
        print(f"  {row['status']} · {match}{industry}")
        for tid in ids:
            print(f"  {ref.role_of[tid]} · Task {tid} · " + " · ".join(ref.labels[tid]))
        url = row["source"]["url"]
        print(f"  {row['source']['credit']} · {url}")
        if key in videos:
            clip = render.video_url(key, records, videos)
            print(f"  ▶ {render.length(cue)} · {render.watch(clip, cue)}")
    if not args.jsonl:
        print(f"{count} matching cases")


if __name__ == "__main__":
    main()
