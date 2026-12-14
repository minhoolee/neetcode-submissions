from heapq import *

class MedianFinder:

    def __init__(self):
        # Create min heap and max heap
        self._min_heap = []
        self._max_heap = []

    def addNum(self, num: int) -> None:
        # If num > min heap top, add num to min heap, pop min heap and add to max heap
        # Else if num < max heap top, do reverse
        # Else add num to heap of smaller size
        # Add to max heap if sizes are equal
        # T: O(logn)
        # S: O(n)
        # max: [3, 2, 1], min: [5, 6, 7], num: 8
        # max: [-3], min: [-2, -1], num: 
        if len(self._min_heap) > 0 and num > self._min_heap[0]:
            heappush(self._min_heap, num)
            if len(self._min_heap) > len(self._max_heap) + 1:
                median_candidate = heappop(self._min_heap)
                heappush_max(self._max_heap, median_candidate)
        elif len(self._max_heap) > 0 and num < self._max_heap[0]:
            heappush_max(self._max_heap, num)
            if len(self._max_heap) > len(self._min_heap) + 1:
                median_candidate = heappop_max(self._max_heap)
                heappush(self._min_heap, median_candidate)
        elif len(self._min_heap) < len(self._max_heap):
            heappush(self._min_heap, num)
        else:
            heappush_max(self._max_heap, num)

    def findMedian(self) -> float:
        # If lengths are not equal, return larger heap's top
        # Else, return average of both heap's top
        # T: O(1)
        # S: O(n)
        if len(self._min_heap) < len(self._max_heap):
            return self._max_heap[0]
        elif len(self._min_heap) > len(self._max_heap):
            return self._min_heap[0]
        else:
            return (self._min_heap[0] + self._max_heap[0]) / 2
        
        