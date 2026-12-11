from adventofcode.utils import aoc_utils, check_time


def preproc_shape(shape_str: list[str]) -> list[list[int]]:
    shape = []
    for line in shape_str:
        line = line.replace("#", "1").replace(".", "0")
        shape.append(list(map(int, list(line))))
    return shape


def preproc_input(input_: str):
    *shapes_str, regions_str = input_.split("\n\n")

    shapes = {
        shape_str[0]: preproc_shape(shape_str.split("\n")[1:])
        for shape_str in shapes_str
    }
    regions = regions_str.split("\n")

    return shapes, regions


def get_shape_rotations(shape: list[list[int]]) -> list[list[list[int]]]:
    rotation_matrix = [[(y, x) for y in [2, 1, 0]] for x in range(3)]

    def rotate_right(shape):
        res = [[shape[x][y] for (x, y) in row] for row in rotation_matrix]
        return res

    rotations = [shape]
    for _ in range(3):
        rotations.append(rotate_right(rotations[-1]))
    return rotations


def check_region_area(region_size, shapes_idx, shapes) -> bool:
    needed_area = 0
    for shape_idx, shape_count in enumerate(shapes_idx):
        shape = shapes[str(shape_idx)]
        needed_area += int(shape_count) * sum(sum(line) for line in shape)

    return needed_area <= region_size[0] * region_size[1]


@check_time
def part_1(input_: str) -> int:
    res = 0
    shapes, regions = preproc_input(input_)

    shapes_rotations = {
        idx: get_shape_rotations(rotation) for idx, rotation in shapes.items()
    }

    regions_to_check = []
    for region in regions:
        region_size, region_pres = region.split(":")
        (w, h) = map(int, region_size.split("x"))
        region_pres = region_pres.strip().split()

        if not check_region_area((w, h), region_pres, shapes):
            # don't even check the region if there is less available space
            # than required total present area
            continue

        regions_to_check.append([(w, h), region_pres])

    regions_to_check.sort(key=lambda x: x[0][0] * x[0][1])
    print(f"{regions_to_check=}")

    return res


if __name__ == "__main__":
    input_ = aoc_utils.open_input(day=12, test=True, as_list=False)
    print(f"Part 1: {part_1(input_)}")
