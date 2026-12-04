import math
import unittest

from main import PhysicsSolverApp
from physics_formulas import FORMULAS, format_number, solve
from physics_tools import (
    CONVERSION_BY_LABEL,
    convert_value,
    scientific_notation,
    score_quiz,
)


class FormulaEngineTests(unittest.TestCase):
    def test_examples_produce_expected_results(self):
        self.assertEqual(len(FORMULAS), 20)
        expected_results = {
            "speed": 5,
            "distance": 100,
            "time": 20,
            "acceleration": 5,
            "final_velocity": 14,
            "force": 10,
            "mass": 5,
            "force_acceleration": 2,
            "weight": 19.62,
            "work": 30,
            "power": 20,
            "kinetic_energy": 9,
            "potential_energy": 98.1,
            "voltage": 12,
            "current": 4,
            "resistance": 4,
            "electrical_power": 24,
            "electrical_energy": 120,
            "density": 5,
            "pressure": 50,
        }
        for formula in FORMULAS:
            with self.subTest(formula=formula.name):
                solution = solve(
                    formula.key,
                    {
                        variable.symbol: value
                        for variable, value in zip(formula.inputs, formula.example)
                    },
                )
                self.assertTrue(math.isfinite(solution["result"]))
                self.assertAlmostEqual(
                    solution["result"], expected_results[formula.key]
                )
                for variable in formula.inputs:
                    self.assertIn(variable.unit, solution["substitution"])
                self.assertEqual(
                    solution["calculation"].splitlines()[-1],
                    f"{formula.target.symbol} = "
                    f"{format_number(solution['result'])} {formula.target.unit}",
                )

    def test_solver_formats_six_exam_steps_with_units(self):
        solution = solve("speed", {"d": "100", "t": "20"})
        formatted = PhysicsSolverApp._format_solution(solution)
        expected_sections = (
            "1. Given",
            "2. Required",
            "3. Formula",
            "4. Put Values",
            "5. Calculation",
            "6. Final Answer",
        )
        self.assertEqual(
            [
                line
                for line in formatted.splitlines()
                if line.startswith(tuple(expected_sections))
            ],
            list(expected_sections),
        )
        self.assertIn("Distance (d) = 100 m", formatted)
        self.assertIn("Time (t) = 20 s", formatted)
        self.assertIn("v = 100 m / 20 s", formatted)
        self.assertIn("v = 5 m/s", formatted)


class LearningToolsTests(unittest.TestCase):
    def test_unit_conversion_and_scientific_notation(self):
        speed = convert_value("72", CONVERSION_BY_LABEL["km/h to m/s"])
        self.assertEqual(speed, 20)
        self.assertEqual(scientific_notation("0.00042"), ("0.00042", "4.200000e-04"))
        with self.assertRaises(ValueError):
            scientific_notation("not a number")
        with self.assertRaises(ValueError):
            scientific_notation("inf")

    def test_quiz_scoring(self):
        result = score_quiz([1, 2, 2, 0, 1], "Beginner")
        self.assertEqual((result["score"], result["total"]), (5, 5))


if __name__ == "__main__":
    unittest.main()
