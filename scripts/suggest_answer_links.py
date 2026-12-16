#!/usr/bin/env python3
"""Suggest the closest answer for each question on the interview question-list pages.

Employer pages list what was asked, and each question should link to the answer that
covers it. This ranks answers by text similarity, using the same method as
``inject_wikilinks.py``. It only prints suggestions: a person decides, because a
high score means shared words, not a correct match.

Usage:
    python3 scripts/suggest_answer_links.py > review.md          # every unlinked question
    python3 scripts/suggest_answer_links.py --page cisco         # pages whose slug contains "cisco"
    python3 scripts/suggest_answer_links.py --coverage           # linked share per page
"""

from __future__ import annotations

import argparse
import math
import sys
from collections import Counter
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

from inject_wikilinks import STOPWORDS, WORD_RE, tfidf_vectors
from lib_content import Question, all_questions, is_question_list, listed_questions, load_topics

SUGGESTIONS = 3


def rank_answers(text: str, vectors: dict[int, dict[str, float]]) -> list[tuple[float, int]]:
    """``(score, question id)`` pairs, best first, for one interview question."""
    words = Counter(w for w in WORD_RE.findall(text.lower()) if len(w) > 2 and w not in STOPWORDS)
    norm = math.sqrt(sum(n * n for n in words.values())) or 1.0
    scored = ((round(sum(n * v.get(w, 0.0) for w, n in words.items()) / norm, 3), qid) for qid, v in vectors.items())
    return sorted((s for s in scored if s[0] > 0), key=lambda s: (-s[0], s[1]))


def print_coverage(pages: list[Question]) -> None:
    rows = []
    for page in pages:
        listed = listed_questions(page)
        rows.append((len(listed), sum(1 for item in listed if item.target), page.slug))
    for total, linked, slug in sorted(rows, key=lambda r: (-r[0], r[2])):
        print(f"{linked:4} of {total:4} linked  {linked / total if total else 0:4.0%}  {slug}")
    total, linked = sum(r[0] for r in rows), sum(r[1] for r in rows)
    print(f"{linked:4} of {total:4} linked  {linked / total if total else 0:4.0%}  all pages")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--page", default="", help="only pages whose slug contains this text")
    parser.add_argument("--coverage", action="store_true", help="print the linked share per page and exit")
    args = parser.parse_args()

    questions = all_questions(load_topics())
    pages = [q for q in questions if is_question_list(q) and args.page in q.slug]
    if not pages:
        print(f"No question-list page matches '{args.page}'.", file=sys.stderr)
        return 1
    if args.coverage:
        print_coverage(pages)
        return 0

    answers = [q for q in questions if not is_question_list(q)]
    by_id = {q.id: q for q in answers}
    vectors = tfidf_vectors(answers)
    for page in pages:
        unlinked = [item for item in listed_questions(page) if not item.target]
        if not unlinked:
            continue
        print(f"## {page.title}\n\n`{page.topic_dir}/{page.filename}`\n")
        for item in unlinked:
            print(f"- {item.text}")
            for score, qid in rank_answers(item.text, vectors)[:SUGGESTIONS]:
                print(f"  - {score:.3f} [{by_id[qid].title}](../{by_id[qid].topic_dir}/{by_id[qid].filename})")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
