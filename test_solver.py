"""Tests for four_color_solver.py.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import four_color_solver as s


class TestData(unittest.TestCase):
    def test_34_provinces_and_keys(self):
        self.assertEqual(len(s.PROVINCES), 34)
        self.assertEqual(len(set(s.PROVINCES)), 34)
        self.assertEqual(set(s.ADJACENCY), set(s.PROVINCES))

    def test_adjacency_is_symmetric(self):
        for p, ns in s.ADJACENCY.items():
            for n in ns:
                self.assertIn(p, s.ADJACENCY[n], f"{p} -> {n} 缺少反向边")

    def test_no_self_loop(self):
        for p, ns in s.ADJACENCY.items():
            self.assertNotIn(p, ns)


class TestIsSafe(unittest.TestCase):
    def test_conflict(self):
        adj = {"A": ["B"], "B": ["A"]}
        self.assertFalse(s.is_safe("A", "红", {"B": "红"}, adj))

    def test_no_conflict(self):
        adj = {"A": ["B"], "B": ["A"]}
        self.assertTrue(s.is_safe("A", "绿", {"B": "红"}, adj))
        self.assertTrue(s.is_safe("A", "红", {}, adj))


class TestSolution(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result, cls.steps, cls.order, cls.count = (
            s.solve_four_color_with_history(s.PROVINCES, s.ADJACENCY, s.COLORS)
        )

    def test_solution_exists_for_all_34(self):
        self.assertIsNotNone(self.result)
        self.assertEqual(set(self.result), set(s.PROVINCES))

    def test_only_declared_colors_used(self):
        self.assertTrue(set(self.result.values()) <= set(s.COLORS))

    def test_adjacent_provinces_differ(self):
        for p, ns in s.ADJACENCY.items():
            for n in ns:
                self.assertNotEqual(self.result[p], self.result[n], f"{p} 和 {n} 同色")

    def test_step_accounting(self):
        assign_steps = [x for x in self.steps if x["action"] == "assign"]
        self.assertEqual(self.count, len(assign_steps))
        self.assertEqual(self.count, len(self.order))
        self.assertEqual(self.steps[0]["action"], "initial")
        self.assertEqual(self.steps[-1]["assignment"], self.result)

    def test_unsolvable_small_case_returns_none(self):
        r, _, _, _ = s.solve_four_color_with_history(
            ["A", "B"], {"A": ["B"], "B": ["A"]}, ["红"]
        )
        self.assertIsNone(r)


if __name__ == "__main__":
    unittest.main()
