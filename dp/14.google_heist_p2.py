def maximum_haul(values: list[int], k: int) -> int | None:
    """Return the maximum haul from exactly k non-adjacent galleries.

    Each integer is the value of a painting in a row of galleries.
    Values may be positive, zero, or negative. Select exactly k indices,
    with no two selected indices differing by 1. This is a straight
    row, not a circle.

    Assume k is a nonnegative integer. Return 0 when k is 0, including
    for an empty array. Return None if selecting exactly k galleries
    is impossible. A valid answer may be negative: you must select
    exactly k galleries even when doing so loses money.
    No separate bonus amount is included in the sum.

    Implement your dynamic programming solution here.
    """
    n = len(values)
    if k == 0:
        return 0
    if k > (n + 1) // 2:
        return None

    impossible = float("-inf")
    dp = [[impossible] * (k + 1) for _ in range(n + 1)]

    for i in range(n + 1):
        dp[i][0] = 0

    for i in range(1, n + 1):
        for j in range(1, k + 1):
            skip = dp[i - 1][j]
            take = dp[max(0, i - 2)][j - 1] + values[i - 1]
            dp[i][j] = max(skip, take)

    return None if dp[n][k] == impossible else int(dp[n][k])
        


# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    test_cases = [
        ("Empty row, no picks", [], 0, 0),
        ("Empty row, one pick", [], 1, None),
        ("Skip every gallery", [5, -2, 8], 0, 0),
        ("One valuable painting", [7], 1, 7),
        ("Must take a negative painting", [-5], 1, -5),
        ("Choose the best single gallery", [2, 10, 3], 1, 10),
        ("Two adjacent galleries cannot both be taken", [4, 9], 2, None),
        ("Exactly two forces both ends", [2, 100, 3], 2, 5),
        ("Classic example with two picks", [2, 7, 9, 3, 1], 2, 11),
        ("Classic example with three picks", [2, 7, 9, 3, 1], 3, 12),
        ("Too many picks", [2, 7, 9, 3, 1], 4, None),
        ("All negative values", [-4, -2, -7, -1], 2, -3),
        ("Negative value needed to reach k", [5, -10, -2, -10, 4], 3, 7),
        ("First and last can both be taken", [10, 1, 1, 10], 2, 20),
        ("Zero is a valid result", [0, 0, 0], 2, 0),
        ("Best picks need not alternate", [5, 1, 1, 5, 1, 1, 5], 3, 15),
    ]

    for name, values, k, expected in test_cases:
        actual = maximum_haul(values, k)
        assert actual == expected, (
            f"{name}: values={values}, k={k}, "
            f"expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")
