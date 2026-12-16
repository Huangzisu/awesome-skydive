"""Build the public browser as a standalone file using the catalog's validated data."""

import base64
from collections import defaultdict
import hashlib
import json
from pathlib import Path

if __package__:
    from . import catalog, render
else:
    import catalog
    import render

SOURCE = render.ROOT / "site"
OUTPUT = render.ROOT / "_site" / "index.html"


def check_guides(guides, chapters, recordings):
    """Each guide describes a single task in its own original recording."""
    for code, guide in guides.items():
        require = catalog.require
        require(code in chapters, f"No recording for guide {code}")
        chapter = chapters[code]
        parent = chapter["parent"]
        end = min((c["start"] for c in chapters.values()
                   if c["parent"] == parent and c["start"] > chapter["start"]),
                  default=recordings[parent]["seconds"])
        require(set(guide) == {"title", "steps"} and len(guide["title"]) == 2
                and all(catalog.plain(s) for s in guide["title"]), f"Check guide title for {code}")
        require(2 <= len(guide["steps"]) <= 3, f"Use two or three moments for {code}")
        previous = chapter["start"] - 1
        for second, en, zh in guide["steps"]:
            require(type(second) is int and previous < second < end, f"Check guide time for {code}")
            require(catalog.plain(en) and catalog.plain(zh), f"Check guide labels for {code}")
            previous = second


def data():
    records = render.load()
    videos = render.load_videos(records)
    chapters = {}
    recordings = {}
    for parent, media in videos.items():
        url = render.video_url(parent, records, videos)
        platform = render.video_platform(url)
        recording = {key: media[key] for key in ("seconds", "poster", "attachment", "timing") if key in media}
        recording.update(url=url, platform=platform, credit=media.get("credit", records[parent]["source"]["credit"]))
        recordings[parent] = recording
        for code, second in media.get("chapters", {parent: 0}).items():
            chapters[code] = {"parent": parent, "start": second, "watch": render.watch(url, second)}

    tags = defaultdict(list)
    apps = render.grouped_apps(records)
    for name, codes in apps.items():
        for code in codes:
            tags[code].append(name)
    tracks = catalog.tracks(records)
    cards = []
    for code, record in records.items():
        item = dict(record, tags=tags[code], **tracks[code], **chapters.get(code, {}))
        if item["track"] == "demo":
            item["kind"] = "recorded" if code in chapters else "reported"
        if item.get("field", {}).get("basis") == "recording":
            catalog.require(code in chapters, f"Field review needs footage for {code}")
        if code in render.FOLLOWUPS:
            item["reference"] = render.FOLLOWUPS[code]
            title = render.search_title(item["reference"][2])
            if title:
                item["searchTitle"] = title
        if code == "SD-113":
            # Related footage of another event, not the source of this press report.
            item["replay"] = render.launch_replay(records, videos)
        cards.append(item)
    sections = [{**group, "id": key, "categories": list(group["categories"])}
                for key, group in render.NAVIGATION.items()]
    categories = {key: {field: spec[field] for field in ("en", "zh", "topics")}
                  for key, spec in render.CATEGORIES.items()}
    guides = render.GUIDES
    check_guides(guides, chapters, recordings)
    spotlights = catalog.read_json(SOURCE / "spotlights.json")
    seen = set()
    for spot in spotlights:
        code = spot["id"]
        catalog.require(code in chapters, f"Missing spotlight recording for {code}")
        parent = chapters[code]["parent"]
        catalog.require(recordings[parent].get("poster") and parent not in seen,
                        f"Spotlight {code} needs a cover and a distinct recording")
        seen.add(parent)
        for lang in ("en", "zh"):
            catalog.require(len(spot[lang]) == 2 and all(catalog.plain(s) for s in spot[lang]), code)
    catalog.require(spotlights, "Choose a spotlight")
    # Picks are case IDs. A single video may be represented by different tasks after filtering.
    picks = [*render.PICKS, *render.REALTIME, *render.REVIEW, *render.ROBOT_PICKS]
    picks.extend(code for group in render.LEADS.values() for code in group)
    # A collection may point to a moment later than the start of the task.
    cues = {}
    for collection, entries in (("live", render.LIVE_CUES), ("work", render.WORK_PICKS), ("review", render.REVIEW)):
        cues[collection] = {}
        for code, entry in entries.items():
            second = entry if collection == "live" else entry[0]
            if second is None:
                continue
            recording = recordings[chapters[code]["parent"]]
            catalog.require(0 <= second < recording["seconds"], f"Check {collection} cue for {code}")
            cues[collection][code] = {"start": second, "watch": render.watch(recording["url"], second)}
    return {
        "cases": cards, "videos": recordings, "groups": sections, "categories": categories,
        "status": render.OUTCOMES, "environments": render.ENVIRONMENTS, "aliases": render.APP_ALIASES,
        "appGroups": [{"id": key, "en": en, "zh": zh, "items": labels}
                      for key, (en, zh, labels) in render.app_sections(apps).items()],
        "picks": list(dict.fromkeys(picks)), "spotlights": spotlights, "guides": guides,
        "collections": {"live": list(render.REALTIME), "review": list(render.REVIEW), "work": list(render.WORK_PICKS)},
        "evidence": catalog.EVIDENCE, "cues": cues, "issue": catalog.ISSUE, "site": render.SITE,
    }


def script_data(value):
    """Prevent source text from closing the JSON script tag."""
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c").replace(">", r"\u003e")


def build():
    def read(name):
        return (SOURCE / name).read_text(encoding="utf-8")

    js = "\n".join(read(name) for name in ("filters.js", "proposal.js", "submit.js", "app.js"))
    digest = base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()
    template = read("index.html")
    for name, value in (("HASH", digest), ("STYLES", read("style.css") + "\n" + read("submit.css")),
                        ("PROPOSAL", read("submit.html")), ("JAVASCRIPT", js),
                        ("CATALOG", script_data(data()))):
        token = f"<!--{name}-->"
        catalog.require(template.count(token) == 1, f"Missing or repeated {token}")
        template = template.replace(token, value)
    return template


if __name__ == "__main__":
    content = build()
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_bytes(content.encode("utf-8"))
    print(f"{OUTPUT.relative_to(render.ROOT)} · {len(content.encode('utf-8')):,} bytes")
