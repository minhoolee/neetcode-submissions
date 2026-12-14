from functools import cache
class Solution:
    @cache
    def climbStairs(self, n: int) -> int:
        # T(n) = T(n - 1) + T(n - 2)
        # T(3) = T(2) + T(1)
        # T(2) = T(1) + T(0)
        # T(1) = T(0) + T(-1)
        if n == 0:
            return 1
        if n < 0:
            return 0
        return self.climbStairs(n - 1) + self.climbStairs(n - 2)