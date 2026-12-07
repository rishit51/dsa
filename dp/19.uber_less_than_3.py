def maximum_sum(b: list[int], c: list[int]) -> int:
    """Return the maximum sum with no three consecutive picks from one array.

    Given arrays b and c of equal length N, pick exactly one value at
    every index: either b[i] or c[i]. Process indices in order. You may
    pick from the same array at most twice consecutively; a run of
    three or more picks from the same array is forbidden.

    Constraints: 1 <= N <= 100000 and
    1 <= b[i], c[i] <= 10000000000.
    Return the maximum total sum, not the selected sequence.

    Example: b = [5, 3, 4], c = [10, 10, 10] -> 25,
    obtained by choosing B, C, C.

    Implement your dynamic programming solution here.
    """
    n =  len(b)

    if n == 0:
        return 0
    
    dp = [[0] * 2 for _ in range(n+1)]

    dp[1][0] = c[0]
    dp[1][1] = b[0]

    for i in range(2,n+1):
        dp[i][0] = max(dp[i-2][1] + c[i-1] + c[i-2], dp[i-1][1] + c[i-1])
        dp[i][1] = max(dp[i-2][0] + b[i-1] + b[i-2], dp[i-1][0] + b[i-1])

    return max(dp[n])



# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    test_cases = [
        ("One index", [5], [10], 10),
        ("Two consecutive picks are allowed", [1, 1], [10, 10], 20),
        ("Given example", [5, 3, 4], [10, 10, 10], 25),
        ("Three B picks are forbidden", [10, 10, 10], [5, 3, 4], 25),
        ("Switching resets the consecutive count", [10, 1, 10, 1], [1, 10, 1, 10], 40),
        ("Equal values", [5, 5, 5, 5], [5, 5, 5, 5], 20),
        ("Break a run at the cheapest index", [10, 10, 10, 10, 10], [1, 1, 9, 1, 1], 49),
        ("Six indices require two breaks", [10] * 6, [1] * 6, 42),
        ("Must pick at every index", [1, 1, 1], [1, 1, 1], 3),
        ("Large values", [10000000000] * 3, [1] * 3, 20000000001),
        ("Maximum length", [1] * 100000, [1] * 100000, 100000),
    ]

    for name, b, c, expected in test_cases:
        actual = maximum_sum(b, c)
        assert actual == expected, (
            f"{name}: N={len(b)}, expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")
