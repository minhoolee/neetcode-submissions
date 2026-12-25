class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        """
        Can use max heap size n and pop two largest and push back y - x if non zero until size 1 or return 0

        T: O(n(2logn + logn)) = O(nlogn)
        S: O(n)

        Test:
        stones = [2, 3, 6, 2, 4]
        stones = [-2, -3, -6, -2, -4]
        heap = [-2, -2, -1]
        y = -3
        x = -2
        """
        stones = [-stone for stone in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            y = heapq.heappop(stones)
            x = heapq.heappop(stones)
            if y - x != 0:
                heapq.heappush(stones, -abs(y - x))
        return -stones[0] if len(stones) == 1 else 0

