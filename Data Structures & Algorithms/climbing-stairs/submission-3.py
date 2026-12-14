class Solution:
    def climbStairs(self, n: int) -> int:
        # T(n) = T(n - 1) + T(n - 2)
        # T(3) = T(2) + T(1)
        # T(2) = T(1) + T(0)
        # T(1) = T(0) + T(-1)
        x = 1
        y = 1
        for i in range(2, n + 1):
            temp = x
            x = x + y
            y = temp
        return x