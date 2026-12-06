def minimum_cost(costs: list[int]) -> int:
    """Return the minimum cost to reach the last gallery or cross the array.

    Problem convention: positions are numbered from 1, so you start at
    position 1 (Python index 0). Include the starting position's cost.
    From position i, you may move to i + 2 or i - 1. Pay the cost of
    every position you land on, and visit each position at most once.
    Moving before position 1 is not allowed.

    Finish immediately upon reaching the last position or jumping past
    it. Jumping past the array adds no cost. Assume nonnegative integer
    costs. For an empty array, return 0; for one element, pay its cost.

    Example: [2, 5, 8] -> 10, via positions 1 -> 3.

    These conventions resolve the original prompt's indexing and
    boundary ambiguities.

    """
    n = len(costs)
    if n == 0:
        return 0
    if n == 1:
        return costs[0]

    # Positions are one-based. State 0 arrives forward (or starts at 1);
    # state 1 arrives backward, so position i + 1 has already been visited.
    dp = [[float("inf"), float("inf")] for _ in range(n + 1)]
    dp[1][0] = costs[0]

    for i in range(2, n + 1):
        # Jump from i - 2 to i after either kind of arrival.
        dp[i][0] = min(dp[i - 2]) + costs[i - 1]

        if i + 1 < n:
            # Detour: i - 1 -> i + 1 -> i. State 1 at i - 1 would
            # revisit i, and landing at n would end the journey.
            dp[i][1] = dp[i - 1][0] + costs[i] + costs[i - 1]

    # Reach n, or jump past n from n - 1.
    return int(min(dp[n][0], min(dp[n - 1])))


# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    test_cases = [
        ("Empty array", [], 0),
        ("Already at the last position", [7], 7),
        ("Jump past the last position", [4, 100], 4),
        ("Example from the prompt", [2, 5, 8], 10),
        ("Skip expensive positions", [1, 100, 2, 100, 3], 6),
        ("Cross without paying the final cost", [1, 100, 2, 100], 3),
        ("Backward jump avoids an expensive position", [1, 1, 1, 1, 100], 4),
        ("Reach the end after changing parity", [1, 1, 1, 1, 100, 1], 5),
        ("All zero costs", [0, 0, 0, 0, 0], 0),
        ("Equal costs, odd length", [3, 3, 3, 3, 3], 9),
        ("Equal costs, even length", [3, 3, 3, 3, 3, 3], 9),
        ("Free backward detour", [2, 0, 0, 0, 50], 2),
    ]

    for name, costs, expected in test_cases:
        actual = minimum_cost(costs)
        assert actual == expected, (
            f"{name}: costs={costs}, expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")
