"""Review a new case without reserving an SD number or editing generated pages."""

import argparse
from collections import Counter
from copy import deepcopy
import json
import re
import sys
from pathlib import Path

if __package__:
    from . import catalog, render
else:
    import render
    import catalog

ROOT = Path(__file__).resolve().parents[1]
INBOX = ROOT / "submissions"


def draft():
    return {
        "category": "", "topic": "", "apps": "", "status": "unknown",
        "en": {"title": "", "summary": ""},
        "zh": {"title": "", "summary": ""},
        "source": {"platform": "", "credit": "", "date": "", "url": ""},
    }


def path_for(slug):
    catalog.require(catalog.SLUG.fullmatch(slug), "Use lowercase words joined by hyphens")
    path = INBOX / (slug + ".json")
    catalog.require(not INBOX.is_symlink() and not path.is_symlink(), "Use a regular submission file")
    return path


def find_sources(records, url, videos=None, include_session=False):
    """Identify the same original across canonical URLs, recordings and follow-ups."""
    key = render.source_key(url)
    hits = {i for i, item in records.items() if render.source_key(item["source"]["url"]) == key}
    for parent, media in (videos or {}).items():
        if render.source_key(render.video_url(parent, records, videos)) == key:
            hits.update(media.get("chapters", {parent: 0}))
    hits.update(code for code, (_, _, link) in render.FOLLOWUPS.items()
                if code in records and render.source_key(link) == key)
    if include_session:
        sessions = {render.source_group(records[i]) for i in hits}
        hits.update(i for i, item in records.items() if render.source_group(item) in sessions)
    return [code for code in records if code in hits]


def list_topics(records, category=None):
    """Show valid values for a proposal without making contributors inspect JSON."""
    sizes = Counter((r["category"], r["topic"]) for r in records.values())
    for key, (en, zh) in render.TOPICS.items():
        if category and key != category:
            continue
        print(f"{key} · {en} · {zh}")
        for slug, labels in render.CATEGORIES[key]["topics"].items():
            print(f"  {slug} · {labels[0]} · {labels[1]} · {sizes[key, slug]}")


def matching_cases(records, videos, query="", *, category=None, topic=None, app=None,
                   status=None, video=False):
    """Combine source or text search with exact category, topic, app and outcome filters."""
    catalog.require(query.strip() or category or topic or app or status or video,
                    "Provide a search term, source URL or filter. Use topics to list categories.")
    if category:
        catalog.require(category in render.CATEGORIES, f"Unknown category: {category}")
    if topic:
        options = [category] if category else render.CATEGORIES
        catalog.require(any(topic in render.CATEGORIES[key]["topics"] for key in options),
                        f"Unknown topic: {topic}. Run tools/submit.py topics to see valid pairs.")
    candidates = records
    if query.startswith(("https://", "http://")):
        candidates = find_sources(records, query, videos, include_session=True)
        query = ""
    if app:
        aliases = {alias.casefold(): name for alias, name in render.APP_ALIASES.items()}
        target = aliases.get(app.casefold(), app).casefold()
        using = {code for name, codes in render.grouped_apps(records).items()
                 if name.casefold() == target for code in codes}
    if video:
        filmed = {child for key, media in videos.items() for child in media.get("chapters", {key: 0})}
    matches = []
    for code in candidates:
        row = records[code]
        cat, sub = row["category"], row["topic"]
        if (category and cat != category) or (topic and sub != topic):
            continue
        if (status and row["status"] != status) or (app and code not in using) or (video and code not in filmed):
            continue
        if query:
            fields = (code, cat, sub, row["apps"], row["status"], *row["source"].values(),
                      *row["en"].values(), *row["zh"].values(), *render.TOPICS[cat],
                      *render.CATEGORIES[cat]["topics"][sub])
            if not any(query.casefold() in text.casefold() for text in fields):
                continue
        matches.append(code)
    return matches


def attach(videos, records, code, video):
    if video is None:
        return
    catalog.require(isinstance(video, dict), "video must be an object")
    start = video.pop("start", 0)
    catalog.require(type(start) is int and start >= 0, "Start must be a nonnegative whole second")
    record = records[code]
    source = record["source"]
    if "of" in video:
        parent = video.pop("of")
        catalog.require(not video and parent in videos, "Use only of and start for an existing recording")
        anchor = records[parent]["source"]
        catalog.require(source["url"] == render.video_url(parent, records, videos),
                     "Use the original recording URL for a chapter")
        if "session" in anchor or anchor["url"] != source["url"]:
            source.setdefault("session", render.source_group(records[parent]))
        media = videos[parent]
        catalog.require("embedded" not in media, "Use a maintainer review for shared embedded clips")
        chapters = media.setdefault("chapters", {parent: 0})
        chapters[code] = start
        media["chapters"] = dict(sorted(chapters.items(), key=lambda p: p[1]))
    else:
        catalog.require("seconds" in video and set(video) <= {"seconds", "timing", "attachment", "embedded"},
                     "New videos need seconds. Use of for existing recordings")
        if source["platform"] in {"YouTube", "Bilibili"} or start:
            video["chapters"] = {code: start}
        videos[code] = video


