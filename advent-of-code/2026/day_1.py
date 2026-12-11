from aoc_utils import aoc_utils


@aoc_utils.check_time
def part_1(input_: list[str]) -> int:
    res = 0
    ids = set(input_)
    ids_count = [(id_, input_.count(id_)) for id_ in ids]
    ids_count.sort(key=lambda x: -x[1])

    res = int(ids_count[0][0]) * int(ids_count[1][0]) * int(ids_count[2][0])
    
    return res


@aoc_utils.check_time
def part_2(input_: list[str]) -> int:
    res = 0
    ids = set(input_)
    ids_count = [(id_, input_.count(id_)) for id_ in ids]
    ids_count.sort(key=lambda x: x[1])

    res = int(ids_count[0][0]) * int(ids_count[1][0]) * int(ids_count[2][0])

    return res


if __name__ == "__main__":
    input_ = aoc_utils.open_input(day=1, year=2026, test=False)
    print(f"Part 1: {part_1(input_)}")
    print(f"Part 2: {part_2(input_)}")
