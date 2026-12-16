"""Tests for linking listed interview questions to answers and counting them."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from suggest_answer_links import rank_answers

from generate_indexes import render_headline, render_topic_readme, render_unanswered
from lib_content import ListedQuestion, Question, Topic, asked_in_counts, is_question_list, listed_questions

LIST_BODY = """
# What does Acme ask?

## Questions

### Round 1

- **[What is a Pod?](../kubernetes/pod.md)** The expected answer was short.
  - **A follow-up is not counted.**
- **What does `jq` do?**
- [Why use Pods?](../kubernetes/pod.md)
- A plain note, not a question.

## Interview tips

- **This is not a question.**
"""


def make_question(directory: str, slug: str, qid: int, body: str) -> Question:
    path = REPO_ROOT / directory / f"{slug}.md"
    return Question(path=path, slug=slug, title=slug, id=qid, category=directory, difficulty="Beginner", body=body)


def make_topics(*list_bodies: str) -> list[Topic]:
    answer = make_question("kubernetes", "pod", 1, "# pod\n\n**Short answer:** A group of containers.\n")
    pages = [make_question("interview-experience", f"acme-{n}", n + 2, body) for n, body in enumerate(list_bodies)]
    return [
        Topic(directory="kubernetes", title="Kubernetes", order=1, questions=[answer]),
        Topic(directory="interview-experience", title="Interview Experience", order=2, questions=pages),
    ]


class ListedQuestionTests(unittest.TestCase):
    def test_only_top_level_questions_are_listed(self):
        page = make_topics(LIST_BODY)[1].questions[0]
        self.assertEqual(
            listed_questions(page),
            [
                ListedQuestion("What is a Pod?", "../kubernetes/pod.md"),
                ListedQuestion("What does `jq` do?"),
                ListedQuestion("Why use Pods?", "../kubernetes/pod.md"),
            ],
        )

    def test_answer_pages_are_not_question_lists(self):
        topics = make_topics(LIST_BODY)
        self.assertFalse(is_question_list(topics[0].questions[0]))
        self.assertTrue(is_question_list(topics[1].questions[0]))


class AskedInTests(unittest.TestCase):
    def test_each_page_counts_once_per_answer(self):
        topics = make_topics(LIST_BODY, LIST_BODY)
        self.assertEqual(asked_in_counts(topics), {REPO_ROOT / "kubernetes" / "pod.md": 2})

    def test_count_is_shown_in_the_topic_index(self):
        topics = make_topics(LIST_BODY, LIST_BODY)
        self.assertIn("| 1 | [pod](./pod.md) | 🟢 Beginner | 2 |", render_topic_readme(topics[0], topics=topics))

    def test_headline_does_not_count_question_lists_as_answers(self):
        self.assertIn("**1 questions across 2 topics", render_headline(make_topics(LIST_BODY)))
        self.assertIn("plus 1 lists", render_headline(make_topics(LIST_BODY)))


class UnansweredTests(unittest.TestCase):
    def test_lists_unlinked_questions_from_reviewed_pages_only(self):
        not_reviewed = "# x\n\n## Questions\n\n- **Never linked?**\n"
        text = render_unanswered(make_topics(LIST_BODY, not_reviewed))
        self.assertIn("- What does `jq` do?", text)
        self.assertNotIn("What is a Pod?", text)
        self.assertNotIn("Never linked?", text)


class RankingTests(unittest.TestCase):
    def test_best_match_first_and_unrelated_answers_left_out(self):
        vectors = {1: {"pod": 0.9, "kubernetes": 0.4}, 2: {"kubernetes": 0.5}, 3: {"terraform": 1.0}}
        self.assertEqual([qid for _, qid in rank_answers("Restart a Kubernetes pod", vectors)], [1, 2])


if __name__ == "__main__":
    unittest.main()
