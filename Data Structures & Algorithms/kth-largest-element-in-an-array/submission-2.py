class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        """
        Naive solution is sort descending then return nums[k]
        T: O(nlogn)
        S: O(n)

        Max heap: heapify and pop k elements
        T: O(n + klogn)
        S: O(n)
        
        heapq.heapify_max(nums)
        for _ in range(k - 1):
            heapq.heappop_max(nums)
        return nums[0]

        Min heap: size k, root is kth largest
        T: O(nlogk)
        S: O(k)

        Testing:
        nums = [2, 3, 1, 5, 4], k = 2
        heap = [5, 3, 4, 1, 2]
        heap = [4, 3, 1, 2]
        """
        heap = []
        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:
                heapq.heappop(heap)
        return heap[0]