#!/usr/bin/env python3
"""Validate the question vault: frontmatter, naming, IDs, links, and indexes.

Usage:
    python3 scripts/validate_content.py          # validate everything
    python3 scripts/validate_content.py --quiet  # errors only

Exit codes: 0 = clean, 1 = validation errors found.
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

from lib_content import (
    DIFFICULTIES,
    QUESTION_FILE_RE,
    REPO_ROOT,
    all_questions,
    i18n_config,
    landing_page,
    load_topics,
    normalize_markdown,
    topic_meta,
)

REQUIRED_TAGS = {"devops", "interview-questions"}
# The target of any inline link or image, with an optional <> around it and an optional title after it.
LINK_RE = re.compile(r"""\]\([ \t]*<?([^\s()<>]+)>?(?:[ \t]+(?:"[^"]*"|'[^']*'))?[ \t]*\)""")
SCHEME_RE = re.compile(r"[a-z][a-z0-9+.-]*:|//", re.I)
CODE_SPAN_RE = re.compile(r"(?<!`)(`+)(?!`).+?(?<!`)\1(?!`)")
HEADING_RE = re.compile(r"^# (.+)$", re.M)


def strip_code_blocks(text: str) -> str:
    """Blank out fenced code blocks so their contents are not linted as prose."""
    out, fence = [], None
    for line in text.splitlines():
        marker = line.lstrip()
        if fence is None and marker.startswith("```"):
            fence = "`" * (len(marker) - len(marker.lstrip("`")))
            out.append("")
            continue
        if fence is not None:
            if marker.startswith(fence):
                fence = None
            out.append("")
            continue
        out.append(line)
    return "\n".join(out)


def slugify(title: str) -> str:
    slug = title.lower()
    slug = slug.replace("&", " and ")
    slug = re.sub(r"[^a-z0-9]+", "-", slug)
    return slug.strip("-")


def anchor(heading: str) -> str:
    """The id GitHub gives a heading: lower case, spaces as hyphens, other punctuation and emoji dropped."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading).strip().lower()
    kept = (
        c for c in text if c in " -" or unicodedata.category(c)[0] in "LM" or unicodedata.category(c) in ("Nd", "Pc")
    )
    return "".join(kept).replace(" ", "-")


def anchors(text: str) -> set[str]:
    """Every anchor a link can point to in a Markdown file. Repeated headings get -1, -2 and so on."""
    found: set[str] = set()
    seen: dict[str, int] = {}
    prose = strip_code_blocks(text)
    for heading in re.findall(r"^#{1,6}[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$", prose, re.M):
        name = anchor(heading)
        count = seen.get(name, 0)
        seen[name] = count + 1
        found.add(f"{name}-{count}" if count else name)
    return found | set(re.findall(r"""<[a-z][^>]*\s(?:id|name)=["']([^"']+)["']""", prose, re.I))


def link_problem(md: Path, target: str) -> str | None:
    """Why a link in the file ``md`` leads nowhere, or None. Links to other sites are not checked."""
    if SCHEME_RE.match(target):
        return None
    path_part, _, fragment = target.partition("#")
    path_part = unquote(path_part.partition("?")[0])
    linked = (md.parent / path_part).resolve() if path_part else md
    if not linked.exists():
        return f"broken link -> {target}"
    if linked.is_dir():
        linked = linked / "README.md"
    # `#L12` points at a line of the file, not at a heading.
    if not fragment or linked.suffix != ".md" or not linked.exists() or re.match(r"L\d+", fragment):
        return None
    if unquote(fragment).lower() not in anchors(linked.read_text(encoding="utf-8")):
        return f"broken link -> {target} (no such heading)"
    return None


REQUIRED_SECTIONS = ("Detail", "Example", "Interview tips")


def section_problems(topic_directory: str, body: str) -> list[str]:
    """The parts of a question page that CONTRIBUTING.md asks for and ``body`` does not have."""
    prose = strip_code_blocks(body)
    headings = set(re.findall(r"^## (.+?)[ \t]*$", prose, re.M))
    # An interview experience lists the questions asked instead of answering one.
    is_experience = topic_directory == "interview-experience" and "Questions" in headings
    problems = []
    if not is_experience:
        if not re.search(r"^\*\*Short answer:\*\*[ \t]*\S", prose, re.M):
            problems.append("missing the `**Short answer:**` line")
        problems.extend(f"missing the `## {name}` section" for name in REQUIRED_SECTIONS if name not in headings)
    if not re.search(r"^\[⬅ Back to [^\]]+\]\(\./README\.md\) · \[All topics\]\(\.\./README\.md\)[ \t]*$", prose, re.M):
        problems.append("missing the `[⬅ Back to <topic>](./README.md) · [All topics](../README.md)` footer")
    return problems


def check_questions(topics, errors: list[str]) -> None:
    seen_ids: dict[int, Path] = {}
    for topic in topics:
        for q in topic.questions:
            rel = q.path.relative_to(REPO_ROOT)

            if not q.title:
                errors.append(f"{rel}: missing `title` in frontmatter")
            if q.id < 0:
                errors.append(f"{rel}: missing or non-numeric `id` in frontmatter")
            elif q.id in seen_ids:
                errors.append(f"{rel}: duplicate id {q.id} (also {seen_ids[q.id].relative_to(REPO_ROOT)})")
            else:
                seen_ids[q.id] = q.path

            if q.category != topic.title:
                errors.append(f"{rel}: category '{q.category}' does not match topic '{topic.title}'")
            if q.difficulty not in DIFFICULTIES:
                errors.append(f"{rel}: difficulty '{q.difficulty}' not one of {', '.join(DIFFICULTIES)}")
            missing_tags = (REQUIRED_TAGS | {topic.directory}) - set(q.tags)
            if missing_tags:
                errors.append(f"{rel}: missing required tag(s): {', '.join(sorted(missing_tags))}")

            expected_slug = slugify(q.title)
            if q.title and q.slug != expected_slug:
                errors.append(f"{rel}: filename slug '{q.slug}' should be '{expected_slug}' for this title")

            heading = HEADING_RE.search(q.body)
            if not heading:
                errors.append(f"{rel}: body must start with a `# <title>` heading")
            elif heading.group(1).strip() != q.title:
                errors.append(f"{rel}: heading text does not match frontmatter title")

            errors.extend(f"{rel}: {problem}" for problem in section_problems(topic.directory, q.body))

            # Indented prose outside a fence silently renders as a code block.
            in_fence = False
            for line in q.body.splitlines():
                if line.lstrip().startswith("```"):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                if line.startswith("    ") and not line.strip().startswith(("-", "*", "|")):
                    errors.append(f"{rel}: 4-space indented prose renders as a code block - de-indent it")
                    break


QUIZ_KEYS = {"stem", "options", "answer", "explanation"}
QUIZ_MIN_OPTIONS, QUIZ_MAX_OPTIONS = 3, 5
QUIZ_MIN_EXPLANATION = 40
QUIZ_BANNED_OPTIONS = ("all of the above", "none of the above", "both of the above", "a and b")


def check_quiz_blocks(topics, errors: list[str]) -> None:
    """Validate the optional multiple-choice block. Absent is fine; malformed is not."""
    for topic in topics:
        for q in topic.questions:
            if q.quiz is None:
                continue
            rel = q.path.relative_to(REPO_ROOT)
            quiz = q.quiz

            unknown = sorted(set(quiz) - QUIZ_KEYS)
            if unknown:
                errors.append(f"{rel}: unknown quiz key(s): {', '.join(unknown)}")

            options = quiz.get("options")
            if not isinstance(options, list) or not all(isinstance(o, str) for o in options):
                errors.append(f"{rel}: quiz.options must be a list of strings")
                continue
            if not QUIZ_MIN_OPTIONS <= len(options) <= QUIZ_MAX_OPTIONS:
                errors.append(
                    f"{rel}: quiz.options has {len(options)} entries (need {QUIZ_MIN_OPTIONS}-{QUIZ_MAX_OPTIONS})"
                )
            if any(not o.strip() for o in options):
                errors.append(f"{rel}: quiz.options contains an empty option")
            lowered = [o.strip().lower() for o in options]
            if len(set(lowered)) != len(lowered):
                errors.append(f"{rel}: quiz.options contains duplicates")
            for option in lowered:
                if option.startswith(QUIZ_BANNED_OPTIONS):
                    errors.append(f"{rel}: quiz.options must not use '{option}' style answers")

            answer = str(quiz.get("answer", ""))
            if not answer.isdigit():
                errors.append(f"{rel}: quiz.answer must be the 1-based index of the correct option")
            elif not 1 <= int(answer) <= len(options):
                errors.append(f"{rel}: quiz.answer {answer} is out of range for {len(options)} options")

            explanation = quiz.get("explanation")
            if not isinstance(explanation, str) or len(explanation.strip()) < QUIZ_MIN_EXPLANATION:
                errors.append(
                    f"{rel}: quiz.explanation must be at least {QUIZ_MIN_EXPLANATION} characters - "
                    "say why the answer is right and why the tempting option is wrong"
                )

            stem = quiz.get("stem")
            if stem is not None and (not isinstance(stem, str) or not stem.strip()):
                errors.append(f"{rel}: quiz.stem is present but empty - omit it to reuse the title")


# The whole set must not be guessable. Lower QUIZ_MAX_LONGEST_SHARE as options are rewritten.
QUIZ_MAX_POSITION_SHARE = 0.35
QUIZ_MAX_LONGEST_SHARE = 0.85
QUIZ_TARGET_LONGEST_SHARE = 0.40
QUIZ_MIN_SAMPLE = 40
POSITION_REFERENCE_RE = re.compile(
    r"\b(?:option|choice|answer)s? (?:[A-E]|[1-5])\b|\b(?:first|second|third|fourth|fifth|last) (?:option|choice|answer)\b",
    re.I,
)


def quiz_balance(topics) -> tuple[int, dict[int, int], int]:
    """Return the quiz count, answers per position, and how often the answer is the single longest option."""
    positions: dict[int, int] = {}
    total = longest = 0
    for q in all_questions(topics):
        options, answer = (q.quiz or {}).get("options"), str((q.quiz or {}).get("answer", ""))
        if not isinstance(options, list) or not answer.isdigit() or not 1 <= int(answer) <= len(options):
            continue  # malformed blocks are reported by check_quiz_blocks
        total += 1
        positions[int(answer)] = positions.get(int(answer), 0) + 1
        lengths = [len(o) for o in options]
        top = max(lengths)
        longest += lengths[int(answer) - 1] == top and lengths.count(top) == 1
    return total, positions, longest


def check_quiz_balance(topics, errors: list[str]) -> None:
    """Fail when the answers can be guessed from option position or length."""
    for q in all_questions(topics):
        if q.quiz and POSITION_REFERENCE_RE.search(str(q.quiz.get("explanation", ""))):
            errors.append(
                f"{q.path.relative_to(REPO_ROOT)}: quiz.explanation refers to an option by position - "
                "options are reordered, so describe the option instead"
            )

    total, positions, longest = quiz_balance(topics)
    if total < QUIZ_MIN_SAMPLE:
        return  # shares mean little on a small set
    for position, count in sorted(positions.items()):
        if count / total > QUIZ_MAX_POSITION_SHARE:
            errors.append(
                f"quiz: option {position} is correct in {count / total:.0%} of questions "
                f"(limit {QUIZ_MAX_POSITION_SHARE:.0%}) - run `python3 scripts/shuffle_quiz_options.py`"
            )
    if longest / total > QUIZ_MAX_LONGEST_SHARE:
        errors.append(
            f"quiz: the correct option is the longest in {longest / total:.0%} of questions "
            f"(limit {QUIZ_MAX_LONGEST_SHARE:.0%}) - shorten it and move the reasoning into the explanation"
        )


def check_links(errors: list[str]) -> None:
    for md in sorted(REPO_ROOT.rglob("*.md")):
        if ".git" in md.parts or "node_modules" in md.parts:
            continue
        text = CODE_SPAN_RE.sub("", strip_code_blocks(md.read_text(encoding="utf-8")))
        for target in LINK_RE.findall(text):
            problem = link_problem(md, target)
            if problem:
                errors.append(f"{md.relative_to(REPO_ROOT)}: {problem}")


YAML_FENCE_RE = re.compile(r"^```ya?ml\n(.*?)^```", re.M | re.S)
# Required `spec` fields per kind. Missing ones make `kubectl apply` reject the example.
REQUIRED_SPEC_FIELDS = {
    "Deployment": ("selector", "template"),
    "StatefulSet": ("selector", "template"),
    "DaemonSet": ("selector", "template"),
    "Application": ("project", "destination"),
}


def manifest_problems(text: str) -> list[str]:
    """Required fields missing from block-style Kubernetes manifests in ``text``.

    A document with a comment starting ``# excerpt`` is deliberately partial and skipped.
    """
    problems = []
    for fence in YAML_FENCE_RE.findall(text):
        for document in re.split(r"^---[ \t]*$", fence, flags=re.M):
            kind = re.search(r"^kind: (\w+)", document, re.M)
            if not kind or not re.search(r"^spec:[ \t]*(?:#.*)?$", document, re.M):
                continue
            if re.search(r"^\s*# excerpt\b", document, re.M):
                continue
            for name in REQUIRED_SPEC_FIELDS.get(kind[1], ()):
                if not re.search(rf"^  {name}:", document, re.M):
                    problems.append(f"{kind[1]} example has no spec.{name} (add it, or mark it `# excerpt`)")
    return problems


def check_manifests(topics, errors: list[str]) -> None:
    for q in all_questions(topics):
        rel = q.path.relative_to(REPO_ROOT)
        errors.extend(f"{rel}: {problem}" for problem in manifest_problems(q.body))


SITE_LINK_RE = re.compile(r"\]\((https://mchittineni\.github\.io/ultimate-devops-guide/[^)\s]*)\)")


def missing_site_links(english: str, page: str) -> list[str]:
    """Links to the published site that are in ``english`` but not in ``page``."""
    return sorted(set(SITE_LINK_RE.findall(english)) - set(SITE_LINK_RE.findall(page)))


def check_indexes(topics, errors: list[str]) -> None:
    """Fail if generated indexes are stale relative to the question files."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from generate_indexes import (
        render_badges,
        render_headline,
        render_language_bar,
        render_root_toc,
        render_stats,
        render_topic_readme,
    )

    for topic in topics:
        readme = topic.path / "README.md"
        if not readme.exists():
            errors.append(f"{topic.directory}/README.md: missing topic index")
            continue
        current = readme.read_text(encoding="utf-8")
        if normalize_markdown(render_topic_readme(topic, current, topics)) != normalize_markdown(current):
            errors.append(f"{topic.directory}/README.md: stale - run `python3 scripts/generate_indexes.py`")

    root = normalize_markdown((REPO_ROOT / "README.md").read_text(encoding="utf-8"))
    for marker, payload in (
        ("HEADLINE", render_headline(topics)),
        ("BADGES", render_badges(topics)),
        ("TOC", render_root_toc(topics)),
        ("STATS", render_stats(topics)),
        ("LANGS", render_language_bar(i18n_config()["canonical"]["code"])),
    ):
        if normalize_markdown(payload) not in root:
            errors.append(f"README.md: {marker} block is stale - run `python3 scripts/generate_indexes.py`")

    for lang in i18n_config()["languages"]:
        page_path = landing_page(lang["code"])
        rel = page_path.relative_to(REPO_ROOT)
        if not page_path.exists():
            errors.append(f"{rel}: missing translated landing page for `{lang['code']}`")
            continue
        page = normalize_markdown(page_path.read_text(encoding="utf-8"))
        for marker, payload in (
            ("LANGS", render_language_bar(lang["code"])),
            ("BADGES", render_badges(topics)),
        ):
            if normalize_markdown(payload) not in page:
                errors.append(f"{rel}: {marker} block is stale - run `python3 scripts/generate_indexes.py`")
        for link in missing_site_links(root, page):
            errors.append(f"{rel}: missing site link {link} - it is in the English README.md")


