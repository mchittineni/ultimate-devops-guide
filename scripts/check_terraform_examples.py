#!/usr/bin/env python3
"""Check that ``terraform fmt`` can parse every ``hcl`` code block in the guide.

Blocks tagged ``terraform`` or ``tf`` count too.

This finds syntax errors only. It needs the ``terraform`` binary, but no providers,
credentials or network. Formatting differences are not reported.

Usage:
    python3 scripts/check_terraform_examples.py

Exit codes: 0 = every block parses, 1 = a block does not parse, 2 = terraform is not installed.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

from lib_content import REPO_ROOT, all_questions, load_topics

HCL_BLOCK_RE = re.compile(
    r"^(?P<indent> *)(?P<fence>```+)(?:hcl|terraform|tf)\b[^\n]*\n(?P<code>.*?)^(?P=indent)(?P=fence) *$",
    re.M | re.S | re.I,
)


def hcl_blocks(text: str) -> list[tuple[int, str]]:
    """Return ``(line, code)`` for each ``hcl`` block, where line is the first line of the code."""
    return [(text.count("\n", 0, m.start("code")) + 1, m["code"]) for m in HCL_BLOCK_RE.finditer(text)]


def write_blocks(pages: list[Path], root: Path, target: Path) -> int:
    """Write each block to its own ``.tf`` file and return how many there are.

    Blank lines before the code make the line numbers in Terraform's errors match the page.
    """
    count = 0
    for page in pages:
        name = page.relative_to(root).with_suffix("").as_posix().replace("/", "__")
        for line, code in hcl_blocks(page.read_text(encoding="utf-8")):
            (target / f"{name}.L{line}.tf").write_text("\n" * (line - 1) + code, encoding="utf-8")
            count += 1
    return count


def main() -> int:
    terraform = shutil.which("terraform")
    if terraform is None:
        print("terraform is not installed or not on PATH", file=sys.stderr)
        return 2
    pages = [question.path for question in all_questions(load_topics())]
    with tempfile.TemporaryDirectory() as directory:
        count = write_blocks(pages, REPO_ROOT, Path(directory))
        result = subprocess.run(
            [terraform, "fmt", "-list=false", "-write=false", "-no-color"],
            cwd=directory,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
    if result.returncode != 0:
        print(result.stderr, file=sys.stderr)
        print("The line numbers above are the line numbers of the page.", file=sys.stderr)
        return 1
    print(f"OK: {count} hcl blocks parse")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
