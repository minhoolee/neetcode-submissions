class KthLargest:
    """
    Want to keep track of k largest integers and return smallest of the k
    Use min heap, return top

    T: O(klogn)
    S: O(k)

    Test:
    nums = [1, 2, 3, 3], k = 3
    heap = [2, 3, 3]
    add(3) -> 3
    heap = [3, 3, 3]
    add(5) -> 3
    heap = [3, 3, 5]
    add(6) -> 3
    heap = [3, 5, 6]
    add(7) -> 5
    heap = [5, 6, 7]
    add(8) -> 6
    heap = [6, 7, 8]
    """

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = []
        self._init_heap(nums)

    def _init_heap(self, nums):
        for num in nums:
            heapq.heappush(self.heap, num)
            if len(self.heap) > self.k:
                heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]
