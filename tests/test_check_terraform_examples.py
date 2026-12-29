"""Unit tests for the Terraform example check."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from check_terraform_examples import hcl_blocks, write_blocks

PAGE = """# Page

```hcl
a = 1
```

```bash
echo "not hcl"
```

- A block in a list:

  ```hcl title="main.tf"
  b = 2
  ```

```Terraform
c = 3
```
"""


class HclBlockTests(unittest.TestCase):
    def test_finds_only_hcl_blocks_with_their_first_line(self):
        self.assertEqual(hcl_blocks(PAGE), [(4, "a = 1\n"), (14, "  b = 2\n"), (18, "c = 3\n")])

    def test_written_files_keep_the_line_numbers_of_the_page(self):
        with tempfile.TemporaryDirectory() as directory:
            root, target = Path(directory) / "vault", Path(directory) / "out"
            (root / "topic").mkdir(parents=True)
            target.mkdir()
            page = root / "topic" / "question.md"
            page.write_text(PAGE, encoding="utf-8")

            self.assertEqual(write_blocks([page], root, target), 3)

            written = (target / "topic__question.L14.tf").read_text(encoding="utf-8")
            self.assertEqual(written.splitlines()[13], PAGE.splitlines()[13])


if __name__ == "__main__":
    unittest.main()
