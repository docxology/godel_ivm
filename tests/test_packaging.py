"""Packaging/version consistency checks for the public godel-ivm distribution."""

from __future__ import annotations

import json
import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


class PackagingTests(unittest.TestCase):
    def test_package_version_and_catalog_data_match_pyproject(self) -> None:
        project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
        import ivm_package

        self.assertEqual(ivm_package.__version__, project["version"])
        self.assertEqual(project["name"], "godel-ivm")
        packaged = ROOT / "src" / "ivm_package" / "data" / "ivm_coordinates.json"
        self.assertTrue(packaged.is_file())
        data = json.loads(packaged.read_text(encoding="utf-8"))
        self.assertIn("tetrahedron", data)


if __name__ == "__main__":
    unittest.main()
