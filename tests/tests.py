import unittest

from advent_of_code_2026.day1 import day1
from advent_of_code_2026.day2 import day2
from advent_of_code_2026.day3 import day3
from advent_of_code_2026.day5 import day5
from advent_of_code_2026.day6 import day6

class TestDay1(unittest.TestCase):

    def test_day1_part1(self):
        self.assertEqual(day1.run_part1("data/day1/test.txt"), 186276)


    def test_day1_part2(self):
        self.assertEqual(day1.run_part2("data/day1/test.txt"), 193050)

    def test_day2_part1(self):
        self.assertEqual(day2.run_part1("data/day2/test1.txt"), 16)

    def test_day2_part2(self):
        self.assertEqual(day2.run_part2("data/day2/test2.txt"), 32)

    def test_day3_part1(self):
        self.assertEqual(day3.run_part1("data/day3/test1.txt"), 30)

    def test_day3_part2(self):
        self.assertEqual(day3.run_part2("data/day3/test2.txt"), 196)

    def test_day5_part1(self):
        self.assertEqual(day5.run_part1("data/day5/test.txt"), 4268)

    def test_day5_part2(self):
        self.assertEqual(day5.run_part2("data/day5/test.txt"), 35332647)

    def test_day6_part1(self):
        self.assertEqual(day6.run_part1("data/day6/test.txt"), 6)

if __name__ == '__main__':
    unittest.main()
