#!/usr/bin/env python3
"""Parse fenced examples without executing them. CI runs actionlint on the extracted workflows."""

from __future__ import annotations

import argparse
import ast
import json
import re
import shutil
import subprocess
import sys
from collections.abc import Iterator
from pathlib import Path

from lib_content import REPO_ROOT, all_questions, load_topics

FENCE = re.compile(
    r"^(?P<indent> *)(?P<mark>```+|~~~+)[ \t]*(?P<lang>[\w+-]*)[^\n]*\n(?P<code>.*?)^ *(?P=mark)[ \t]*$", re.M | re.S
)
EXCERPT = re.compile(r"^[ \t]*# excerpt\b", re.M)
LANGUAGES = {"yaml", "yml", "json", "python", "py", "bash", "sh"}


def examples(text: str) -> Iterator[tuple[int, str, str]]:
    """Yield the first source line, language and code, including fences nested in lists."""
    for match in FENCE.finditer(text):
        language = match["lang"].lower()
        if language in LANGUAGES:
            code = re.sub(rf"^ {{0,{len(match['indent'])}}}", "", match["code"], flags=re.M)
            yield text.count("\n", 0, match.start("code")) + 1, language, code


def check_page(path: Path, text: str, workflows: Path | None = None) -> int:
    try:
        import yaml
    except ImportError as exc:
        raise SystemExit("Install PyYAML to check code examples") from exc

    errors = 0
    for line, language, code in examples(text):
        if EXCERPT.search(code):
            print(f"{path}:{line}: skipping marked {language} excerpt")
            continue
        try:
            if language in {"yaml", "yml"}:
                # BaseLoader keeps 'on' as a string and constructs no Python objects from tags.
                documents = list(yaml.load_all(code, Loader=yaml.BaseLoader))
                if workflows and any(isinstance(doc, dict) and "on" in doc and "jobs" in doc for doc in documents):
                    # Pad the workflow so actionlint reports line numbers from the Markdown page.
                    target = workflows / path.parent / f"{path.name}.L{line}.yaml"
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_text("\n" * (line - 1) + code, encoding="utf-8")
            elif language == "json":
                json.loads(code)
            elif language in {"python", "py"}:
                ast.parse(code)
            else:
                bash = shutil.which("bash")
                if not bash:
                    raise SystemExit("Install Bash to check shell examples")
                result = subprocess.run([bash, "-n"], input=code, capture_output=True, text=True, encoding="utf-8")
                if result.returncode:
                    detail = result.stderr.splitlines()[0] if result.stderr else "syntax error"
                    print(f"{path}:{line}: warning: {detail}")
                continue
        except yaml.YAMLError as exc:
            mark = getattr(exc, "problem_mark", None)
            offset = mark.line if mark else 0
            message = getattr(exc, "problem", None) or str(exc).splitlines()[0]
        except (json.JSONDecodeError, SyntaxError) as exc:
            offset = (exc.lineno or 1) - 1
            message = exc.msg
        else:
            continue
        print(f"{path}:{line + offset}: {language}: {message}", file=sys.stderr)
        errors += 1
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workflows", type=Path, help="write GitHub Actions examples here for actionlint")
    args = parser.parse_args()
    errors = sum(
        check_page(q.path.relative_to(REPO_ROOT), q.path.read_text(encoding="utf-8"), args.workflows)
        for q in all_questions(load_topics())
    )
    print(f"Code examples: {errors} parse errors")
    return int(errors > 0)


if __name__ == "__main__":
    raise SystemExit(main())
