class Solution:
    def climbStairs(self, n: int) -> int:
        # T(n) = T(n - 1) + T(n - 2)
        # T(3) = T(2) + T(1)
        # T(2) = T(1) + T(0)
        # T(1) = T(0) + T(-1)
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        return dp[n]