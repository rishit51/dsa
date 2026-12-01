def count_journeys(values: list[int]) -> tuple[int, int]:
    """Return (odd_ways, even_ways) for journeys from the first to last index.

    Given a nonempty array of length N, start at index 1 and end at
    index N (indices 0 and N - 1 in Python). Each forward jump must
    have size 1 or 2, and must stay within the array.

    A journey's sum includes the values at every visited index,
    including the start and end. Count distinct sequences of visited
    indices whose sums are odd and even, respectively. For N = 1,
    there is one journey whose sum is values[0].

    Implement your dynamic programming solution here.
    """
    n = len(values)
    
    dp = [[0]*2 for _ in range(len(values))]

    dp[0][0] = values[0] % 2 # No. of ways to reach n with sum odd
    
    dp[0][1] = 1 - values[0] % 2 # No. of ways to reach with sum even

    for i in range(1,min(n,2)):
        if values[i]%2 == 0:
            dp[i][0] = dp[i-1][0]
            dp[i][1] = dp[i-1][1]
        else:
            dp[i][0] = dp[i-1][1]
            dp[i][1] = dp[i-1][0]

    for i in range(2,n):
        if values[i]%2 == 0:
            dp[i][0] = dp[i-1][0] + dp[i-2][0]
            dp[i][1] = dp[i-1][1] + dp[i-2][1]
        else:
            dp[i][0] = dp[i-1][1] + dp[i-2][1]
            dp[i][1] = dp[i-1][0] + dp[i-2][0]


    return (dp[-1][0],dp[-1][1])


# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    test_cases = [
        ("Single odd value", [5], (1, 0)),
        ("Single even value", [4], (0, 1)),
        ("Two indices with an odd sum", [5, 4], (1, 0)),
        ("Two indices with an even sum", [3, 5], (0, 1)),
        ("Given example", [5, 4, 2, 6], (3, 0)),
        ("Skipping an odd value changes parity", [2, 3, 4], (1, 1)),
        ("All even values", [2, 4, 6, 8], (0, 3)),
        ("All odd values", [1, 1, 1, 1], (2, 1)),
        ("Five indices with mixed parity", [1, 2, 3, 4, 5], (4, 1)),
        ("Zero values", [0, 0, 0], (0, 2)),
    ]

    for name, values, expected in test_cases:
        actual = count_journeys(values)
        assert actual == expected, (
            f"{name}: values={values}, expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")
