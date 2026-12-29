"""Tests that the question writer and the frontmatter parser agree on quoting."""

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
