from collections import deque

from adventofcode.utils import aoc_utils, check_time
from scipy.optimize import linprog


@check_time
def part_1(input_: list[str]) -> int:
    res = 0

    def solve_line(target, buttons):
        states = deque()
        counts = deque()

        states.appendleft([False for _ in range(len(target))])
        counts.appendleft(1)

        while True:
            state = states.pop()
            count = counts.pop()

            for button in buttons:
                new_state = state[:]
                for idx in button:
                    new_state[idx] = not new_state[idx]

                if new_state == target:
                    return count

                states.appendleft(new_state)
                counts.appendleft(count + 1)

    for line in input_:
        target_str, *buttons_str, _ = line.split()

        target = [char == "#" for char in target_str[1:-1]]
        buttons = [tuple(map(int, b[1:-1].split(","))) for b in buttons_str]

        res += solve_line(target, buttons)
    return res


@check_time
def part_2(input_: list[str]) -> int:
    res = 0
    for line in input_:
        _, *buttons_str, target_str = line.split()

        target = list(map(int, target_str[1:-1].split(",")))
        buttons = [tuple(map(int, b[1:-1].split(","))) for b in buttons_str]

        obj = [1 for _ in range(len(buttons))]
        A_eq = [[0 for _ in range(len(buttons))] for _ in range(len(target))]
        b_eq = target
        for idx, button in enumerate(buttons):
            for b in button:
                A_eq[b][idx] = 1

        opt = linprog(c=obj, A_eq=A_eq, b_eq=b_eq, integrality=1)
        res += sum(opt.x)

    return res


if __name__ == "__main__":
    input_ = aoc_utils.open_input(day=10, test=False, as_list=True)
    # print(f"Part 1: {part_1(input_)}")
    print(f"Part 2: {part_2(input_)}")
