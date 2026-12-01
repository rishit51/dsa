def minimum_reduction_cost(n: int, y: int, x: int, z: int, b: int) -> int:
    """Return the minimum cost in dollars to reduce n to 1.

    Given 1 <= n <= 100000 and nonnegative operation costs:
    - Subtract 1 for y dollars.
    - Divide by 7 for x dollars, only when divisible by 7.
    - Divide by 3 for z dollars, only when divisible by 3.
    - Divide by 5 for b dollars, only when divisible by 5.

    Stop at 1. If n is already 1, the total cost is 0.

    Implement your dynamic programming solution here.
    """

    dp = [0] * (n+1)

    for i in range(2,min(n+1,3)):
        dp[i] = dp[i-1] + y

    for i in range(3,min(n+1,5)):
        dp[i] = dp[i-1] + y

        if i%3 == 0:
            dp[i] = min(dp[i], dp[i//3] + z)

    for i in range(5,min(n+1,7)):
        dp[i] = dp[i-1] + y
        
        if i%3 == 0:
            dp[i] = min(dp[i], dp[i//3] + z)

        if i%5 == 0:
            dp[i] = min(dp[i],dp[i//5] + b)
    

    for i in range(7,n+1):
        dp[i] = dp[i-1] + y
                
        if i%3 == 0:
            dp[i] = min(dp[i], dp[i//3] + z)

        if i%5 == 0:
            dp[i] = min(dp[i],dp[i//5] + b)

        if i%7 == 0:
            dp[i] = min(dp[i],dp[i//7] + x)

    return dp[n]

# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    # Each case contains: name, n, y, x, z, b, expected.
    test_cases = [
        ("Already at 1", 1, 2, 3, 4, 5, 0),
        ("Only subtraction is possible", 2, 4, 1, 1, 1, 4),
        ("Divide by 7", 7, 10, 2, 20, 20, 2),
        ("Divide by 3", 3, 10, 20, 2, 20, 2),
        ("Divide by 5", 5, 10, 20, 20, 2, 2),
        ("Subtraction can beat division", 7, 1, 100, 100, 100, 6),
        ("Subtract before dividing", 8, 1, 2, 100, 100, 3),
        ("Combine different divisions", 105, 100, 2, 3, 4, 9),
        ("Repeated division", 49, 10, 3, 100, 100, 6),
        ("Free subtraction", 20, 0, 5, 5, 5, 0),
        ("Maximum n with expensive divisions", 100000, 1, 1000000, 1000000, 1000000, 99999),
    ]

    for name, n, y, x, z, b, expected in test_cases:
        actual = minimum_reduction_cost(n, y, x, z, b)
        assert actual == expected, (
            f"{name}: n={n}, y={y}, x={x}, z={z}, b={b}, "
            f"expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")
