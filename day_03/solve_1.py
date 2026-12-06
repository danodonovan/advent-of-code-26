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


def n_squares(x, y, map_):
    count = 0
    side_size = len(map_)

    for step in range(1, abs(max(x, y) - side_size)):
        top_left = map_[y][x]
        top_right = map_[y][x + step]
        bottom_left = map_[y + step][x]
        bottom_right = map_[y + step][x + step]

        if set((top_left, top_right, bottom_left, bottom_right)) == {"#"}:
            count += 1

    return count

for map_ in maps:
    print("")
    print_map(map_)

    square_count = 0
    for i in range(len(map_)):
        for j in range(len(map_)):
            square_count += n_squares(i, j, map_)
    print(f"Found {square_count} squares")
