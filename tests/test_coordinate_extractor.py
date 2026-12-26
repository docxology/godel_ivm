"""Focused unit tests for the Markdown polyhedron coordinate extractor."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from coordinate_extractor import CoordinateExtractor  # noqa: E402


class CoordinateExtractorTests(unittest.TestCase):
    def test_extracts_polyhedron_frequency_and_coordinates(self) -> None:
        content = """A) Section one

1 Frequency Tetrahedron 4 Spheres:
(0.0, 0.0, 0.0)
(0.5, 0.0, 0.0)
(0.25, 0.433013, 0.0)
(0.25, 0.144338, 0.408248)

B) Section two

2 Frequency Octahedron 6 Spheres:
not a coordinate
(1, 0, 0)
(0, 1, 0)
"""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "shape.md"
            path.write_text(content, encoding="utf-8")
            data = CoordinateExtractor().extract_coordinates(str(path))
        self.assertEqual(data["tetrahedron"][1]["sphere_count"], 4)
        self.assertEqual(len(data["tetrahedron"][1]["coordinates"]), 4)
        self.assertEqual(data["tetrahedron"][1]["section"], "A) Section one")
        self.assertEqual(data["octahedron"][2]["coordinates"], [(1.0, 0.0, 0.0), (0.0, 1.0, 0.0)])

    def test_missing_source_file_raises_file_not_found(self) -> None:
        with self.assertRaises(FileNotFoundError):
            CoordinateExtractor().extract_coordinates("/definitely/missing/shape.md")

    def test_unknown_section_and_zero_frequency_are_supported(self) -> None:
        content = """B) Zero case

0 Frequency Tetrahedron 1 Spheres:
(0, 0, 0)
"""
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "zero.md"
            path.write_text(content, encoding="utf-8")
            data = CoordinateExtractor().extract_coordinates(str(path))
        self.assertEqual(data["tetrahedron"][0]["coordinates"], [(0.0, 0.0, 0.0)])


if __name__ == "__main__":
    unittest.main()
