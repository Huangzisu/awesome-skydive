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

from tools import onet, render, submit, work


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

    def test_reachable_pages_and_anchors(self):
        anchors = {}
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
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

    def test_crosswalk_scope(self):
        ref = render.CROSSWALK
        self.assertEqual(len(ref.families), 23)
        self.assertEqual(len(ref.with_tasks), 22)
        self.assertEqual(len(ref.industries), 20)
        self.assertNotIn("55", ref.with_tasks)
        for suffix in [".md", ".zh-CN.md"]:
            for name, stem, names in [("OCCUPATIONS", "soc", ref.families),
                                      ("INDUSTRIES", "industry", ref.industries)]:
                doc = self.pages[name + suffix]
                self.assertEqual(set(re.findall(f'<a name="{stem}-([0-9]+)"', doc)), set(names))
                self.assertIn("CC BY 4.0", doc)
                self.assertIn("template=case.yml&work=", doc)

    def test_no_double_counting(self):
        sample = {"a": {"work": {"direct": [5503, 5509, 21828], "related": [9069]}},
                  "b": {"work": {"related": [9069]}},
                  "c": {"work": {"industry": "62", "side": "customer"}}}
        stats = render.CROSSWALK.codes(sample)
        self.assertEqual(stats.direct, {"a"})
        self.assertEqual(stats.related_only, {"b"})
        self.assertEqual(stats.direct_families, 2)
        self.assertEqual(stats.direct_roles, 2)
        self.assertEqual(stats.family["19"], {"direct": {"a"}, "related": {"b"}})
        self.assertEqual(stats.sectors["62"]["customer"], ["c"])
        self.assertEqual(stats.work_sectors, 0)
        self.assertFalse(stats.family["31"]["direct"])

    def test_mapping_errors(self):
        for tag in [{}, {"direct": [999999]}, {"direct": [True]}, {"direct": [5503, 5503]},
                    {"direct": [5503], "related": [5503]}, {"occupation": "19"},
                    {"industry": "11"}, {"side": "work"}, {"industry": "00", "side": "work"},
                    {"industry": "62", "side": "unknown"}]:
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                render.CROSSWALK.validate(tag, "test")

    def test_unknown_topic_and_robot_environment(self):
        record = deepcopy(self.rows["SD-226"])
        for change in [{"topic": "unrelated"}, {"environment": "maybe"}, {"environment": None}]:
            with self.assertRaises(ValueError):
                render.validate_records([{**record, **change}])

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

    def test_occupational_filters_and_deduplication(self):
        def results(*args):
            stream = StringIO()
            with redirect_stdout(stream):
                onet.main([*args, "--jsonl"])
            codes = [json.loads(line)["id"] for line in stream.getvalue().splitlines()]
            self.assertEqual(len(codes), len(set(codes)))
            return set(codes)

        stats = render.CROSSWALK.codes(self.rows)
        self.assertEqual(results("--match", "direct"), stats.direct)
        self.assertEqual(results("--match", "related"), stats.related_only)
        self.assertEqual(results("--match", "unmapped"), self.rows.keys() - stats.direct - stats.related_only)
        self.assertEqual(results("--family", "19", "--match", "direct"), stats.family["19"]["direct"])
        self.assertEqual(results("--industry", "62", "--side", "work"), set(stats.sectors["62"]["work"]))
        self.assertIn("SD-410", results("--task", "5503", "--video", "--app", "R"))
        self.assertEqual(results("--app", "X"), set(render.grouped_apps(self.rows)["X"]))
        self.assertNotIn("SD-378", results("--industry", "62", "--match", "direct"))
        self.assertEqual(results("--family", "55"), set())

    def test_related_task_in_a_different_family(self):
        row = {"work": {"direct": [9352], "related": [16520]}}
        self.assertEqual(onet.matching_tasks(row), ("direct", [9352]))
        self.assertEqual(onet.matching_tasks(row, {16520}), ("related", [16520]))
        self.assertEqual(onet.matching_tasks(row, {5503}), ("unmapped", []))

    def test_reject_duplicate_keys_and_ids(self):
        with self.assertRaises(ValueError):
            work.parse('{"seconds": 1, "seconds": 2}')
        example = self.rows["SD-001"]
        with self.assertRaises(ValueError):
            render.validate_records([example, example])
        with self.assertRaises(ValueError):
            render.validate_records([{**example, "id": "SD-0001"}])

    def proposal(self):
        example = deepcopy(self.rows["SD-248"])
        example.pop("id")
        example.pop("work", None)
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
