from pathlib import Path
import sys

input_file = Path(sys.argv[1])

# read maps into list of lists
maps = []
map_text = input_file.read_text()
new_map = []
for line in map_text.splitlines():
    if line:
        new_map.append(list(line))
    else:
        maps.append(new_map)
        new_map = []


def print_map(map_):
    print("\n".join(map(str, map_)))


def n_squares_rotate(x, y, map_):
    count = 0
    side_size = len(map_)

    # increase square edge sizes AND cycle rotate squares each increase
    for step in range(1, abs(max(x, y) - side_size)):
        for rot in range(step):

            x1, y1 = x + rot, y
            x2, y2 = x + step, y + rot
            x3, y3 = (x + step) - rot, y + step
            x4, y4 = x, (y + step) - rot

            if any([x < 0 for x in (x1, x2, x3, x4)]) or \
                any([y < 0 for y in (y1, y2, y3, y4)]):
                continue

            top_left = map_[y1][x1]
            top_right = map_[y2][x2]
            bottom_right = map_[y3][x3]
            bottom_left = map_[y4][x4]

            if False:
                print(f"x {x}, y, {y}, step {step}, rot {rot}, side_size {side_size}")
                print(x1, y1, top_left)
                print(x2, y2, top_right)
                print(x3, y3, bottom_right)
                print(x4, y4, bottom_left)
                print("")

            if set((top_left, top_right, bottom_left, bottom_right)) == {"#"}:
                count += 1

    return count


for map_ in maps:
    print("")
    print_map(map_)

    square_count = 0
    for i in range(len(map_)):
        for j in range(len(map_)):
            square_count += n_squares_rotate(i, j, map_)
    print(f"Found {square_count} squares")
