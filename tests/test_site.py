# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# anulum.github.io — The published files, read as a crawler and a browser read them

import json
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.robotparser import RobotFileParser

ROOT = Path(__file__).resolve().parents[1]
HOST = "https://anulum.github.io"
HOME = "https://anulum.li/"


def groups(text: str) -> list[tuple[list[str], list[str]]]:
    """Return every group of a robots.txt as its agents and its rules."""
    found: list[tuple[list[str], list[str]]] = []
    for line in text.splitlines():
        key, _, value = line.partition("#")[0].partition(":")
        key, value = key.strip().lower(), value.strip()
        if key == "user-agent":
            if not found or found[-1][1]:
                found.append(([], []))
            found[-1][0].append(value)
        elif key:
            found[-1][1].append(f"{key}: {value}".strip())
    return found


class Page(HTMLParser):
    """The tags of the page with their attributes."""

    def __init__(self, text: str) -> None:
        super().__init__()
        self.tags: list[tuple[str, dict[str, str | None]]] = []
        self.feed(text)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append((tag, dict(attrs)))

    def every(self, tag: str) -> list[dict[str, str | None]]:
        return [attributes for name, attributes in self.tags if name == tag]


class CrawlerRules(unittest.TestCase):
    def setUp(self) -> None:
        self.text = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.robots = RobotFileParser()
        self.robots.parse(self.text.splitlines())

    def test_every_listed_crawler_is_refused_on_the_whole_host(self) -> None:
        (listed, rules), _ = groups(self.text)
        self.assertEqual(rules, ["disallow: /"])
        self.assertGreater(len(listed), 20)
        for agent in listed:
            for path in ("/", "/sc-neurocore/", "/.well-known/tdmrep.json"):
                with self.subTest(agent=agent, path=path):
                    self.assertFalse(self.robots.can_fetch(agent, HOST + path))

    def test_every_other_visitor_is_admitted(self) -> None:
        _, (others, rules) = groups(self.text)
        self.assertEqual((others, rules), (["*"], ["allow: /"]))
        for agent in ("Googlebot", "bingbot", "Mozilla/5.0"):
            self.assertTrue(self.robots.can_fetch(agent, HOST + "/sc-neurocore/"), agent)


class Reservation(unittest.TestCase):
    def test_the_protocol_file_reserves_the_whole_host(self) -> None:
        entries = json.loads((ROOT / ".well-known" / "tdmrep.json").read_text(encoding="utf-8"))
        self.assertEqual(entries, [{"location": "/", "tdm-reservation": 1}])

    def test_pages_publishes_the_directory_that_begins_with_a_dot(self) -> None:
        self.assertTrue((ROOT / ".nojekyll").is_file())


class RootPage(unittest.TestCase):
    def setUp(self) -> None:
        self.page = Page((ROOT / "index.html").read_text(encoding="utf-8"))

    def test_the_page_carries_the_reservation(self) -> None:
        self.assertIn({"name": "tdm-reservation", "content": "1"}, self.page.every("meta"))

    def test_search_engines_are_asked_to_leave_the_redirect_out(self) -> None:
        self.assertIn({"name": "robots", "content": "noindex"}, self.page.every("meta"))

    def test_every_address_leads_to_the_company_site_or_stays_on_the_host(self) -> None:
        refresh = [m["content"] for m in self.page.every("meta") if m.get("http-equiv") == "refresh"]
        self.assertEqual(refresh, [f"0; url={HOME}"])
        self.assertEqual(self.page.every("link"), [{"rel": "canonical", "href": HOME}])
        for anchor in self.page.every("a"):
            target = anchor["href"] or ""
            self.assertTrue(target == HOME or (target.startswith("/") and not target.startswith("//")), target)

    def test_the_page_loads_nothing(self) -> None:
        loading = {"script", "img", "iframe", "object", "embed", "style", "form"}
        self.assertEqual([tag for tag, _ in self.page.tags if tag in loading], [])


if __name__ == "__main__":
    unittest.main()
