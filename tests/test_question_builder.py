"""Check generated question pages and frontmatter quoting."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import question_builder
from lib_content import parse_frontmatter


class WriteQuestionTests(unittest.TestCase):
    def test_question_follows_the_contributing_template(self):
        example = "```sh\ndocker ps\n```"
        with tempfile.TemporaryDirectory() as root, mock.patch.object(question_builder, "REPO_ROOT", Path(root)):
            path = question_builder.write_question(
                id=1,
                title="How do you list running containers?",
                topic_dir="container-tools",
                category="Container Tools",
                difficulty="Beginner",
                tags=["container-tools"],
                short_answer="Use docker ps.",
                detail="By default it lists running containers.",
                example=example,
                listen_for=["Mention the -a flag for stopped containers."],
                related=[],
                quiz={
                    "options": ["docker ps", "docker images", "docker info", "docker stats"],
                    "answer": 1,
                    "explanation": "Use docker ps.",
                },
            )
            _, body = parse_frontmatter(path.read_text(encoding="utf-8"))

        self.assertEqual(
            [line for line in body.splitlines() if line.startswith("## ")],
            ["## Detail", "## Example", "## Interview tips", "## Related Concepts"],
        )
        self.assertIn(f"## Example\n\n{example}\n\n## Interview tips", body)
        self.assertTrue(
            body.rstrip().endswith(
                "<!-- END GENERATED RELATED TOPICS -->\n\n---\n\n"
                "[⬅ Back to Container Tools](./README.md) · [All topics](../README.md)"
            )
        )

    def test_quotes_and_backslashes_survive_a_round_trip(self):
        title = 'What does "exec" do?'
        quiz = {
            "stem": r'Which line prints "C:\dir"?',
            "options": ['"In your job" - it shows ambition', r'echo "a\"b"', "ends with a backslash\\"],
            "answer": 2,
            "explanation": r"`\"` is an escaped quote.",
        }
        with tempfile.TemporaryDirectory() as root, mock.patch.object(question_builder, "REPO_ROOT", Path(root)):
            path = question_builder.write_question(
                id=1,
                title=title,
                topic_dir="docker",
                category='"Docker"',
                difficulty="Beginner",
                tags=["docker"],
                short_answer="It replaces the shell.",
                detail="Text.",
                example="exec sh",
                listen_for=["A tip"],
                related=[],
                quiz=quiz,
            )
            meta, _ = parse_frontmatter(path.read_text(encoding="utf-8"))

        self.assertEqual(meta["title"], title)
        self.assertEqual(meta["category"], '"Docker"')
        self.assertEqual(meta["difficulty"], "Beginner")
        self.assertEqual(meta["quiz"], {**quiz, "answer": "2"})


if __name__ == "__main__":
    unittest.main()
