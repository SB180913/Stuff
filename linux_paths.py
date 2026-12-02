"""
Sophia Babayev, Section 10
Resolve path components recursively, ensuring each destination is a directory.
"""


def linux_paths(tree, current_path, check_path):
    roots = [directory for directory in tree if "/" not in directory]

    def resolve(parts, path):
        if not parts:
            return path

        part = parts[0]
        if part in ("", "."):
            return resolve(parts[1:], path)
        if part == "..":
            return resolve(parts[1:], path.rpartition("/")[0])

        children = tree[path] if path in tree else roots if not path else []
        if part not in children:
            return None
        next_path = f"{path}/{part}" if path else part
        return resolve(parts[1:], next_path)

    start = resolve(current_path.split("/"), "")
    if start is None:
        return False

    command = check_path.split(maxsplit=1)
    if command and command[0] == "cd":
        check_path = command[1] if len(command) > 1 else "."

    base = "" if check_path.startswith("/") else start
    return resolve(check_path.split("/"), base) is not None


if __name__ == "__main__":
    graph = {}
    entry = input()
    while entry != "stop":
        values = entry.split()
        graph[values[0]] = values[1:]
        entry = input()

    start = input()
    cd = input()
    print("valid!" if linux_paths(graph, start, cd) else "error!")

