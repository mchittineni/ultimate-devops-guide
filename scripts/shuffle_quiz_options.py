#!/usr/bin/env python3
"""Put quiz options in a fixed, unpredictable order and update ``answer`` to match.

Authors tend to write the correct option second, which makes the quiz guessable. This
sorts the options of every question by a hash of the question ``id`` and option text.
The order is the same on every machine, and running the script again changes nothing.

Explanations must not refer to an option by its position ("option 2", "the first one").

Usage:
    python3 scripts/shuffle_quiz_options.py            # reorder options in place
    python3 scripts/shuffle_quiz_options.py --check    # exit 1 if any file would change
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

from lib_content import FRONTMATTER_RE, REPO_ROOT, all_questions, load_topics

OPTIONS_RE = re.compile(r"^  options:\n((?:    - .*\n)+)", re.M)
ANSWER_RE = re.compile(r"^  answer: *\"?(\d+)\"? *$", re.M)


def sort_key(question_id: int, option_line: str) -> str:
    return hashlib.sha256(f"{question_id}:{option_line.strip()}".encode()).hexdigest()


def shuffle_options(text: str, question_id: int) -> str:
    """Return the file text with its quiz options in hash order. Other text is untouched."""
    frontmatter = FRONTMATTER_RE.match(text)
    if not frontmatter:
        return text
    head, rest = text[: frontmatter.end()], text[frontmatter.end() :]
    options, answer = OPTIONS_RE.search(head), ANSWER_RE.search(head)
    if not options or not answer:
        return text
    lines = options.group(1).splitlines(keepends=True)
    position = int(answer.group(1))
    if not 1 <= position <= len(lines):
        return text  # the validator reports this
    correct = lines[position - 1]
    ordered = sorted(lines, key=lambda line: sort_key(question_id, line))
    head = head.replace(answer.group(0), f"  answer: {ordered.index(correct) + 1}", 1)
    head = head.replace(options.group(1), "".join(ordered), 1)
    return head + rest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="list files that would change, without writing")
    args = parser.parse_args()

    changed = []
    for question in all_questions(load_topics()):
        if question.quiz is None:
            continue
        text = question.path.read_text(encoding="utf-8")
        updated = shuffle_options(text, question.id)
        if updated == text:
            continue
        changed.append(question.path.relative_to(REPO_ROOT))
        if not args.check:
            question.path.write_text(updated, encoding="utf-8")

    if args.check and changed:
        for path in changed:
            print(f"unshuffled: {path}")
        print(f"{len(changed)} quiz blocks need shuffling. Run: python3 scripts/shuffle_quiz_options.py")
        return 1
    print(f"Quiz options: {'all in order' if args.check else f'reordered in {len(changed)} files'}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
