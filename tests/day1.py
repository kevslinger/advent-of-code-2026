import unittest

from advent_of_code_2026.day1 import day1

class TestDay1(unittest.TestCase):

    def test_part1(self):
        self.assertEqual(day1.run_part1("data/day1/test.txt"), 186276)


    def test_part2(self):
        self.assertEqual(day1.run_part2("data/day1/test.txt"), 193050)

if __name__ == '__main__':
    unittest.main()
