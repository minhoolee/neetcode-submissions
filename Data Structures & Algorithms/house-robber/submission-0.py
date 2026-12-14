class Solution:
    def rob(self, nums: List[int]) -> int:
        # dp[i] = max(nums[i] + dp[i + 2], dp[i + 1])
        # T: O(n)
        # S: O(n)
        # [2, 9, 8, 3, 6]
        # [16, 15, 14, 6, 6, 0, 0]
        # 

        n = len(nums)
        dp = [0] * (n + 2)
        dp[n] = dp[n + 1] = 0

        # i in [n - 1, 0]
        for i in range(n - 1, -1, -1):
            dp[i] = max(nums[i] + dp[i + 2], dp[i + 1])
        
        return dp[0]