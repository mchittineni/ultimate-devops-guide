#!/usr/bin/env python3
"""Run every generator, in the order they depend on each other.

One edited answer can change the generated output of unrelated files, so this is the
command to run after any change to a question file.

Usage:
    python3 scripts/regenerate_all.py            # rewrite everything that is stale
    python3 scripts/regenerate_all.py --check    # write nothing; exit 1 if anything is stale
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
COMMAND = "python3 scripts/regenerate_all.py"
# The graph and the quiz feed are built from the related links, so those come first.
GENERATORS = ("generate_indexes.py", "inject_wikilinks.py", "build_knowledge_graph.py", "build_quiz_data.py")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="report stale output without writing")
    args = parser.parse_args()

    failed = []
    for script in GENERATORS:
        print(f"== {script}", flush=True)
        command = [sys.executable, str(SCRIPTS_DIR / script), *(["--check"] if args.check else [])]
        if subprocess.run(command, check=False).returncode != 0:
            failed.append(script)
            if not args.check:
                break  # the next ones would build on incomplete output

    if not failed:
        return 0
    sys.stdout.flush()
    if args.check:
        print(f"\nGenerated files are stale. To update all of them, run: {COMMAND}", file=sys.stderr)
    else:
        print(f"\n{failed[0]} failed, so the generators after it did not run.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
