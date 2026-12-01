def minimum_steps(n: int) -> int:
    """Return the minimum number of steps needed to reduce n to 1.

    Given a positive integer N, perform one operation per step:
    - Subtract 1.
    - Divide by 2, only when the current number is divisible by 2.
    - Divide by 3, only when the current number is divisible by 3.

    Stop at 1. If n is already 1, return 0.

    Implement your dynamic programming solution here.
    """
    dp = [0] * (n+1)

    if n==1:
        return 0

    dp[2]=1 # needs one step from 1

    for i in range(3,n+1):
        dp[i] = dp[i-1] + 1 #either it comes from last step

        if i%2 == 0: #or it comes from //2
            dp[i] = min(dp[i], dp[i//2] + 1)

        if i%3 == 0: #or from //3
            dp[i] = min(dp[i],dp[i//3] + 1)


    return dp[n]

# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    test_cases = [
        ("Already at 1", 1, 0),
        ("Divide by 2", 2, 1),
        ("Divide by 3", 3, 1),
        ("Two divisions by 2", 4, 2),
        ("Subtract before dividing", 5, 3),
        ("Choose between two divisors", 6, 2),
        ("Repeated division by 3", 27, 3),
        ("Subtraction beats immediate division", 10, 3),
        ("Power of 2", 16, 4),
        ("Subtract then divide repeatedly", 28, 4),
        ("Larger input", 100, 7),
    ]

    for name, n, expected in test_cases:
        actual = minimum_steps(n)
        assert actual == expected, (
            f"{name}: n={n}, expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")
