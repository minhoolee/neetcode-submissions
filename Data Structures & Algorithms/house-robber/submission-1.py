class Solution:
    def rob(self, nums: List[int]) -> int:
        # dp[i] = max(nums[i] + dp[i + 2], dp[i + 1])
        # T: O(n)
        # S: O(1)
        # [2, 9, 8, 3, 6]
        # max_rob_skip = 14
        # max_rob_curr = 16
        # 

        n = len(nums)
        max_rob_skip = 0
        max_rob_curr = 0

        # i in [n - 1, 0]
        for i in range(n - 1, -1, -1):
            tmp = max_rob_curr
            max_rob_curr = max(nums[i] + max_rob_skip, max_rob_curr)
            max_rob_skip = tmp
        
        return max_rob_curr