# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class NodeWrapper:
    def __init__(self, node):
        self.node = node
    def __lt__(self, wrapped_node):
        return self.node.val < wrapped_node.node.val
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # 1 -> 2 -> 4
        # 1 -> 3 -> 5
        # 3 -> 6
        # None
        # None
        # None
        # dummy -> 1 -> 1 -> 2 -> 3 -> 3 -> 4 -> 5 -> 6
        # Can also use min heap to find next smallest node
        # T: O(kn), n = # of all nodes, k = len(lists)
        # S: O(1)
        dummy = curr = ListNode()
        min_heap = [NodeWrapper(node) for node in lists]
        heapq.heapify(min_heap)
        while len(min_heap) > 0:
            min_node = heapq.heappop(min_heap).node
            curr.next = min_node
            curr = curr.next
            if min_node.next is not None:
                heapq.heappush(min_heap, NodeWrapper(min_node.next))
        return dummy.next