class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # For each i, find t[j] > t[i] where j > i
        # Brute force is loop on i, scan all j > i for t[j] > t[i]
        # T: O(n^2)
        # S: O(n)
        # Sorting wouldnt help
        # Two pointer would still be O(n^2) worst case
        
        # if next > top of stack, then pop stack until next < top
        # t = [30,38,30,36,35,40,28]
        # i = [ 0, 1, 2, 3, 4, 5, 6]
        # s = [(40, 5), (28, 6)]
        # i = 5
        # r[i] = j - i
        # r = [ 1, 4, 1, 2, 1, 0, 0]

        stack = []
        n = len(temperatures)
        result = [0] * n

        for i in range(n):
            while stack and stack[-1][0] < temperatures[i]:
                old_i = stack[-1][1]
                result[old_i] = i - old_i
                stack.pop(-1)
            stack.append((temperatures[i], i))
        return result


