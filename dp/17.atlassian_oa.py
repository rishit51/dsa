from typing import Tuple

def maximum_value(queries: list[tuple[str, int | None]]) -> int:
    """Return the largest integer obtainable starting from 1.

    There are B queries, where B = len(queries). Process them in their
    original order. You may perform or skip each query, at most once.
    Skipping every query is allowed.

    Queries are represented as (operator, operand):
    - ("+", x): add x.
    - ("-", x): subtract x.
    - ("*", x): multiply by x.
    - ("/", x): divide by nonzero x.
    - ("N", None): negate the current value.

    Operands are integers. Division is assumed to truncate toward zero:
    -3 / 2 becomes -1. This convention needs confirmation if the
    original question specifies a different division rule.

    Implement your dynamic programming solution here.
    """
    n=len(queries)

    if n==0:
        return 1

    dp = [[1,1] for _ in range(n)]

    def apply_operator(element:int, operator:Tuple[str,int | None])->int:
        operation , number = operator

        if operation == "+":
            return element + number
        elif operation == "-":
            return element - number
        elif operation == "*":
            return element*number
        elif operation=="/":
            return element//number
        else:
            return -element
        
    dp[0][0] = max(1,apply_operator(1,queries[0]))
    dp[0][1] = min(1,apply_operator(1,queries[0]))


    for i in range(1,n):
        dp[i][0]=max(apply_operator(dp[i-1][0],queries[i]),apply_operator(dp[i-1][1],queries[i]),dp[i-1][0],dp[i-1][1])
        dp[i][1]=min(apply_operator(dp[i-1][0],queries[i]),apply_operator(dp[i-1][1],queries[i]),dp[i-1][0],dp[i-1][1])


    return max(dp[-1])
# ==========================================
# TEST RUNNER
# ==========================================
if __name__ == "__main__":
    test_cases = [
        ("No queries", [], 1),
        ("Addition", [("+", 5)], 6),
        ("Skip a harmful subtraction", [("-", 5)], 1),
        ("Multiplication", [("*", 7)], 7),
        ("Skip division", [("/", 2)], 1),
        ("Skip negation", [("N", None)], 1),
        ("Negate a negative value", [("-", 5), ("N", None)], 4),
        ("Queries must remain in order", [("*", 3), ("+", 4)], 7),
        ("Skip a query in the middle", [("+", 5), ("-", 100), ("*", 3)], 18),
        ("A negative intermediate value can help", [("-", 10), ("*", -3)], 27),
        ("Division truncates toward zero", [("-", 4), ("/", -2)], 1),
        ("Negative operands", [("+", -5), ("-", -3)], 4),
        ("Multiplying by zero can help", [("-", 5), ("*", 0), ("+", 3)], 4),
        ("Repeated negation", [("N", None), ("+", 10), ("N", None)], 11),
    ]

    for name, queries, expected in test_cases:
        actual = maximum_value(queries)
        assert actual == expected, (
            f"{name}: queries={queries}, expected {expected}, got {actual}"
        )
        print(f"[PASS] {name}")
