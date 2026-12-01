def maximum_haul(values: list[int]) -> int:
    """Return the maximum sum obtainable without robbing adjacent galleries.

    Each integer is the value of a painting in a row of galleries.
    Values may be positive, zero, or negative. Robbing two adjacent
    galleries triggers the alarm, so no two selected indices may
    differ by 1. The first and last galleries are not adjacent unless
    they are next to each other in the row.

    You may skip all galleries. Return 0 for an empty array or when
    no selection gives a positive total.

    Implement your dynamic programming solution here.
    """
    n = len(values)
    if n==0:
        return 0
    dp= values[:]
    dp[0] = max(0,values[0])
    if n==1:
        return dp[0]
    dp[1] = max(dp[0],values[1])

    for i in range(2,n):
        dp[i] = max(dp[i-1],dp[i-2]+values[i])
    
    return dp[n-1]

# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    test_cases = [
        ("No galleries", [], 0),
        ("One valuable painting", [7], 7),
        ("One negative value", [-5], 0),
        ("Two adjacent galleries", [4, 9], 9),
        ("Skip the middle gallery", [5, 1, 5], 10),
        ("The middle gallery can be better", [2, 10, 2], 10),
        ("Classic example", [2, 7, 9, 3, 1], 12),
        ("All negative values", [-4, -2, -7], 0),
        ("Negative values between paintings", [5, -10, 6, -2, 4], 15),
        ("Zero values", [0, 0, 0], 0),
        ("First and last can both be robbed", [10, 1, 1, 10], 20),
        ("Best selection need not alternate", [5, 1, 1, 5, 1, 1, 5], 15),
    ]

    for name, values, expected in test_cases:
        actual = maximum_haul(values)
        assert actual == expected, (
            f"{name}: values={values}, expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")
