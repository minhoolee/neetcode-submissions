class Solution:
    def bounded_rob(self, nums, l, r):
        # dp[i] represents max sum to rob in [i, r]
        # dp[i] = max(nums[i] + dp[i + 2], dp[i + 1])
        # Return dp[l] = max to rob [l, r]
        n = len(nums)
        prev2 = 0 # i + 2
        prev1 = 0 # i + 1
        for i in range(r, l - 1, -1):
            curr = max(nums[i] + prev2, prev1)
            prev2 = prev1
            prev1 = curr
        return prev1

    def rob(self, nums: List[int]) -> int:
        # Return max(helper(nums, 0, n - 2), helper(nums, 1, n - 1)
        # T: O(n)
        # S: O(n) can be solved O(1)
        # [3, 4, 3]
        # l = 0, r = 1
        # [4, 4, 0, 0, 0]
        # l = 1, r = 2
        # [0, 4, 3, 0, 0]
        # Return max(4, 4)

        n = len(nums)
        if n == 1:
            return nums[0]
        return max(self.bounded_rob(nums, 0, n - 2), self.bounded_rob(nums, 1, n - 1))