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
# edges = [node for node, count in degree.items() if count == 3]
# print("Edge nodes:", edges)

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

corner_distances = {
    corner: node_distances(corner, connections)
    for corner in corners
}

def find_equidistant_nodes(corner_distances):
    equidistant_nodes = {}
    for corner, distances in corner_distances.items():
        for node, distance in distances.items():
            if node not in equidistant_nodes:
                equidistant_nodes[node] = []
            equidistant_nodes[node].append((corner, distance))

    for node, _corners in equidistant_nodes.items():
        distances = set([distance for _, distance in _corners])
        if len(distances) == 1:
            print(f"Node {node} is equidistant from corners: {_corners}")


find_equidistant_nodes(corner_distances)
