"""Automated unit tests for `tools/problem_bank.py` and `520+easy_problem.md`."""

import json
from pathlib import Path
import tempfile
import unittest

from tools.problem_bank import (
    DEFAULT_PROBLEM_FILE,
    export_catalog_json,
    filter_by_section,
    get_problem,
    load_problems,
    pick_random_problem,
    search_problems,
    summarize_sections,
)


class TestProblemBankParser(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.problems = load_problems(DEFAULT_PROBLEM_FILE)

    def test_all_520_problems_parsed_without_gaps(self) -> None:
        self.assertEqual(len(self.problems), 520)
        numbers = [p.number for p in self.problems]
        self.assertEqual(numbers, list(range(1, 521)))

    def test_all_eight_sections_present(self) -> None:
        summaries = summarize_sections(self.problems)
        codes = [s.code for s in summaries]
        self.assertEqual(codes, ["A", "B", "C", "D", "E", "F", "G", "H"])
        self.assertEqual(sum(s.count for s in summaries), 520)

    def test_get_problem_valid_and_invalid(self) -> None:
        p1 = get_problem(self.problems, 1)
        self.assertEqual(p1.section_code, "A")
        self.assertIn("Hello, name", p1.prompt)

        p520 = get_problem(self.problems, 520)
        self.assertEqual(p520.section_code, "H")

        with self.assertRaises(KeyError):
            get_problem(self.problems, 999)

    def test_filter_by_section_case_insensitive(self) -> None:
        sec_a = filter_by_section(self.problems, "a")
        self.assertEqual(len(sec_a), 70)
        self.assertTrue(all(p.section_code == "A" for p in sec_a))

        sec_h = filter_by_section(self.problems, "H")
        self.assertEqual(len(sec_h), 20)

    def test_search_english_and_bengali_keywords(self) -> None:
        celsius_hits = search_problems(self.problems, "celsius")
        self.assertGreaterEqual(len(celsius_hits), 2)

        bengali_hits = search_problems(self.problems, "যোগফল")
        self.assertGreaterEqual(len(bengali_hits), 1)

        self.assertEqual(search_problems(self.problems, "   "), [])

    def test_pick_random_problem_reproducible(self) -> None:
        first = pick_random_problem(self.problems, section_code="B", seed=42)
        second = pick_random_problem(self.problems, section_code="B", seed=42)
        self.assertEqual(first, second)
        self.assertEqual(first.section_code, "B")

        with self.assertRaises(ValueError):
            pick_random_problem(self.problems, section_code="Z", seed=1)

    def test_export_catalog_json_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "catalog.json"
            export_catalog_json(self.problems, out_path)
            data = json.loads(out_path.read_text(encoding="utf-8"))
            self.assertEqual(data["total_problems"], 520)
            self.assertEqual(len(data["sections"]), 8)
            self.assertEqual(len(data["problems"]), 520)


if __name__ == "__main__":
    unittest.main()
