"""Tests for the Related Concepts generator."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import inject_wikilinks as links
from lib_content import Question, all_questions, load_topics

HEADER = "---\ntitle: x\n---\n"
FOOTER = "---\n\n[Back](./README.md)\n"


def question(qid: int, topic: str, title: str, body: str = "") -> Question:
    path = REPO_ROOT / topic / f"q{qid}.md"
    return Question(path=path, slug=f"q{qid}", title=title, id=qid, category="", difficulty="", body=body)


class CrossLinkTests(unittest.TestCase):
    def test_related_concept_uses_one_markdown_link_and_keeps_question_id(self):
        block = links.render_block([question(9, "aws", "Compliance as Code")])
        self.assertEqual(
            next(line for line in block.splitlines() if line.startswith("- ")),
            "- (`#9`): [Compliance as Code](../aws/q9.md)",
        )

    QUESTIONS = (
        question(1, "brand-new-topic", "Spot instance pricing", "interruption discount"),
        question(2, "brand-new-topic", "Spot instance pricing basics"),
        question(3, "aws", "Spot instance interruption"),
        question(4, "aws", "Bucket lifecycle policy"),
        question(5, "interview-experience", "Spot instance pricing questions"),
    )

    def test_unregistered_topic_gets_relevant_links(self):
        self.assertEqual(links.build_cross_link_map(list(self.QUESTIONS))[1][0], 3)

    def test_same_topic_and_interview_reports_are_not_targets(self):
        cross_map = links.build_cross_link_map(list(self.QUESTIONS))
        self.assertNotIn(2, cross_map[1])
        self.assertTrue(all(5 not in targets for targets in cross_map.values()))

    def test_existing_links_do_not_influence_scores(self):
        block = links.render_block([question(9, "aws", "Unrelated words")])
        self.assertEqual(
            links.terms(question(1, "a", "T", "text")), links.terms(question(1, "a", "T", f"text {block}"))
        )

    def test_close_scores_keep_the_order_and_the_last_link(self):
        scores = {1: 0.4, 2: 0.401, 3: 0.2, 4: 0.201}
        self.assertEqual(links.select_links(scores, [1, 2, 3]), [1, 2, 3])
        self.assertEqual(links.select_links(scores, []), [2, 1, 4])

    def test_clear_improvement_wins_and_stays_put_on_the_next_run(self):
        scores = {1: 0.4, 2: 0.401, 3: 0.2, 4: 0.3}
        updated = links.select_links(scores, [1, 2, 3])
        self.assertEqual(updated, [1, 2, 4])
        self.assertEqual(links.select_links(scores, updated), updated)

    def test_only_eligible_ids_from_the_generated_block_get_preference(self):
        current = question(1, "a", "Same words")
        other = question(3, "b", "Same words")
        excluded = question(5, "interview-experience", "Same words")
        current.body = "See (`#2`)\n" + links.render_block([current, excluded, other])
        questions = [current, question(2, "b", "Same words"), other, excluded]
        self.assertEqual(links.build_cross_link_map(questions)[1], [3, 2])

    def test_missing_or_duplicate_ids_cannot_fill_a_slot(self):
        self.assertEqual(links.select_links({4: 0.2, 2: 0.2}, [99, 4, 4]), [4, 2])

    def test_duplicate_ids_fail(self):
        with self.assertRaises(SystemExit):
            links.validate_ids([question(1, "a", "x"), question(1, "b", "y")])


class ApplyBlockTests(unittest.TestCase):
    BLOCK = links.render_block([question(2, "topic-b", r"Regex \1 and \n")])

    def apply(self, body: str) -> str:
        return links.apply_block(HEADER + body, body, self.BLOCK)

    def test_inserted_above_footer_not_inside_code_fence(self):
        example = "```yaml\na: 1\n---\nb: 2\n```\n\n"
        self.assertEqual(self.apply(example + FOOTER), f"{HEADER}{example}{self.BLOCK}\n\n{FOOTER}")

    def test_existing_block_is_replaced_literally(self):
        old = links.render_block([question(3, "topic-c", "Old")])
        out = self.apply(f"text\n\n{old}\n\n{FOOTER}")
        self.assertEqual(out, f"{HEADER}text\n\n{self.BLOCK}\n\n{FOOTER}")

    def test_hand_written_section_is_not_overwritten(self):
        with self.assertRaises(ValueError):
            self.apply(f"## Related Concepts\n\n- mine\n\n{FOOTER}")


class CommittedBlocksTests(unittest.TestCase):
    def test_every_question_has_exactly_one_block(self):
        for q in all_questions(load_topics(REPO_ROOT)):
            self.assertEqual(q.body.count(links.BEGIN), 1, q.path)


if __name__ == "__main__":
    unittest.main()
