"""Tests that the practice page stays in step with the README and the quiz feed."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PAGE = (REPO_ROOT / "docs" / "practice" / "index.html").read_text(encoding="utf-8")
MANIFEST = json.loads((REPO_ROOT / "docs" / "data" / "manifest.json").read_text(encoding="utf-8"))


def readme_tracks() -> dict[str, list[str]]:
    """Role -> topic directories, from the "Pick your role" table."""
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    section = readme.split("Pick your role\n", 1)[1].split("\n## ", 1)[0]
    rows = re.findall(r"^\| \*\*(.+?)\*\* *\|(.*)\|$", section, re.M)
    return {role: re.findall(r"\(\./([a-z0-9-]+)/README\.md\)", cell) for role, cell in rows}


class PracticePageTests(unittest.TestCase):
    def test_role_tracks_match_the_readme(self):
        embedded = re.search(r'<script type="application/json" id="tracks">(.*?)</script>', PAGE, re.S)
        self.assertEqual(json.loads(embedded.group(1)), readme_tracks())

    def test_every_track_topic_is_in_the_feed(self):
        slugs = {topic["slug"] for topic in MANIFEST["topics"]}
        for role, topics in readme_tracks().items():
            self.assertTrue(topics, role)
            self.assertLessEqual(set(topics), slugs, role)

    def test_practice_page_is_linked(self):
        url = "https://mchittineni.github.io/ultimate-devops-guide/practice/"
        self.assertIn(url, (REPO_ROOT / "README.md").read_text(encoding="utf-8"))
        self.assertIn('href="practice/"', (REPO_ROOT / "docs" / "index.html").read_text(encoding="utf-8"))

    def test_every_answer_topic_has_five_quiz_questions(self):
        for topic in MANIFEST["topics"]:
            if topic["slug"] != "interview-experience":  # mostly question lists
                self.assertGreaterEqual(topic["counts"]["quiz"], 5, topic["slug"])


if __name__ == "__main__":
    unittest.main()
