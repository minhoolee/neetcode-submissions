class Solution:
    def climbStairs(self, n: int, cache = {}) -> int:
        # T(n) = T(n - 1) + T(n - 2)
        # T(3) = T(2) + T(1)
        # T(2) = T(1) + T(0)
        # T(1) = T(0) + T(-1)
        if n in cache:
            return cache[n]
        if n == 0:
            return 1
        if n < 0:
            return 0
        cache[n] = self.climbStairs(n - 1, cache) + self.climbStairs(n - 2, cache)
        return cache[n]