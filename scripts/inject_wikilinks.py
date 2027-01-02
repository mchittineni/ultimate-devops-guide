#!/usr/bin/env python3
"""Write the generated ``## Related Concepts`` block into every question file.

Each question links to the closest questions in *other* topics, ranked by TF-IDF
similarity of their titles and bodies. There is no topic map to maintain, so a new
topic or question gets relevant links without further setup.

The block sits between BEGIN/END GENERATED RELATED TOPICS markers and is rebuilt on
each run, so renamed questions never leave stale links behind.

Usage:
    python3 scripts/inject_wikilinks.py            # write the blocks
    python3 scripts/inject_wikilinks.py --check    # exit 1 if any block is stale
"""

from __future__ import annotations

import argparse
import math
import re
import sys
from collections import Counter
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

from lib_content import REPO_ROOT, Question, all_questions, load_topics

BEGIN = "<!-- BEGIN GENERATED RELATED TOPICS -->"
END = "<!-- END GENERATED RELATED TOPICS -->"
LINKS_PER_QUESTION = 3
TITLE_WEIGHT = 5
# TF-IDF scores can move slightly when an unrelated answer changes.
KEEP_RATIO = 0.98
# Interview reports mention every subject, so they would match everything. They get
# links of their own but are never offered as a related concept.
NEVER_A_TARGET = frozenset({"interview-experience"})

BLOCK_RE = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END), re.DOTALL)
RELATED_ID_RE = re.compile(r"^- \(`#(\d+)`\): ", re.M)
UNMARKED_RE = re.compile(r"^## Related (?:Concepts|Questions)$", re.M)
CODE_RE = re.compile(r"```.*?```", re.DOTALL)
LINK_TARGET_RE = re.compile(r"\]\([^)]*\)")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
WORD_RE = re.compile(r"[a-z][a-z0-9]+")

_STOPWORD_TEXT = (
    "the and for with that this from are was were has have had not but you your its it's into than then "
    "what how why when where which who does did can could should would will may might must one two more "
    "most less such each every also only use used uses using between across over under per via they them "
    "their there these those being been because while about after before both any all some other same "
    "short answer detail example interview tips devops"
)
STOPWORDS = frozenset(_STOPWORD_TEXT.split())


def terms(question: Question) -> Counter[str]:
    """Weighted word counts for one question, ignoring code, URLs, and generated links."""
    body = LINK_TARGET_RE.sub(" ", CODE_RE.sub(" ", BLOCK_RE.sub(" ", question.body)))
    text = f"{question.title} " * TITLE_WEIGHT + body
    return Counter(w for w in WORD_RE.findall(text.lower()) if len(w) > 2 and w not in STOPWORDS)


def tfidf_vectors(questions: list[Question]) -> dict[int, dict[str, float]]:
    """Unit-length TF-IDF vector per question ID."""
    counts = {q.id: terms(q) for q in questions}
    doc_freq = Counter(word for count in counts.values() for word in count)
    vectors = {}
    for qid, count in counts.items():
        vector = {w: (1 + math.log(n)) * math.log(len(counts) / doc_freq[w]) for w, n in count.items()}
        norm = math.sqrt(sum(v * v for v in vector.values())) or 1.0
        vectors[qid] = {w: v / norm for w, v in vector.items()}
    return vectors


def select_links(scores: dict[int, float], previous: list[int]) -> list[int]:
    """Prefer the old order within 2% of the best remaining match at each position."""
    remaining = scores.copy()
    selected = []
    for _ in range(min(LINKS_PER_QUESTION, len(remaining))):
        best = max(remaining, key=lambda qid: (remaining[qid], -qid))
        cutoff = remaining[best] * KEEP_RATIO
        choice = next((qid for qid in previous if qid in remaining and remaining[qid] >= cutoff), best)
        selected.append(choice)
        del remaining[choice]
    return selected


def build_cross_link_map(questions: list[Question]) -> dict[int, list[int]]:
    """IDs of the most similar questions in other topics, best first, for every question."""
    vectors = tfidf_vectors(questions)
    targets = [q for q in questions if q.topic_dir not in NEVER_A_TARGET]
    cross_map = {}
    for q in questions:
        mine = vectors[q.id]
        scores = {}
        for other in targets:
            if other.topic_dir == q.topic_dir:
                continue  # the topic index already links questions within a topic
            theirs = vectors[other.id]
            score = sum(weight * theirs.get(word, 0.0) for word, weight in mine.items())
            scores[other.id] = round(score, 9)
        block = BLOCK_RE.search(q.body)
        previous = [int(qid) for qid in RELATED_ID_RE.findall(block.group())] if block else []
        cross_map[q.id] = select_links(scores, previous)
    return cross_map


def validate_ids(questions: list[Question]) -> None:
    """Exit with a message if any question ID is missing or used twice."""
    invalid = [str(q.path) for q in questions if q.id < 0]
    duplicates = sorted(qid for qid, n in Counter(q.id for q in questions).items() if n > 1 and qid >= 0)
    if invalid or duplicates:
        raise SystemExit(f"Question ID validation failed. Missing ID: {invalid}. Duplicate IDs: {duplicates}")


def render_block(targets: list[Question]) -> str:
    # Blank lines around the markers keep the block Prettier-clean.
    items = "\n".join(f"- (`#{t.id}`): [{t.title}](../{t.topic_dir}/{t.filename})" for t in targets)
    return f"{BEGIN}\n\n## Related Concepts\n\n{items}\n\n{END}"


def footer_offset(text: str) -> int | None:
    """Offset of the last ``---`` line outside code fences, or None."""
    offset = 0
    found = None
    fence = None
    for line in text.splitlines(keepends=True):
        match = FENCE_RE.match(line)
        if fence is None and match:
            fence = match.group(1)
        elif fence is not None and line.strip().startswith(fence) and not line.strip().strip(fence[0]):
            fence = None
        elif fence is None and line.rstrip() == "---":
            found = offset
        offset += len(line)
    return found


def apply_block(content: str, body: str, block: str) -> str:
    """Return ``content`` with the block replaced, or inserted above the footer of ``body``."""
    if BLOCK_RE.search(content):
        return BLOCK_RE.sub(lambda _: block, content, count=1)
    if UNMARKED_RE.search(body):
        raise ValueError(f"has a hand-written related section. Wrap it in {BEGIN} / {END} or remove it.")
    header = content[: len(content) - len(body)]
    cut = footer_offset(body)
    if cut is None:
        return content.rstrip() + f"\n\n{block}\n"
    return header + body[:cut] + block + "\n\n" + body[cut:]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="report stale blocks without writing")
    args = parser.parse_args()

    questions = all_questions(load_topics(REPO_ROOT))
    validate_ids(questions)
    by_id = {q.id: q for q in questions}

    stale = []
    for qid, target_ids in build_cross_link_map(questions).items():
        question = by_id[qid]
        content = question.path.read_text(encoding="utf-8")
        try:
            updated = apply_block(content, question.body, render_block([by_id[i] for i in target_ids]))
        except ValueError as exc:
            raise SystemExit(f"Error: {question.path} {exc}") from exc
        if updated == content:
            continue
        stale.append(question.path.relative_to(REPO_ROOT))
        if not args.check:
            question.path.write_text(updated, encoding="utf-8")

    if args.check and stale:
        for path in stale:
            print(f"stale: {path}")
        print(f"{len(stale)} Related Concepts blocks are stale. Run: python3 scripts/regenerate_all.py")
        return 1
    verb = "checked" if args.check else f"updated {len(stale)} of"
    print(f"Related Concepts: {verb} {len(questions)} question files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
