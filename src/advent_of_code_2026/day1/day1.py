from collections import Counter

def run_part1(path: str) -> int:
    with open(path) as f:
        lines = f.readlines()
    freqs = Counter(lines)
    most_common = freqs.most_common(3)
    return int(most_common[0][0]) * int(most_common[1][0]) * int(most_common[2][0])


def run_part2(path: str) -> int:
    with open(path) as f:
        lines = f.readlines()
    freqs = Counter(lines)
    most_common = freqs.most_common(n=None)
    return int(most_common[-1][0]) * int(most_common[-2][0]) * int(most_common[-3][0])
