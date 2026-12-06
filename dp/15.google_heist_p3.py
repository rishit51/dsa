def maximum_net_profit(values: list[int], k: int, penalty: int) -> int | None:
    """Return the maximum net profit from robbing exactly k galleries.

    Galleries form a straight row, not a circle. Adjacency is allowed,
    but each pair of robbed indices differing by 1 costs `penalty`.
    A run of three robbed galleries incurs two penalties.

    Net profit = sum of robbed values - penalty * adjacent robbed pairs.

    Values may be positive, zero, or negative. Assume k and penalty are
    nonnegative integers. Choose exactly k galleries even if the best
    profit is negative. Return 0 when k is 0, including for an empty
    row. Return None if choosing exactly k galleries is impossible.

    Implement your dynamic programming solution here.
    """
    n= len(values)
    if k==0:
        return 0

    if k > n:
        return None

    dp = [[float('-inf')] * (k+1) for _ in range(n+1)]

    for i in range(n+1):
        dp[i][0] = 0

    for i in range(1,n+1):
        for j in range(1,k+1):
            not_take = dp[i-1][j]
            take_adj = dp[i-1][j-1] - penalty + values[i-1]
            take = dp[max(0,i-2)][j-1] + values[i-1]
            dp[i][j] = max(not_take,take_adj,take)

    return int(dp[n][k]) if dp[n][k]!=float('-inf') else None

# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    test_cases = [
        ("Empty row, no picks", [], 0, 3, 0),
        ("Empty row, one pick", [], 1, 3, None),
        ("Skip every gallery", [5, -2, 8], 0, 4, 0),
        ("One valuable painting", [7], 1, 100, 7),
        ("Must take a negative painting", [-5], 1, 3, -5),
        ("Choose the best single gallery", [2, 10, 3], 1, 100, 10),
        ("Adjacent pair pays once", [4, 9], 2, 3, 10),
        ("Three in a row pay twice", [4, 9, 6], 3, 3, 13),
        ("Low penalty favors adjacency", [10, 9, 1], 2, 2, 17),
        ("High penalty favors separated picks", [10, 9, 1], 2, 20, 11),
        ("Zero penalty chooses largest values", [2, 10, 9, 3], 2, 0, 19),
        ("Exactly k even with a large penalty", [5, 6], 2, 20, -9),
        ("Too many picks", [2, 7, 9], 4, 1, None),
        ("All negative values", [-4, -2, -7, -1], 2, 3, -3),
        ("First and last are not adjacent", [10, 1, 1, 10], 2, 100, 20),
        ("Zero is a valid profit", [0, 0, 0], 2, 5, 0),
        ("All galleries selected", [5, -2, 8, 4], 4, 2, 9),
        ("Two separate adjacent pairs", [10, 10, -100, 10, 10], 4, 3, 34),
        ("Mix adjacent and separated picks", [8, 7, -20, 9], 3, 2, 22),
    ]

    for name, values, k, penalty, expected in test_cases:
        actual = maximum_net_profit(values, k, penalty)
        assert actual == expected, (
            f"{name}: values={values}, k={k}, penalty={penalty}, "
            f"expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")
