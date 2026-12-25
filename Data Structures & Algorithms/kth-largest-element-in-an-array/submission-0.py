class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        """
        Naive solution is sort descending then return nums[k]
        T: O(nlogn)
        S: O(n)

        Heapify and pop k elements
        T:O(n + klogn)
        S:O(n)
        """
        heapq.heapify(nums)
        largest = heapq.nlargest(k, nums)
        return largest[k - 1]