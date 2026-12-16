"""Shared catalog helpers for bilingual topics and plain-text submissions."""

import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "data"
ISSUE = "https://github.com/Wanli-Lee/awesome-skydive/issues/new?template=case.yml"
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


def load_navigation(topics, path=BASE / "navigation.json"):
    """Read the display order and featured case IDs for each task category."""
    sections = read_json(path)
    seen = set()
    for key, section in sections.items():
        require(SLUG.fullmatch(key) and set(section) == {"en", "zh", "categories"}, key)
        require(plain(section["en"]) and plain(section["zh"]), key)
        require(isinstance(section["categories"], dict) and section["categories"], key)
        for category, picks in section["categories"].items():
            require(category in topics, f"Unknown category in navigation: {category}")
            require(category not in seen, f"Repeated category in navigation: {category}")
            require(isinstance(picks, list) and picks and all(plain(code) for code in picks)
                    and len(set(picks)) == len(picks), f"Check featured cases for {category}")
            seen.add(category)
    require(set(topics) == seen, f"Missing from navigation: {sorted(set(topics) - seen)}")
    return sections
