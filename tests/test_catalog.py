"""Offline regression checks for the catalog, index and the one-file contributor path."""

from collections import Counter
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

from tools import catalog, render, submit


ROOT = render.ROOT


class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = render.load()
        cls.media = render.load_videos(cls.rows)
        cls.pages = render.pages(cls.rows, cls.media, render.load_reading())

    def test_all_pages_current(self):
        for name, actual in self.pages.items():
            with self.subTest(name=name):
                self.assertEqual((ROOT / name).read_text(encoding="utf-8"), actual)

    def test_each_case_appears_once_per_language(self):
        for name in ("README.md", "README.zh-CN.md"):
            text = self.pages[name]
            ids = re.findall(r"`(SD-\d+)`", text)
            self.assertEqual(Counter(ids), Counter(self.rows.keys()))
            self.assertEqual(text.count("<details>"), text.count("</details>"))

    def test_navigation_covers_each_category_and_topic(self):
        categories = [cat for group in render.NAVIGATION.values() for cat in group["categories"]]
        self.assertEqual(Counter(categories), Counter(render.CATEGORIES.keys()))
        pairs = {(r["category"], r["topic"]) for r in self.rows.values()}
        self.assertEqual(pairs, {(c, t) for c, spec in render.CATEGORIES.items() for t in spec["topics"]})
        for cn, suffix in enumerate((".md", ".zh-CN.md")):
            directory = self.pages["README" + suffix].split('<a name="topics"></a>')[1].split('<a name="work"></a>')[0]
            for cat in categories:
                count = sum(r["category"] == cat for r in self.rows.values())
                self.assertEqual(directory.count(f"[{render.TOPICS[cat][cn]}\u00a0{count}](#{cat})"), 1)

    def test_navigation_rejects_missing_repeated_and_unknown_categories(self):
        first = next(iter(render.NAVIGATION.values()))
        cat = next(iter(first["categories"]))
        for error in ("Missing", "Repeated", "Unknown"):
            nav = deepcopy(render.NAVIGATION)
            primary, other = list(nav.values())[:2]
            if error == "Missing":
                del primary["categories"][cat]
            elif error == "Repeated":
                other["categories"][cat] = first["categories"][cat]
            else:
                other["categories"]["typo"] = first["categories"][cat]
            with self.subTest(error=error), patch.object(catalog, "read_json", return_value=nav):
                with self.assertRaisesRegex(ValueError, error):
                    catalog.load_navigation(render.CATEGORIES)

    def test_task_video_views_keep_relevant_chapters_only(self):
        groups = render.video_groups(self.rows, self.media)
        for cat, parents in groups.items():
            expected = {}
            for parent, media in self.media.items():
                for child in media.get("chapters", {parent: 0}):
                    if self.rows[child]["category"] == cat:
                        expected[child] = parent
            self.assertEqual(set(parents), set(expected.values()))
            self.assertEqual(len(parents), len(set(parents)))
            if not parents:
                continue
            anchor = render.video_anchor(cat)
            for cn, suffix in enumerate((".md", ".zh-CN.md")):
                videos = self.pages["VIDEOS" + suffix]
                self.assertIn(f"(VIDEOS{suffix}#{anchor})", self.pages["README" + suffix])
                self.assertIn(f"[{render.TOPICS[cat][cn]}\u00a0{len(parents)}](#{anchor})", videos)
                section = videos.split(f'<a name="{anchor}"></a>')[1].split('<a name="')[0]
                notes = re.findall(r"#(sd-\d+)\)", section)
                self.assertEqual(Counter(i.upper() for i in notes), Counter(expected.keys()))
                for code, parent in expected.items():
                    url = render.video_url(parent, self.rows, self.media)
                    cue = self.media[parent].get("chapters", {}).get(code, 0)
                    self.assertIn(render.watch(url, cue), section)

    def test_reachable_pages_and_anchors(self):
        anchors = {}
        for path in ROOT.rglob("*.md"):
            if {".git", "node_modules"} & set(path.relative_to(ROOT).parts):
                continue
            text = path.read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^()\s]+)\)", text):
                url = urlsplit(link)
                if url.scheme:
                    self.assertEqual(url.scheme, "https", (path.name, link))
                    continue
                target = (path.parent / url.path).resolve() if url.path else path
                self.assertTrue(target.exists(), (path.name, link))
                if url.fragment:
                    if target not in anchors:
                        names = re.findall(r'<a name="([^"]+)"', target.read_text(encoding="utf-8"))
                        self.assertEqual(len(names), len(set(names)), target.name)
                        anchors[target] = set(names)
                    self.assertIn(url.fragment, anchors[target], (path.name, link))

    def test_indexes_link_to_every_case(self):
        chapters = {c: key for key, v in self.media.items() for c in v.get("chapters", {key: 0})}
        apps = render.grouped_apps(self.rows)
        for suffix in (".md", ".zh-CN.md"):
            directory, videos = (self.pages[name + suffix] for name in ("APPS", "VIDEOS"))
            for category in render.TOPICS:
                self.assertIn(f"(README{suffix}#{category})", directory)
            self.assertEqual(set(re.findall(r"`(SD-\d+)`", directory)), set(self.rows))
            self.assertEqual(Counter(re.findall(r"`(SD-\d+)`", directory)),
                             Counter(c for entries in apps.values() for c in entries))
            self.assertEqual(Counter(re.findall(r"`(SD-\d+)`", videos)), Counter(chapters.keys()))
            robots = videos.split('<a name="robotics"></a>')[1].split('<a name="moments"></a>')[0]
            for code, key in chapters.items():
                self.assertIn(render.note_link(code, suffix != ".md"), videos)
                if self.rows[code]["category"] == "robotics":
                    url = render.video_url(key, self.rows, self.media)
                    self.assertIn(render.watch(url, self.media[key].get("chapters", {}).get(code, 0)), robots)

    def test_unlisted_interface_still_appears_in_the_app_index(self):
        rows = self.rows.copy()
        item = dict(rows["SD-001"])
        item["apps"] += " + Unlisted test interface"
        rows["SD-001"] = item
        text = render.app_index(rows, self.media, False, [])
        self.assertEqual(text.count('<a name="other"></a>'), 1)
        self.assertIn("**Unlisted test interface**", text)
        self.assertIn("Other interfaces and tools", text)

    def test_reading_links_follow_the_source_across_tasks(self):
        for cn, suffix in enumerate((".md", ".zh-CN.md")):
            text = self.pages["READING" + suffix]
            for ids in (("SD-841", "SD-851"), ("SD-847", "SD-852"), ("SD-251", "SD-378", "SD-379")):
                url = self.rows[ids[0]]["source"]["url"]
                entry = next(line for line in text.splitlines() if f"]({url})" in line)
                for code in ids:
                    self.assertIn(f"data/{render.note_file(code, cn)}#{code.lower()}", entry)
                self.assertNotIn("#sd-844", entry)

    def test_notes_visible_at_stable_case_ids(self):
        for cn in [False, True]:
            notes = render.case_notes(self.rows, self.media, cn)
            found = []
            for name, text in notes.items():
                self.assertNotIn("<details", text)
                for code in re.findall(r"`(SD-\d+)`", text):
                    self.assertEqual(name, "data/" + render.note_file(code, cn))
                    self.assertIn(f'<a name="{code.lower()}"></a>', text)
                    self.assertIn(self.rows[code]["zh" if cn else "en"]["summary"], text)
                    found.append(code)
            self.assertEqual(Counter(found), Counter(self.rows.keys()))
        self.assertEqual(render.note_file("SD-250", False), render.note_file("SD-001", False))
        self.assertNotEqual(render.note_file("SD-250", False), render.note_file("SD-251", False))

    def test_secondary_recordings_keep_primary_credits(self):
        for suffix in (".md", ".zh-CN.md"):
            for code, row in self.rows.items():
                key, time = render.clip_for(code, self.media)
                if key not in self.media or "url" not in self.media[key]:
                    continue
                for name in ("README", "VIDEOS", "APPS"):
                    page = self.pages[name + suffix]
                    self.assertIn(row["source"]["url"], page)
                    self.assertIn(render.watch(render.video_url(key, self.rows, self.media), time), page)

    def test_unknown_topic_and_robot_environment(self):
        record = deepcopy(self.rows["SD-226"])
        for change in [{"topic": "unrelated"}, {"environment": "maybe"}, {"environment": None}]:
            with self.assertRaises(ValueError):
                render.validate_records([{**record, **change}])

    def test_unavailable_sources_stay_in_notes_without_a_play_button(self):
        records = deepcopy(self.rows)
        code = "SD-001"
        records[code]["source"]["unavailable"] = records[code]["source"]["date"]
        render.validate_records(records.values())
        with self.assertRaisesRegex(ValueError, "Unavailable source"):
            render.validate_videos(records, self.media)
        for cn in (True, False):
            text = render.original(records[code], records, {}, cn)
            self.assertNotIn("▶", text)
            self.assertNotIn("https://", text)
            self.assertIn(records[code]["source"]["unavailable"], text)

    def test_covers_only_use_the_recording_platform(self):
        videos = deepcopy(self.media)
        code = next(k for k in videos if self.rows[k]["source"]["platform"] == "Bilibili")
        videos[code]["poster"] = "https://unrelated.invalid/image.jpg"
        with self.assertRaises(ValueError):
            render.validate_videos(self.rows, videos)

    def test_youtube_covers_match_the_recording_at_both_resolutions(self):
        videos = deepcopy(self.media)
        code = next(k for k, v in videos.items() if "i.ytimg.com/" in v.get("poster", ""))
        base = videos[code]["poster"].rsplit("/", 1)[0]
        for name in ("mqdefault.jpg", "maxresdefault.jpg"):
            videos[code]["poster"] = f"{base}/{name}"
            render.validate_videos(self.rows, videos)
            videos[code]["poster"] = f"https://i.ytimg.com/vi/other-video/{name}"
            with self.assertRaises(ValueError):
                render.validate_videos(self.rows, videos)

    def test_native_source_keys(self):
        key = render.source_key
        self.assertEqual(key("https://youtu.be/YLgachxBf2Q?t=33"),
                         key("https://www.youtube.com/watch?v=YLgachxBf2Q"))
        self.assertEqual(key("https://x.com/user/status/7331?s=5"),
                         key("https://twitter.com/alias/status/7331"))
        self.assertNotEqual(key("https://www.bilibili.com/video/BV1111111111?p=2"),
                            key("https://www.bilibili.com/video/BV1111111111"))
        self.assertNotEqual(key("https://reddit.com/r/test/comments/a/comment/c1"),
                            key("https://reddit.com/r/test/comments/a/comment/c2"))
        self.assertEqual(key("https://redd.it/abc"), key("https://old.reddit.com/r/test/comments/abc/title/"))
        self.assertEqual(key("https://reddit.com/r/test/comments/a/title/?comment=c1"),
                         key("https://reddit.com/r/test/comments/a/comment/c1/"))

    def test_alternate_media_and_session_lookup(self):
        hits = submit.find_sources(self.rows, "https://youtu.be/Yq6-ars5k9U?t=443", self.media)
        self.assertTrue({"SD-303", "SD-304", "SD-595"} <= set(hits))
        parent = "SD-015"
        url = render.video_url(parent, self.rows, self.media)
        proposal = self.proposal()
        proposal["source"].update(platform="YouTube", url=url, credit=self.media[parent]["credit"])
        proposal["video"] = {"of": parent, "start": 1}
        for reason in ("SD-015", "Different from SD-0150", "No evidence"):
            proposal["distinct"] = reason
            with self.assertRaises(ValueError):
                submit.stage(self.rows, self.media, {"wrong": proposal})
        proposal["distinct"] = "A different chapter from SD-015"
        records, media, ids = submit.stage(self.rows, self.media, {"example": proposal})
        self.assertEqual(render.source_group(records[parent]), render.source_group(records[ids["example"]]))
        self.assertIn(ids["example"], media[parent]["chapters"])
        report = self.rows["SD-080"]["source"]["url"]
        self.assertIn("SD-111", submit.find_sources(self.rows, report, self.media, include_session=True))

    def test_reject_duplicate_keys_and_ids(self):
        with self.assertRaises(ValueError):
            catalog.parse('{"seconds": 1, "seconds": 2}')
        example = self.rows["SD-001"]
        with self.assertRaises(ValueError):
            render.validate_records([example, example])
        with self.assertRaises(ValueError):
            render.validate_records([{**example, "id": "SD-0001"}])

    def test_find_source_then_filter_chapters_by_goal(self):
        url = "https://youtu.be/YLgachxBf2Q?t=350"
        hits = submit.matching_cases(self.rows, self.media, url)
        self.assertTrue({"SD-248", "SD-611", "SD-612", "SD-613"} <= set(hits))
        travel = submit.matching_cases(self.rows, self.media, url, category="travel", video=True)
        self.assertTrue({"SD-248", "SD-611"} <= set(travel))
        self.assertFalse({"SD-612", "SD-613"}.intersection(travel))
        narrowed = submit.matching_cases(self.rows, self.media, url, category="travel", topic="itinerary",
                                          app="google maps", status="partial", video=True)
        self.assertIn("SD-611", narrowed)
        self.assertNotIn("SD-248", narrowed)

    def test_find_app_aliases_and_reject_wrong_topic(self):
        excel = submit.matching_cases(self.rows, self.media, app="Microsoft Excel")
        self.assertEqual(excel, submit.matching_cases(self.rows, self.media, app="Excel"))
        self.assertIn("SD-049", excel)
        self.assertNotIn("SD-049", submit.matching_cases(self.rows, self.media, app="X"))
        self.assertIn("SD-303", submit.matching_cases(self.rows, self.media, "差旅出行"))
        for options in ({}, {"category": "travel", "topic": "expenses"}, {"topic": "typo"}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                submit.matching_cases(self.rows, self.media, **options)

    def test_topic_listing_and_machine_readable_search(self):
        with redirect_stdout(StringIO()) as output:
            submit.main(["topics", "travel"])
        self.assertIn("itinerary", output.getvalue())
        self.assertNotIn("expenses", output.getvalue())
        with redirect_stdout(StringIO()) as output:
            submit.main(["find", "SD-611", "--category", "travel", "--video", "--jsonl"])
        self.assertEqual(json.loads(output.getvalue()), self.rows["SD-611"])

    def proposal(self):
        example = deepcopy(self.rows["SD-248"])
        example.pop("id")
        example["source"].pop("session", None)
        example["en"]["title"] = "Additional chapter for the offline test"
        example["zh"]["title"] = "仅用于离线测试的另一章节"
        example["distinct"] = "SD-248 is a different chapter"
        example["video"] = {"of": "SD-248", "start": 361}
        return example

    def test_reused_url_and_chapter(self):
        item = self.proposal()
        snapshot = deepcopy(self.media)
        records, videos, added = submit.stage(self.rows, self.media, {"another": item})
        code = added["another"]
        self.assertEqual(len(self.media), len(videos))
        self.assertEqual(videos["SD-248"]["chapters"][code], 361)
        self.assertEqual(self.media, snapshot)
        self.assertNotIn("distinct", records[code])
        self.assertEqual(render.source_group(self.rows["SD-248"]), render.source_group(records[code]))

    def test_repeated_or_invalid_submission(self):
        for field, value in (("distinct", ""), ("video", {"of": "SD-248", "start": 999999}),
                             ("video", None), ("id", "SD-001"), ("en", self.rows["SD-248"]["en"]),
                             ("zh", self.rows["SD-248"]["zh"])):
            item = self.proposal()
            item[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                submit.stage(self.rows, self.media, {"another": item})

    def test_new_and_accept_in_disposable_copy(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / "data", root / "data")
            for name, text in self.pages.items():
                (root / name).write_text(text, encoding="utf-8")
            with patch.object(submit, "ROOT", root), patch.object(submit, "INBOX", root / "submissions"), \
                    patch.object(render, "ROOT", root):
                submit.main(["new", "second-task"])
                with self.assertRaises(FileExistsError):
                    submit.main(["new", "second-task"])
                with self.assertRaises(ValueError):
                    submit.main(["new", "../bad-path"])
                path = submit.path_for("second-task")
                path.write_text(json.dumps(self.proposal()), encoding="utf-8")
                submit.main(["check"])
                self.assertTrue(path.is_file())
                self.assertEqual(render.load(), self.rows)
                (root / "README.md").write_text("manual edit", encoding="utf-8")
                with self.assertRaises(ValueError):
                    submit.main(["accept", "second-task"])
                self.assertTrue(path.is_file())
                self.assertEqual(render.load(), self.rows)
                (root / "README.md").write_text(self.pages["README.md"], encoding="utf-8")
                submit.main(["accept", "second-task"])
                self.assertFalse(path.exists())
                rows = render.load()
                self.assertEqual(len(rows), len(self.rows) + 1)
                pages = render.pages(rows, render.load_videos(rows), render.load_reading())
                for name, output in pages.items():
                    self.assertEqual((root / name).read_text(encoding="utf-8"), output)


if __name__ == "__main__":
    unittest.main()
