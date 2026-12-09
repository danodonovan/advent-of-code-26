from pathlib import Path
import sys

input = Path(sys.argv[1])
input_text = input.open("r").readlines()


def parse(line):
    target, rem = line.split(" is ", 1)
    rem = rem.strip()

    if rem.startswith("at"):
        rem = rem.strip(" at ")
        x, y = list(map(int, rem.split(",")))
        return {
            "target": target,
            "x": x,
            "y": y,
        }

    elif rem.startswith("between"):
        return {
            "target": target,
            "between": rem.strip("between ").split(" and ")
        }

    else:
        coords, from_ = rem.split(" from ")
        dx, dy = coords.split(",")
        return {
            "target": target,
            "from": from_,
            "dx": int(dx),
            "dy": int(dy)
        }


#for line in input_text:
#     print(line.strip())
#     res = parse(line)
#     print(res)


plines = {}
for line in input_text:
    pline = parse(line)
    target = pline.pop("target")
    plines[target] = pline


class Tree:
    def __init__(self, data):
        self.children = []
        self.data = data

    def __repr__(self):
        children = ", ".join(str(child) for child in self.children)
        return f"<Tree: {self.data}, [{children}]>"


def append_tree(tree):
    target = tree.data
    instruction = plines[target]
    if "between" in instruction:
        for next_target in instruction["between"]:
            tree.children.append(Tree(next_target))
    elif "from" in instruction:
        next_target = instruction["from"]
        tree.children.append(Tree(next_target))


target = "SHOVEL"
tree = Tree(target)
queue = [tree]

while len(queue) > 0:

    next_tree = queue.pop()
    append_tree(next_tree)

    for child in next_tree.children:
        queue.append(child)


known = {
    key: value
    for key, value in plines.items()
    if "x" and "y" in value
}

while True:
    for key, value in plines.items():
        if "x" in value and "y" in value:
            continue

        elif "from" in value:
            if value["from"] in known:
                from_value = known[value["from"]]
                known[key] = {
                    "x": from_value["x"] + value["dx"],
                    "y": from_value["y"] + value["dy"],
                }

        elif "between" in value:
            if set(value["between"]) <= set(known.keys()):
                bv_0, bv_1 = [known[v] for v in value["between"]]
                known[key] = {
                    "x": (bv_0["x"] + bv_1["x"]) / 2,
                    "y": (bv_0["y"] + bv_1["y"]) / 2,
                }

    if "SHOVEL" in known:
        shovel_value = known["SHOVEL"]
        if "x" in shovel_value and "y" in shovel_value:
            print(list(map(int, shovel_value.values())))
            break