def check_orphan_files(errors: list[str]) -> None:
    """Catch topic directories that exist on disk but are not registered, and bad filenames."""
    registered = set(topic_meta())
    skip = {"scripts", "tests", "docs", "i18n", ".git", ".github", "node_modules", "DevOps-Interview-Guide"}
    for entry in sorted(p for p in REPO_ROOT.iterdir() if p.is_dir()):
        if entry.name in skip or entry.name.startswith("."):
            continue
        if entry.name not in registered:
            errors.append(f"{entry.name}/: directory is not registered in scripts/topic_meta.json")
            continue
        for md in sorted(entry.glob("*.md")):
            if md.name != "README.md" and not QUESTION_FILE_RE.match(md.name):
                errors.append(f"{md.relative_to(REPO_ROOT)}: filename must match question-slug.md")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quiet", "-q", action="store_true", help="print errors only")
    args = parser.parse_args()

    topics = load_topics()
    questions = all_questions(topics)
    errors: list[str] = []

    check_orphan_files(errors)
    check_questions(topics, errors)
    check_quiz_blocks(topics, errors)
    check_quiz_balance(topics, errors)
    check_links(errors)
    check_manifests(topics, errors)
    check_indexes(topics, errors)

    if not args.quiet:
        print(f"Topics:    {len(topics)}")
        print(f"Questions: {len(questions)}")
        print(f"Quiz-ready: {sum(1 for q in questions if q.quiz)}")
        total, positions, longest = quiz_balance(topics)
        if total:
            shares = ", ".join(f"{p}: {n / total:.0%}" for p, n in sorted(positions.items()))
            print(f"Quiz answer positions: {shares} (limit {QUIZ_MAX_POSITION_SHARE:.0%})")
            print(
                f"Quiz answer is the longest option: {longest / total:.0%} "
                f"(limit {QUIZ_MAX_LONGEST_SHARE:.0%}, target {QUIZ_TARGET_LONGEST_SHARE:.0%})"
            )
        ids = sorted(q.id for q in questions if q.id > 0)
        if ids:
            gaps = sorted(set(range(ids[0], ids[-1] + 1)) - set(ids))
            print(f"ID range:  {ids[0]}-{ids[-1]}" + (f" (gaps: {gaps})" if gaps else " (no gaps)"))

    if errors:
        print(f"\n{len(errors)} validation error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    if not args.quiet:
        print("\nAll checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
