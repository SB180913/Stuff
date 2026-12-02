"""
Sophia Babayev, Section 10
Search recursively, tracking visited places to avoid getting stuck in cycles.
"""


def grit_grub(graph, node, goal, visited=None):
    if visited is None:
        visited = []

    if node == goal:
        return True
    if node in visited:
        return False

    visited.append(node)
    for neighbor in graph[node]:
        if grit_grub(graph, neighbor, goal, visited):
            return True
    return False


if __name__ == "__main__":
    graph = {}
    entry = input()
    while entry != "stop":
        values = entry.split()
        graph[values[0]] = values[1:]
        entry = input()

    start = input()
    goal = input()
    found = grit_grub(graph, start, goal)
    if found:
        print("grub found!")
    else:
        print("no path :(")

