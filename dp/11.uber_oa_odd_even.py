def count_journeys(a: list[int], b: list[int]) -> tuple[int, int]:
    """Return (even_ways, odd_ways) for journeys across the two arrays.

    Given two nonempty arrays of equal length N, start at index 1 in
    either array and finish at index N in either array. From index i,
    move to index i + 1 in the same array or the other array.
    Python indices run from 0 to N - 1.

    The journey sum includes every visited value, including the start
    and end. Different choices of arrays count as different journeys,
    even when the chosen values are equal. There are 2 ** N journeys.
    For N = 1, each array supplies one journey.

    Values satisfy -1000000000 <= a[i], b[i] <= 10000000000.
    Return exact counts; no modulo is specified.

    Implement your dynamic programming solution here.
    """
    n = len(a)
    dp_a=[[0,0] for i in range(n)] #ways to end up at a with either even or odd sum
    dp_b=[[0,0] for i in range(n)] #ways to end up at b with either even oor odd sum

    dp_a[0][0]=a[0]%2==0 #either first element is even or odd
    dp_a[0][1]=1-dp_a[0][0]

    dp_b[0][0]=b[0]%2==0
    dp_b[0][1]=1-dp_b[0][0]

    for i in range(1,n):
        if a[i]%2==0: #if element on a is even then previous sum must be even for even sums
            dp_a[i][0]=dp_a[i-1][0] + dp_b[i-1][0]
            dp_a[i][1]=dp_a[i-1][1] + dp_b[i-1][1]
        else:
            dp_a[i][0]=dp_a[i-1][1] + dp_b[i-1][1]
            dp_a[i][1]=dp_a[i-1][0] + dp_b[i-1][0]

        if b[i]%2==0:
            dp_b[i][0]=dp_a[i-1][0] + dp_b[i-1][0]
            dp_b[i][1]=dp_a[i-1][1] + dp_b[i-1][1]
        else:
            dp_b[i][0]=dp_a[i-1][1] + dp_b[i-1][1]
            dp_b[i][1]=dp_a[i-1][0] + dp_b[i-1][0]

    return (dp_a[n-1][0] + dp_b[n-1][0],dp_a[n-1][1] + dp_b[n-1][1])



# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    test_cases = [
        ("One index with different parities", [2], [3], (1, 1)),
        ("One index with two even values", [2], [4], (2, 0)),
        ("One index with two odd values", [1], [3], (0, 2)),
        ("All even values", [2, 4, 6], [8, 10, 12], (8, 0)),
        ("Two columns of odd values", [1, 3], [5, 7], (4, 0)),
        ("Three columns of odd values", [1, 3, 5], [7, 9, 11], (0, 8)),
        ("Switching arrays is allowed", [1, 2], [2, 1], (2, 2)),
        ("One column offers different parities", [2, 4, 6], [8, 5, 10], (4, 4)),
        ("Negative values", [-3, -2], [-4, -1], (2, 2)),
        ("Equal values still give distinct journeys", [0, 0, 0], [0, 0, 0], (8, 0)),
        ("Large values", [-1000000000, 10000000000], [9999999999, -999999999], (2, 2)),
    ]

    for name, a, b, expected in test_cases:
        actual = count_journeys(a, b)
        assert actual == expected, (
            f"{name}: a={a}, b={b}, expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")
