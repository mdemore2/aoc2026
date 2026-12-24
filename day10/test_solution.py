import unittest

from solution import solve


REGION_ONE = '''###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################'''
REGION_TWO = '''#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################'''
REGION_THREE = '''#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################'''


class Day10Tests(unittest.TestCase):
    def test_official_first_region(self):
        self.assertEqual(solve(REGION_ONE), 28)

    def test_official_second_region(self):
        self.assertEqual(solve(REGION_TWO), 36)

    def test_official_third_region(self):
        self.assertEqual(solve(REGION_THREE), 48)

    def test_official_combined_example(self):
        self.assertEqual(solve('\n\n'.join((REGION_ONE, REGION_TWO, REGION_THREE))), 48384)

    def test_one_step_to_shelter(self):
        self.assertEqual(solve('@S'), 1)

    def test_crlf_and_extra_blank_lines_separate_regions(self):
        self.assertEqual(solve('@.S\r\n\r\n\r\n@S\r\n'), 2)

    def test_two_shelters_are_assigned_distinctly(self):
        self.assertEqual(solve('@.S\nS@.'), 3)

    def test_robots_cannot_share_one_shelter(self):
        with self.assertRaises(ValueError):
            solve('@@S')

    def test_unreachable_shelter(self):
        with self.assertRaises(ValueError):
            solve('@#S')


if __name__ == '__main__':
    unittest.main()
