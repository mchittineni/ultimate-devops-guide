"""Tests that the practice page stays in step with the README and the quiz feed."""

from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from generate_indexes import PRACTICE_URL, has_practice_items, render_topic_readme
from lib_content import Question, Topic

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

    def test_practice_page_reads_and_updates_query_parameters(self):
        self.assertIn("new URLSearchParams(location.search)", PAGE)
        self.assertIn("history.replaceState", PAGE)
        for param in ("track", "topic", "difficulty", "kind"):
            self.assertIn(f"'{param}'", PAGE)

    def test_topic_readme_links_to_practice_only_when_practice_items_exist(self):
        empty = Topic(directory="empty-topic", title="Empty Topic", order=1, questions=[])
        list_only = Topic(
            directory="list-only",
            title="List Only",
            order=2,
            questions=[
                Question(
                    path=REPO_ROOT / "list-only" / "q1.md",
                    slug="q1",
                    title="Q1",
                    id=1,
                    category="List Only",
                    difficulty="Beginner",
                    body="## Questions\n\n- A list item\n",
                )
            ],
        )
        with_card = Topic(
            directory="card-topic",
            title="Card Topic",
            order=3,
            questions=[
                Question(
                    path=REPO_ROOT / "card-topic" / "q1.md",
                    slug="q1",
                    title="Q1",
                    id=1,
                    category="Card Topic",
                    difficulty="Beginner",
                    body="**Short answer:** One sentence.\n",
                )
            ],
        )
        with_quiz = Topic(
            directory="quiz-topic",
            title="Quiz Topic",
            order=4,
            questions=[
                Question(
                    path=REPO_ROOT / "quiz-topic" / "q1.md",
                    slug="q1",
                    title="Q1",
                    id=1,
                    category="Quiz Topic",
                    difficulty="Beginner",
                    quiz={"options": ["a", "b"], "answer": "1", "explanation": "ok"},
                )
            ],
        )

        self.assertFalse(has_practice_items(empty))
        self.assertFalse(has_practice_items(list_only))
        self.assertTrue(has_practice_items(with_card))
        self.assertTrue(has_practice_items(with_quiz))

        self.assertNotIn("Practise this topic", render_topic_readme(empty))
        self.assertNotIn("Practise this topic", render_topic_readme(list_only))
        self.assertIn(f"[📝 Practise this topic]({PRACTICE_URL}?topic=card-topic)", render_topic_readme(with_card))
        self.assertIn(f"[📝 Practise this topic]({PRACTICE_URL}?topic=quiz-topic)", render_topic_readme(with_quiz))

    def test_committed_topic_readmes_link_to_their_practice_set(self):
        for topic in MANIFEST["topics"]:
            slug = topic["slug"]
            readme = (REPO_ROOT / slug / "README.md").read_text(encoding="utf-8")
            self.assertIn(f"{PRACTICE_URL}?topic={slug}", readme, slug)


if __name__ == "__main__":
    unittest.main()
