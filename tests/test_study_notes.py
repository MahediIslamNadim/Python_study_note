"""Unit tests for Python_study_note companion scripts and starter solutions."""

import importlib.util
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent.parent


def _load_module(name: str, rel_path: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


data_types_demo = _load_module("data_types_demo", "python-day-1/data_types_demo.py")
file_inspector = _load_module("file_inspector", "examples/file_inspector.py")
starter_solutions = _load_module("starter_solutions", "examples/starter_solutions.py")


class TestDataTypesDemo(unittest.TestCase):
    def test_all_core_types_present(self) -> None:
        examples = data_types_demo.get_type_examples()
        for expected in ("int", "float", "str", "bool", "list", "tuple", "dict", "set", "NoneType"):
            self.assertIn(expected, examples)
            self.assertEqual(type(examples[expected]).__name__, expected)


class TestFileInspector(unittest.TestCase):
    def test_standard_image(self) -> None:
        info = file_inspector.inspect_file_type("MyPhoto.jpg")
        self.assertEqual(info["extension"], ".jpg")
        self.assertEqual(info["category"], "Image")
        self.assertFalse(info["is_risky"])
        self.assertFalse(info["suspicious_double_extension"])

    def test_suspicious_double_extension(self) -> None:
        info = file_inspector.inspect_file_type("photo.jpg.exe")
        self.assertEqual(info["extension"], ".exe")
        self.assertEqual(info["category"], "Executable")
        self.assertTrue(info["is_risky"])
        self.assertTrue(info["suspicious_double_extension"])


class TestStarterSolutions(unittest.TestCase):
    def test_greet_and_math(self) -> None:
        self.assertEqual(starter_solutions.greet("  Nadim  "), "Hello, Nadim")
        self.assertAlmostEqual(starter_solutions.safe_divide(10, 4), 2.5)
        with self.assertRaises(ValueError):
            starter_solutions.safe_divide(10, 0)

    def test_temperature_roundtrip(self) -> None:
        self.assertAlmostEqual(starter_solutions.celsius_to_fahrenheit(100), 212.0)
        self.assertAlmostEqual(starter_solutions.fahrenheit_to_celsius(32), 0.0)

    def test_geometry_and_finance(self) -> None:
        self.assertAlmostEqual(starter_solutions.circle_area(2), 4 * math.pi)
        self.assertAlmostEqual(starter_solutions.simple_interest(1000, 5, 2), 100.0)
        self.assertAlmostEqual(starter_solutions.apply_vat(200, 10), 220.0)
        self.assertAlmostEqual(starter_solutions.apply_discount(200, 15), 170.0)
        self.assertEqual(starter_solutions.minutes_to_hours_and_minutes(135), (2, 15))

    def test_negative_inputs_raise(self) -> None:
        with self.assertRaises(ValueError):
            starter_solutions.circle_area(-1)
        with self.assertRaises(ValueError):
            starter_solutions.apply_discount(100, 120)
        with self.assertRaises(ValueError):
            starter_solutions.minutes_to_hours_and_minutes(-5)


if __name__ == "__main__":
    unittest.main()
