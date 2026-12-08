from collections import Counter
from pathlib import Path
import sys

input_file = Path(sys.argv[1])
input = input_file.read_text().strip().splitlines()

print(input)

def split_connection(connection):
    head, tails = connection.split("-")
    yield head, tails.split(",")


connections = [
    (int(head), int(tail))
    for connection in input
    for head, tails in split_connection(connection)
    for tail in tails
]

degree = Counter([node for edge in connections for node in edge])

corners = [node for node, count in degree.items() if count == 2]
print("Corner nodes:", corners)

def node_distances(node, connections):
    distances = {}
    visited = set()
    queue = [(node, 0)]

    while queue:
        current_node, distance = queue.pop(0)
        if current_node in visited:
            continue
        visited.add(current_node)
        distances[current_node] = distance

        for edge in connections:
            if current_node in edge:
                neighbor = edge[1] if edge[0] == current_node else edge[0]
                if neighbor not in visited:
                    queue.append((neighbor, distance + 1))

    return distances

origin = corners[0]
from_origin = node_distances(origin, connections)
side = min(from_origin[c] for c in corners if c != origin)
x_corner = next(c for c in corners if from_origin[c] == side)
from_x_corner = node_distances(x_corner, connections)

coords = {
    node: ((from_origin[node] - from_x_corner[node] + side) // 2,
           (from_origin[node] + from_x_corner[node] - side) // 2)
    for node in degree
}

targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

orientations = [
    lambda x, y: (x, y), lambda x, y: (-x, y), lambda x, y: (x, -y), lambda x, y: (-x, -y),
    lambda x, y: (y, x), lambda x, y: (-y, x), lambda x, y: (y, -x), lambda x, y: (-y, -x),
]

for orient in orientations:
    ox, oy = orient(*coords[1])
    dx, dy = targets[1][0] - ox, targets[1][1] - oy
    place = lambda node: (orient(*coords[node])[0] + dx, orient(*coords[node])[1] + dy)
    if all(place(node) == target for node, target in targets.items()):
        print("Light 2026 is at", place(2026))
