class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # DP
        # dp[i] = length of LIS ending at index i
        # dp[i] = 1 + max((dp[j]) for each j < i if nums[j] < nums[i])
        # Answer is dp[n - 1]
        # T: O(n^2)
        # S: O(n)
        # Test
        # Happy path
        # [9, 1, 4, 2, 3, 3, 7]
        # [1, 1, 1, 1, 1, 1, 1]
        # [1, 1, 2, 2, 3, 3, 4]
        # Edge case
        # [7, 7, 7]
        # [1, 1, 1]
        # Failing case
        # [1,3,6,7,9,4,10,5,6]
        # [1,2,3,4,5,3, 1,1,1]
        n = len(nums)
        dp = [1] * n
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], 1 + dp[j])
        return max(dp)