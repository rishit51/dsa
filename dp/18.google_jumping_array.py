def maximum_earnings(a: list[int], b: list[int]) -> int:
    """Return the maximum earnings over N days in two cities.

    Arrays a and b have equal length N and contain positive earnings.
    Start in either city. Each day, choose one action:
    - Work in your current city and collect that day's earnings.
    - Travel to the other city, earning 0 for the entire day.

    Travel takes one day; work in the destination can begin the next
    day. Finish in either city. Return only the maximum earnings,
    not the schedule. For no days, return 0.

    Example 1: [23, 4, 5, 101], [21, 1, 10, 100] -> 133.
    Both AAAA and ATBB are optimal schedules (T means travel).
    Example 2: [25, 10, 15, 10, 70], [5, 5, 50, 5, 30] -> 145,
    achieved by ATBTA.

    Implement your dynamic programming solution here.
    """

    n = len(a)

    if n==0:
        return 0

    dp = [[float('inf'),float('inf')] for _ in range(n)]

    dp[0][0] = a[0]
    dp[0][1] = b[0]


    for i in range(1,n):
        dp[i][0] = max(dp[i-1][0] + a[i],dp[i-1][1])
        dp[i][1] = max(dp[i-1][1] + b[i], dp[i-1][0])

    return max(dp[-1])

def maximum_earnings_three_cities(
    a: list[int], b: list[int], c: list[int]
) -> int:
    """Return the maximum earnings for the three-city follow-up.

    Use the same rules as maximum_earnings. Arrays have equal length
    and positive values. Start and finish in any city. Travel between
    any two different cities takes one full day with zero earnings.
    For no days, return 0.

    Implement your dynamic programming solution here.
    """

    n = len(a)
    
    if n==0:
        return 0

    dp = [[float('-inf'),float('-inf'),float('-inf')] for _ in range(n)]

    dp[0][0] = a[0]
    dp[0][1] = b[0]
    dp[0][2] = c[0]

    for i in range(1,n):
        dp[i][0] = max(dp[i-1][0] + a[i],dp[i-1][1],dp[i-1][2])
        dp[i][1] = max(dp[i-1][1] + b[i], dp[i-1][0],dp[i-1][2])
        dp[i][2] = max(dp[i-1][2] + c[i], dp[i-1][0],dp[i-1][1])

    return max(dp[-1])
    

# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    test_cases = [
        ("No days", [], [], 0),
        ("One day", [5], [9], 9),
        ("Example 1", [23, 4, 5, 101], [21, 1, 10, 100], 133),
        ("Example 2", [25, 10, 15, 10, 70], [5, 5, 50, 5, 30], 145),
        ("Stay in A", [10, 10, 10], [1, 1, 1], 30),
        ("Stay in B", [1, 1, 1], [10, 10, 10], 30),
        ("Switching consumes a whole day", [100, 1], [1, 100], 101),
        ("Travel between valuable days", [100, 1, 1], [1, 1, 100], 200),
        ("Equal earnings", [5, 5, 5], [5, 5, 5], 15),
    ]

    for name, a, b, expected in test_cases:
        actual = maximum_earnings(a, b)
        assert actual == expected, (
            f"{name}: a={a}, b={b}, expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")

    three_city_cases = [
        ("Three cities, no days", [], [], [], 0),
        ("Start in C", [2], [3], [9], 9),
        ("Stay in C", [1, 1, 1], [2, 2, 2], [10, 10, 10], 30),
        ("Travel from A to C", [100, 1, 1], [1, 1, 1], [1, 1, 100], 200),
        ("Visit all three cities", [100, 1, 1, 1, 1],
         [1, 1, 100, 1, 1], [1, 1, 1, 1, 100], 300),
    ]

    for name, a, b, c, expected in three_city_cases:
        actual = maximum_earnings_three_cities(a, b, c)
        assert actual == expected, (
            f"{name}: a={a}, b={b}, c={c}, "
            f"expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")
