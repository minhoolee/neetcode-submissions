class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # Backtracking
        # T: O(n^(t / m)), t = target, m = min(nums), n = len(nums)
        # S: O(t / m), recursion tree depth
        # Tests
        # [2, 5, 6, 9]
        # target = 9
        # expected = [[2, 2, 5], [9]]
        # path = []
        # start = 0
        # target = 9
        # res = [[2, 2, 5], [9]]
        res = []
        n = len(nums)

        def backtrack(start, target, path):
            if target == 0:
                res.append(path.copy())
            if target < 0:
                return
            for i in range(start, n):
                num = nums[i]
                path.append(num)
                backtrack(i, target - num, path)
                path.pop(-1)
        backtrack(0, target, [])
        return res