def stage(records, videos, proposals):
    """Validate a batch without modifying the records supplied by the caller."""
    records = dict(records)
    videos = deepcopy(videos)
    serial = max((int(code[3:]) for code in records), default=0)
    added = {}
    for slug, raw in proposals.items():
        item = deepcopy(raw)
        catalog.require(isinstance(item, dict) and "id" not in item, f"{slug} must omit id")
        media = item.pop("video", None)
        reason = item.pop("distinct", "")
        matches = find_sources(records, item["source"]["url"], videos)
        if matches:
            hint = ", ".join(matches)
            cited = set(re.findall(r"(?<![A-Za-z0-9])SD-\d+(?![A-Za-z0-9])", reason)) if catalog.plain(reason) else set()
            catalog.require(cited.intersection(matches) and re.search(r"[^\W_]", re.sub(r"SD-\d+", "", reason)),
                         f"{slug} shares a source with {hint}. Explain the different task in distinct "
                         "and cite the closest existing ID")
        serial += 1
        code = f"SD-{serial:03d}"
        records[code] = {"id": code, **item}
        attach(videos, records, code, media)
        added[slug] = code
    render.validate_records(records.values())
    render.validate_videos(records, videos)
    return records, videos, added


def commit_files(paths, old, records, videos, added, output):
    """Write only validated changes. Keep proposals until all outputs are saved."""
    for name, contents in old.items():
        path = ROOT / name
        catalog.require(path.is_file() and path.read_text(encoding="utf-8") == contents,
                     f"Regenerate {name} before accepting a submission")
    cases = ROOT / "data/cases.jsonl"
    body = cases.read_text(encoding="utf-8")
    catalog.require(body.endswith("\n"), "Missing newline in cases.jsonl")
    for code in added.values():
        body += json.dumps(records[code], ensure_ascii=False) + "\n"
    writes = {
        cases: body,
        ROOT / "data/videos.json": json.dumps(videos, ensure_ascii=False, indent=2) + "\n",
        **{ROOT / name: text for name, text in output.items() if old[name] != text},
    }
    for path in writes:
        catalog.require(not path.is_symlink(), f"Refusing to replace symlink {path}")
        if path != cases and path != ROOT / "data/videos.json" and str(path.relative_to(ROOT)) not in old:
            catalog.require(not path.exists(), f"Unexpected file at {path}")
    for path, text in writes.items():
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            path.write_text(text, encoding="utf-8")
    for path in paths:
        path.unlink()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("new", help="Create a single ID-free submission").add_argument("slug")
    topics = sub.add_parser("topics", help="List valid categories and topics with case counts")
    topics.add_argument("category", nargs="?", choices=render.TOPICS)
    find = sub.add_parser("find", help="Find cases by URL, text, task, app or outcome")
    find.add_argument("query", nargs="?", default="", help="Source URL, case ID or text in English or Chinese")
    find.add_argument("--category", choices=render.TOPICS, metavar="CATEGORY")
    find.add_argument("--topic", help="A topic from the topics command")
    find.add_argument("--app", help="Exact app name or known alias, ignoring case")
    find.add_argument("--status", choices=render.OUTCOMES)
    find.add_argument("--video", action="store_true", help="Only cases with a recording or chapter")
    find.add_argument("--jsonl", action="store_true", help="Print matching case records as JSON Lines")
    sub.add_parser("check", help="Validate all pending submissions without writing")
    sub.add_parser("accept", help="Apply reviewed submissions locally").add_argument("slugs", nargs="+")
    args = parser.parse_args(argv)
    if args.command == "new":
        path = path_for(args.slug)
        INBOX.mkdir(exist_ok=True)
        with path.open("x", encoding="utf-8") as stream:
            stream.write(json.dumps(draft(), ensure_ascii=False, indent=2) + "\n")
        print(path.relative_to(ROOT))
        return
    records = render.load()
    if args.command == "topics":
        list_topics(records, args.category)
        return
    videos = render.load_videos(records)
    if args.command == "find":
        ids = matching_cases(records, videos, args.query.strip(), category=args.category, topic=args.topic,
                             app=args.app, status=args.status, video=args.video)
        for code in ids:
            item = records[code]
            if args.jsonl:
                print(json.dumps(item, ensure_ascii=False))
                continue
            print(code, f"{item['category']}/{item['topic']}", "·", item["status"], "·",
                  item["en"]["title"], "·", item["zh"]["title"], "·", item["source"]["url"])
            parent, start = render.clip_for(code, videos)
            if parent in videos:
                url = render.video_url(parent, records, videos)
                print(f"  ▶ {parent} · {render.length(start)} · {render.watch(url, start)}")
        if not args.jsonl:
            print(f"{len(ids)} matching cases")
        return
    if args.command == "accept":
        catalog.require(len(set(args.slugs)) == len(args.slugs), "Repeated submission slug")
        paths = [path_for(s) for s in args.slugs]
    else:
        paths = sorted(INBOX.glob("*.json"))
    proposals = {}
    for path in paths:
        catalog.require(path == path_for(path.stem), f"Bad submission path {path}")
        proposals[path.stem] = catalog.read_json(path)
    if not proposals:
        print("No pending submissions")
        return
    staged, media, added = stage(records, videos, proposals)
    reading = render.load_reading()
    output = render.pages(staged, media, reading)
    if args.command == "accept":
        commit_files(paths, render.pages(records, videos, reading), staged, media, added, output)
    for slug, code in added.items():
        print(f"{slug} → {code} · {staged[code]['en']['title']}")
    print("Review git diff before committing" if args.command == "accept" else "Preview only. IDs are provisional")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as exc:
        sys.exit(f"Submission error: {exc}")
