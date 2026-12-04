from collections import Counter

rainbow = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

def run_part1(path: str) -> int:
    with open(path) as f:
        program = f.readline()
    distance = 0
    cur_pos = 0
    for c in program:
        next_pos = rainbow[c]
        distance += get_dist(cur_pos, next_pos)
        cur_pos = next_pos
    return distance

def run_part2(path: str) -> int:
    with open(path) as f:
        program = f.readline()
    freqs = Counter(program)
    cur_pos = 0
    distance = 0
    if freqs['r'] > 0:
        distance += 6 * freqs['r']
    for k, v in reversed(rainbow.items()):
        if k == 'r':
            break
        next_pos = v
        if freqs[k] > 0:
            distance += get_dist(cur_pos, next_pos) + 6 * (freqs[k] - 1)
            cur_pos = next_pos
    return distance

def get_dist(cur_pos: int, next_pos: int) -> int:
    if cur_pos >= next_pos:
        return 6 - cur_pos + next_pos
    return next_pos - cur_pos
