"""
Sophia Babayev, Section 10
Recursively computes the nth Jacobsthal number.
"""

def jacobsthal(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return jacobsthal(n - 1) + 2 * jacobsthal(n - 2)


if __name__ == "__main__":
    print(jacobsthal(int(input())))

