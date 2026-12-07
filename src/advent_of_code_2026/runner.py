from advent_of_code_2026.day1 import day1
from advent_of_code_2026.day2 import day2
from advent_of_code_2026.day3 import day3
from advent_of_code_2026.day5 import day5
from advent_of_code_2026.day6 import day6


def data_path(day: int) -> str:
    return f"data/day{day}/real.txt"


if __name__ == '__main__':
    print(f"Answer to Day 1 Part 1: {day1.run_part1(data_path(1))}")
    print(f"Answer to Day 1 Part 2: {day1.run_part2(data_path(1))}")
    print(f"Answer to Day 2 Part 1: {day2.run_part1(data_path(2))}")
    print(f"Answer to Day 2 Part 2: {day2.run_part2(data_path(2))}")
    print(f"Answer to Day 3 Part 1: {day3.run_part1(data_path(3))}")
    print(f"Answer to Day 3 Part 2: {day3.run_part2(data_path(3))}")
    print(f"Answer to Day 5 Part 1: {day5.run_part1(data_path(5))}")
    print(f"Answer to Day 5 Part 1: {day5.run_part2(data_path(5))}")
    print(f"Answer to Day 6 Part 1: {day6.run_part1(data_path(6))}")
