"""
Sophia Babayev, Section 10
Resolve path components recursively, ensuring each destination is a directory.
"""


def linux_paths(tree, current_path, check_path):
    def resolve(parts, index, path):
        if index == len(parts):
            return path

        part = parts[index]
        if part == "" or part == ".":
            return resolve(parts, index + 1, path)
        if part == "..":
            parent = path.rpartition("/")[0]
            return resolve(parts, index + 1, parent)

        next_path = f"{path}/{part}" if path else part
        if next_path not in tree:
            return None
        return resolve(parts, index + 1, next_path)

    start = resolve(current_path.split("/"), 0, "")
    if start is None:
        return False

    base = "" if check_path.startswith("/") else start
    destination = resolve(check_path.split("/"), 0, base)
    return destination is not None


if __name__ == "__main__":
    graph = {}
    entry = input()
    while entry != "stop":
        values = entry.split()
        graph[values[0]] = values[1:]
        entry = input()

    start = input()
    cd = input()
    if linux_paths(graph, start, cd):
        print("valid!")
    else:
        print("error!")

