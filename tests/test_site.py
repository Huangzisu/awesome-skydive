"""Keep the deployed browser in sync with the source records and their attribution."""

import base64
from collections import Counter
import hashlib
import json
import re
import unittest
from urllib.parse import urlsplit

from tools import build_site, render


class BrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = build_site.build()
        match = re.search(r'<script type="application/json" id="dataset">([^<]+)</script>', cls.html)
        cls.data = json.loads(match[1])
        cls.rows = render.load()
        cls.media = render.load_videos(cls.rows)
        cls.cards = {case["id"]: case for case in cls.data["cases"]}

    def test_exact_catalog_and_credits(self):
        self.assertEqual(Counter(row["id"] for row in self.data["cases"]), Counter(self.rows.keys()))
        self.assertEqual(self.data["videos"].keys(), self.media.keys())
        covered = set()
        for parent, media in self.media.items():
            url = render.video_url(parent, self.rows, self.media)
            record = self.data["videos"][parent]
            self.assertEqual(record["url"], url)
            self.assertEqual(record["credit"], media.get("credit", self.rows[parent]["source"]["credit"]))
            self.assertEqual(record["seconds"], media["seconds"])
            for code, second in media.get("chapters", {parent: 0}).items():
                card = self.cards[code]
                self.assertEqual((card["parent"], card["start"], card["watch"]),
                                 (parent, second, render.watch(url, second)))
                covered.add(code)
        for code, card in self.cards.items():
            self.assertEqual(card["source"], self.rows[code]["source"])
            self.assertEqual("watch" in card, code in covered)
            self.assertEqual("parent" in card, code in covered)
            if card["source"].get("unavailable"):
                self.assertNotIn(code, covered)

    def test_directory_and_app_groups_match(self):
        apps = render.grouped_apps(self.rows)
        groups = self.data["appGroups"]
        self.assertEqual(Counter(tag for group in groups for tag in group["items"]), Counter(apps.keys()))
        actual = {name: set() for name in apps}
        for row in self.cards.values():
            self.assertTrue(row["tags"])
            for name in row["tags"]:
                actual[name].add(row["id"])
        self.assertEqual(actual, {name: set(codes) for name, codes in apps.items()})
        self.assertIn("Unlisted test app", render.app_sections({**apps, "Unlisted test app": []})["other"][2])

    def test_no_executable_catalog_and_only_trusted_posters(self):
        encoded = build_site.script_data({"name": "</script><script>alert(1)</script>测试"})
        self.assertNotIn("<", encoded)
        self.assertEqual(json.loads(encoded)["name"], "</script><script>alert(1)</script>测试")
        self.assertNotIn("<!--", self.html)
        self.assertNotIn("<script src=", self.html)
        self.assertEqual(self.html.count("</script>"), 2)
        executable, = re.findall(r"<script>(.*?)</script>", self.html, re.S)
        digest = base64.b64encode(hashlib.sha256(executable.encode("utf-8")).digest()).decode()
        self.assertIn(f"script-src 'sha256-{digest}'", self.html)
        allowed_hosts = re.search(r"img-src ([^;]+);", self.html)[1].split()
        for video in self.data["videos"].values():
            if "poster" in video:
                url = urlsplit(video["poster"])
                self.assertEqual(url.scheme, "https")
                self.assertIn("https://" + url.netloc, allowed_hosts)

    def test_selections_have_real_footage_and_valid_ids(self):
        self.assertTrue(self.data["spotlights"])
        for spot in self.data["spotlights"]:
            card = self.cards[spot["id"]]
            self.assertIn("poster", self.data["videos"][card["parent"]])
            self.assertTrue(all(spot["en"]) and all(spot["zh"]))
        for collection in self.data["collections"].values():
            self.assertEqual(len(set(collection)), len(collection))
            self.assertTrue(set(collection) <= self.cards.keys())
        self.assertTrue(set(self.data["picks"]) <= self.cards.keys())

    def test_guides_stay_within_their_own_chapter(self):
        chapters = {"A": {"parent": "V", "start": 10}, "B": {"parent": "V", "start": 30}}
        videos = {"V": {"seconds": 40}}

        def check(code, *seconds):
            guide = {"title": ["A guide", "导览"], "steps": [[t, "Step", "步骤"] for t in seconds]}
            build_site.check_guides({code: guide}, chapters, videos)

        check("A", 10, 29)
        check("B", 30, 34, 39)
        for args in [("A", 9, 12), ("A", 10, 30), ("B", 32, 40), ("B", 36, 35),
                     ("A", 19, 19), ("A", True, 13), ("A", 10), ("missing", 0, 1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                check(*args)

    def test_bilibili_gestures_use_the_original_x_clip(self):
        case = self.cards["SD-547"]
        video = self.data["videos"][case["parent"]]
        self.assertEqual(video["platform"], "X")
        self.assertIn("Bilibili", case["tags"])
        self.assertEqual(case["watch"], "https://x.com/AlchainHust/status/2132725733269348396")
        self.assertEqual((case["start"], video["seconds"]), (15, 40))
        self.assertEqual([step[0] for step in self.data["guides"][case["id"]]["steps"]], [15, 29, 32])


if __name__ == "__main__":
    unittest.main()
