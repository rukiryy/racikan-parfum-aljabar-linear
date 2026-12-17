import unittest

from streamlit_app import format_solution, gauss_jordan


class GaussJordanTests(unittest.TestCase):
    def test_existing_two_by_two_example_still_has_one_solution(self):
        matrix = [[1, 1], [1, 2]]
        augmented_matrix = [[1, 1, 7], [1, 2, 11]]

        unused_reduced, pivot_columns, unused_steps = gauss_jordan(matrix)
        reduced, augmented_pivots, unused_steps = gauss_jordan(augmented_matrix, True)
        solutions = format_solution(reduced, augmented_pivots, 2)

        self.assertEqual(len(pivot_columns), 2)
        self.assertEqual(solutions, ["x1 = 3", "x2 = 4"])

    def test_three_by_three_system_has_one_solution(self):
        augmented_matrix = [
            [1, 1, 1, 4],
            [2, -1, 1, 0],
            [1, 2, -1, 9],
        ]

        reduced, pivot_columns, unused_steps = gauss_jordan(augmented_matrix, True)
        solutions = format_solution(reduced, pivot_columns, 3)

        self.assertEqual(pivot_columns, [0, 1, 2])
        self.assertEqual(solutions, ["x1 = 2", "x2 = 3", "x3 = -1"])

    def test_solution_can_include_ingredient_names(self):
        augmented_matrix = [
            [1, 1, 1, 6],
            [1, 2, 1, 9],
            [2, 1, 3, 10],
        ]

        reduced, pivot_columns, unused_steps = gauss_jordan(augmented_matrix, True)
        solutions = format_solution(
            reduced,
            pivot_columns,
            3,
            ["Citrus", "Floral", "Woody"],
        )

        self.assertEqual(
            solutions,
            ["Citrus (x1) = 2", "Floral (x2) = 3", "Woody (x3) = 1"],
        )

    def test_three_by_three_system_can_have_infinite_solutions(self):
        augmented_matrix = [
            [1, 1, 1, 6],
            [2, 2, 2, 12],
            [0, 0, 0, 0],
        ]

        reduced, pivot_columns, unused_steps = gauss_jordan(augmented_matrix, True)
        solutions = format_solution(reduced, pivot_columns, 3)

        self.assertEqual(pivot_columns, [0])
        self.assertEqual(solutions, ["x1 = 6 - t1 - t2", "x2 = t1", "x3 = t2"])
        self.assertEqual(3 - len(pivot_columns), 2)

    def test_three_by_three_system_can_be_inconsistent(self):
        matrix = [[1, 1, 1], [2, 2, 2], [0, 0, 0]]
        augmented_matrix = [[1, 1, 1, 6], [2, 2, 2, 13], [0, 0, 0, 0]]

        unused_reduced, pivot_columns, unused_steps = gauss_jordan(matrix)
        unused_reduced, augmented_pivots, unused_steps = gauss_jordan(
            augmented_matrix, True
        )

        self.assertEqual(len(pivot_columns), 1)
        self.assertEqual(len(augmented_pivots), 2)
        self.assertGreater(len(augmented_pivots), len(pivot_columns))


if __name__ == "__main__":
    unittest.main()
