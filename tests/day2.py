import unittest

from advent_of_code_2026.day2 import day2

class TestDay1(unittest.TestCase):

    def test_part1(self):
        self.assertEqual(day2.run_part1("data/day2/test1.txt"), 16)


    def test_part2(self):
        self.assertEqual(day2.run_part2("data/day2/test2.txt"), 32)

if __name__ == '__main__':
    unittest.main()
