import unittest

from solution import solve


class Day09Tests(unittest.TestCase):
    def test_official_small_example(self):
        self.assertEqual(solve("F-7\n|#|\nL-J\n"), 50104)

    def test_official_partially_repaired_example(self):
        board = ("...#..\n......\nF...F.\nL..7..\n......\n...#..\n")
        self.assertEqual(solve(board), 290521)

    def test_official_large_example(self):
        board = ("..........\n.|.F..|...\n..|....-..\n...L.F-..J\nL...#...-.\n.....-...|\n..7#L..|..\n|.........\n..||..-.-.\n..........\n")
        self.assertEqual(solve(board), 1853455)

    def test_only_obstructions_cost_nothing(self):
        self.assertEqual(solve("##\n##\n"), 0)

    def test_single_determined_loop_counts_all_tiles(self):
        self.assertEqual(solve("..\n..\n"), 20060)

    def test_out_of_bounds_and_obstruction_exclude_connections(self):
        self.assertEqual(solve("..#\n..#\n"), 20060)


if __name__ == "__main__":
    unittest.main()
