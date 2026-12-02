"""
Sophia Babayev, Section 10
Recursively returns the maximum nesting depth of a list.
"""

def how_deep(list_struct):
    depth = 1
    for sublist in list_struct:
        depth = max(depth, 1 + how_deep(sublist))
    return depth


if __name__ == "__main__":
    list_input = eval(input())
    print(how_deep(list_input))