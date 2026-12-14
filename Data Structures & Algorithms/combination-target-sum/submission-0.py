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

        combs = set()
        def helper(comb, i, remainder):
            if remainder < 0 or i >= len(nums):
                return
            if remainder == 0:
                combs.add(tuple(comb))
            num = nums[i]
            helper(comb + [num], i, remainder - num)
            helper(comb, i + 1, remainder)
        
        helper([], 0, target)
        return [list(comb) for comb in combs]