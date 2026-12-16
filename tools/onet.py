"""Look up occupational examples offline or check the compact index against two 31.1 CSVs."""

import argparse
from collections import defaultdict
import csv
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


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    options = cli.add_mutually_exclusive_group(required=True)
    options.add_argument("--verify", type=Path, metavar="CSV_FOLDER", help="Compare two local O*NET 31.1 CSV files")
    options.add_argument("--role", metavar="NAME_OR_CODE", help="English job title, translated name or SOC prefix")
    options.add_argument("--task", type=int, metavar="ID", help="Official Task ID")
    options.add_argument("--industry", choices=render.CROSSWALK.industries, help="O*NET OnLine industry code")
    cli.add_argument("--app", help="Filter matched cases by app or interface text")
    args = cli.parse_args()
    ref = render.CROSSWALK
    if args.verify:
        data = (work.BASE / "onet/occupations.tsv").read_bytes()
        if data != csv_index(args.verify).encode("utf-8"):
            cli.error("The index differs from the supplied CSVs")
        print(f"Verified {len(ref.roles):,} occupations and {len(ref.role_of):,} task links")
        return
    records = render.load()
    index = ref.codes(records)

    def show(codes, kind):
        for code in codes:
            item = records[code]
            if args.app and args.app.casefold() not in item["apps"].casefold():
                continue
            print(f"  {kind} · {code} · {item['apps']} · {item['en']['title']} · {item['zh']['title']}")
            print("  " + item["source"]["url"])

    if args.industry:
        print(" · ".join(ref.industries[args.industry][:2]))
        for side, codes in index.sectors[args.industry].items():
            show(codes, side)
        return
    if args.task is not None:
        if args.task not in ref.role_of:
            cli.error("Unknown Task ID")
        roles = [ref.role_of[args.task]]
    else:
        q = args.role.casefold()
        roles = [code for code, title in ref.roles.items()
                 if code.startswith(q) or q in title.casefold() or q in ref.roles_zh.get(code, "")]
    if not roles:
        cli.error("No occupation matched")
    for code in roles:
        print(f"{code} · {ref.roles[code]} {ref.roles_zh.get(code, '')}")
        print(f"{work.ONLINE}/link/summary/{code}")
        ids = [args.task] if args.task is not None else sorted(i for i in ref.labels if ref.role_of[i] == code)
        if not ids:
            print("  No editorial task labels yet")
        for task in ids:
            print(f"  Task {task} · " + " · ".join(ref.labels.get(task, ["No editorial label yet"])))
            for kind, codes in index.by_task.get(task, {}).items():
                show(codes, kind)


if __name__ == "__main__":
    main()
