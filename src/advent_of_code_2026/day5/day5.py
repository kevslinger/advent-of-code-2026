from typing import List, Set, Tuple, override
from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def push(self, cur_val: int) -> int:
        ...


class AppendButton(Button):
    def __init__(self, val: int):
        self.val = val

    @override
    def push(self, cur_val: int) -> int:
        return cur_val * 10 + self.val


class MultiplicationButton(Button):
    def __init__(self, val: int):
        self.val = val

    @override
    def push(self, cur_val: int) -> int:
        return cur_val * self.val


class DivisionButton(Button):
    def __init__(self, val: int):
        self.val = val

    @override
    def push(self, cur_val: int) -> int:
        return cur_val // self.val


class ReplacementButton(Button):
    def __init__(self, val_a: int, val_b):
        self.val_a = val_a
        self.val_b = val_b

    @override
    def push(self, cur_val: int) -> int:
        return int(str(cur_val).replace(str(self.val_a), str(self.val_b)))


class OctalButton(Button):
    @override
    def push(self, cur_val: int) -> int:
        return int(str(oct(cur_val))[2:])


class BackspaceButton(Button):
    @override
    def push(self, cur_val: int) -> int:
        return cur_val // 10


def create_button(button: str) -> Button:
    without_brackets = button[1:-1]
    if without_brackets == 'bksp':
        return BackspaceButton()
    if without_brackets == 'oct':
        return OctalButton()
    if '->' in without_brackets:
        parts = without_brackets.split('->')
        return ReplacementButton(parts[0], parts[1])
    if '/' in without_brackets:
        return DivisionButton(int(without_brackets[1:]))
    if '*' in without_brackets:
        return MultiplicationButton(int(without_brackets[1:]))
    return AppendButton(int(without_brackets))

def run_part1(path: str) -> int:
    with open(path) as f:
        buttons = [create_button(button) for button in f.readline().split(" ")]
    results = set()
    dfs(0, set(), results, 0, buttons)
    return sum(results)

def run_part2(path: str) -> int:
    with open(path) as f:
        buttons = [create_button(button) for button in f.readline().split(" ")]
    results = set()
    bfs(results, [(0, -1)], buttons)
    return sum(results)

def dfs(cur_val: int, seen: Set[Tuple[int, int]], results: Set[int], pushes: int, buttons: List[Button]) -> None:
    if pushes == 3:
        results.add(cur_val)
        return
    if (cur_val, pushes) in seen:
        return
    seen.add((cur_val, pushes))

    for button in buttons:
        dfs(button.push(cur_val), seen, results, pushes + 1, buttons)


def bfs(results: Set[int], queue: List[Tuple[int, int]], buttons: List[Button]) -> None:
    while queue:
        cur = queue[0]
        queue = queue[1:]
        val, old = cur
        if val == old or val in results or val > 9_999:
            continue
        results.add(val)
        for button in buttons:
            queue.append((button.push(val), val))
