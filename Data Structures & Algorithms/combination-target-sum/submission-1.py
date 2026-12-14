class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # Backtracking
        # O(2^n)
        # O(t)
        # Don't need to sort nums because they're guaranteed positive
        # Iterate through list of nums
        # Add num, if sum is > target, return early
        # If sum == target, add list to set, return early
        # If sum < target, make call with [comb, num], i then [comb], i + 1
        # Recursive function should have comb list and index i

        # nums = [2,5,6,9]
        # target = 9
        # combs = {}
        # comb = [2, 2, 5]
        # i = 1
        # remainder = 0

        combs = []
        def helper(comb, i, total):
            if total > target or i >= len(nums):
                return
            if total == target:
                combs.append(comb.copy())
                return
            num = nums[i]
            comb.append(num)
            helper(comb, i, total + num)
            comb.pop()
            helper(comb, i + 1, total)
        
        helper([], 0, 0)
        return combs