"""Syntax checks for the examples in question pages."""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from importlib.util import find_spec
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from check_code_examples import check_page, examples

PAGE = Path("cicd/runner.md")


class FenceTests(unittest.TestCase):
    def test_indented_fence_and_nested_example(self):
        text = "````text\n```json\nbad\n```\n````\n\n  ~~~py\n  x = 42\n  ~~~\n"
        self.assertEqual(list(examples(text)), [(8, "py", "x = 42\n")])


@unittest.skipUnless(find_spec("yaml"), "install PyYAML to check code examples")
class ExampleTests(unittest.TestCase):
    def test_reports_each_error_at_the_page_line(self):
        text = 'Title\n```yaml\nsteps:\n  - run: echo "Building: $TITLE"\n```\n'
        text += '```json\n{\n  "missing": }\n```\n```python\nif True\n```\n'
        with redirect_stderr(io.StringIO()) as err:
            self.assertEqual(check_page(PAGE, text), 3)
        for line in ("4: yaml", "8: json", "11: python"):
            self.assertIn(f"{PAGE}:{line}", err.getvalue())

    def test_marked_template_does_not_hide_the_next_block_or_document(self):
        text = "```yaml\n# excerpt - Helm\n{{- if .Values }}\n```\n```yml\nok: 1\n---\nbad: ]\n```\n"
        with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()) as err:
            self.assertEqual(check_page(PAGE, text), 1)
        self.assertIn("excerpt", out.getvalue())
        self.assertIn(f"{PAGE}:8:", err.getvalue())

    def test_only_workflows_are_exported_and_line_numbers_match(self):
        text = 'Page\n```yaml\non: push\njobs:\n  build:\n    steps:\n      - run: |\n          echo "Building: $TITLE"\n```\n'
        text += "```yaml\njobs: {}\n```\n```yml\non: push\n```\n"
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(check_page(PAGE, text, Path(tmp)), 0)
            (workflow,) = Path(tmp).rglob("*.yaml")
            self.assertEqual(workflow.read_text().splitlines()[2:8], text.splitlines()[2:8])

    @patch("check_code_examples.shutil.which", return_value="bash")
    def test_bash_is_syntax_only_and_nonblocking(self, _which):
        with patch("check_code_examples.subprocess.run") as run, redirect_stdout(io.StringIO()) as out:
            run.return_value.stderr = "syntax error"
            run.return_value.returncode = 2
            self.assertEqual(check_page(PAGE, "```bash\ngit show <sha>\n```\n"), 0)
        self.assertEqual(run.call_args.args[0], ["bash", "-n"])
        self.assertIn("warning", out.getvalue())
