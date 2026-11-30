"""Synthetic check for the organization CI smoke test."""

import unittest
from pathlib import Path


class OrganizationWorkflowTest(unittest.TestCase):
    def test_checked_out_repository_contains_readme(self):
        repository_root = Path(__file__).resolve().parents[1]
        self.assertTrue((repository_root / "README.md").is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
